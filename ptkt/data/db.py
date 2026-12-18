"""Storage schema and upserts.

Three decisions here are worth stating, because each is a correction of the
earlier prototype in ``materials/stock-screener`` rather than a free choice.

**The primary key carries market and interval.** The old ``ohlcv`` table keyed on
``(symbol, ts)`` alone (``app/src/models/timescaledb/ohlcv.py:38``), which cannot
hold a daily and a weekly bar for the same symbol, nor a VN stock and a crypto pair
that happen to share a ticker. KT06 requires the weekly frame, so this is not
hypothetical.

**No retention policy.** The old schema attached
``add_retention_policy(..., INTERVAL '300 days')`` to both tables, and a comment in
the QuestDB variant confirms 300 days was deliberate. 300 calendar days is roughly
205 trading bars — fewer than this system's own 250-bar minimum, and far short of
the 2010-2024 range the KT06 backtest needs. Creating a hypertable here therefore
attaches compression but never retention, and ``migrations/001_drop_retention.sql``
removes any policy an existing database already has.

**Prices are stored exactly as the source reports them,** with the unit recorded in
configuration (``PRICE_UNIT``). CafeF quotes thousands of dong; converting at ingest
would mean every stored row depends on a config value that could later change, and a
mis-set value would silently rescale history. Conversion happens where a number is
used, through ``VnSourceConfig.price_to_vnd``.
"""

from __future__ import annotations

import logging
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from datetime import date, datetime
from importlib import resources
from typing import Any
from zoneinfo import ZoneInfo

import pandas as pd
from sqlalchemy import (
    Boolean,
    Column,
    Integer,
    MetaData,
    Numeric,
    PrimaryKeyConstraint,
    SmallInteger,
    Table,
    Text,
    create_engine,
    func,
    select,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.engine import Engine
from sqlalchemy.types import DateTime

from ptkt.data.sources._common import HCM

log = logging.getLogger(__name__)

OHLCV_COLUMNS = ("market", "symbol", "interval", "ts", "open", "high", "low", "close", "volume")

# Columns a resampled bar carries that a daily bar does not. They are deliberately
# NOT in OHLCV_COLUMNS: the ingest path produces nine columns and must keep working
# untouched, so these travel only when the frame actually has them. See
# upsert_ohlcv, which puts whichever are present into both VALUES and DO UPDATE SET.
OHLCV_RESAMPLE_COLUMNS = ("sessions", "partial")

# The interval of every bar this schema stores, and therefore the partition list.
# ⛔ Deliberately no '1M': measured 2026-12-09, CafeF reaches back only to
# 2022-01-13, which is roughly 60 monthly bars per symbol -- fewer than the 52
# periods senkou B alone needs, so a monthly Ichimoku cannot be formed from this
# source at all. Adding the partition would invite writing data that cannot be used.
STORED_INTERVALS: tuple[str, ...] = ("1D", "1W")

metadata = MetaData()

ohlcv_table = Table(
    "ohlcv",
    metadata,
    Column("market", Text, nullable=False),
    Column("symbol", Text, nullable=False),
    Column("interval", Text, nullable=False),
    # Daily bars are stored at 00:00:00+07:00, the market's own midnight. The old
    # reader built them at 00:00 UTC while the column comment claimed +07:00, which
    # put every bar seven hours into the previous day.
    Column("ts", DateTime(timezone=True), nullable=False),
    Column("open", Numeric, nullable=False),
    Column("high", Numeric, nullable=False),
    Column("low", Numeric, nullable=False),
    Column("close", Numeric, nullable=False),
    Column("volume", Numeric, nullable=False),
    # How many daily bars went into this bar. NULL for a 1D bar, where the question
    # has no meaning. A 1W bar on a week with a public holiday has four, not five,
    # and a reader has to be able to tell that from a week that is still filling.
    Column("sessions", SmallInteger, nullable=True),
    # Whether more sessions of this period may still arrive. NULL for 1D.
    Column("partial", Boolean, nullable=True),
    PrimaryKeyConstraint("market", "symbol", "interval", "ts", name="pk_ohlcv"),
    # ⭐ One logical table, one physical table per timeframe (ohlcv_1d, ohlcv_1w).
    #
    # The partitions are created in init_db. Declarative partitioning rather than
    # separate tables keeps query_ohlcv, upsert_ohlcv, the migrations and the tests
    # as single code paths instead of one per timeframe, while still giving each
    # timeframe its own storage, its own indexes and its own vacuum.
    #
    # ❗PostgreSQL requires the partition key to be part of every unique constraint,
    # which is why this works at all: `interval` was already in pk_ohlcv, added
    # because the earlier project's (symbol, ts) key could not hold a 1D and a 1W
    # bar for the same day. That decision paid for this one.
    #
    # ⚠️ This also rules out a TimescaleDB hypertable on the same table: a hypertable
    # is itself a time partitioning, and create_hypertable does not accept an
    # already-partitioned table. Choosing this is choosing plain PostgreSQL --
    # see init_db and docs/server-sizing.md.
    postgresql_partition_by="LIST (interval)",
)

symbol_meta_table = Table(
    "symbol_meta",
    metadata,
    Column("market", Text, nullable=False),
    Column("symbol", Text, nullable=False),
    # CafeF names its CSVs CafeF.<EXCHANGE>.<date>.csv, so the exchange arrives free
    # with the price data and needs no second source.
    Column("exchange", Text, nullable=True),
    Column("sector", Text, nullable=True),
    Column("market_cap_vnd", Numeric, nullable=True),
    Column("lot_size", Integer, nullable=True),
    Column("listed_on", DateTime(timezone=True), nullable=True),
    Column("price_adjusted", Boolean, nullable=True),
    Column("active", Boolean, nullable=False, server_default=text("true")),
    Column("first_seen", DateTime(timezone=True), nullable=True),
    Column("last_seen", DateTime(timezone=True), nullable=True),
    Column("extra", JSONB, nullable=True),
    PrimaryKeyConstraint("market", "symbol", name="pk_symbol_meta"),
)


# The connection ceiling one process may reach: POOL_SIZE + POOL_MAX_OVERFLOW.
#
# ❗These numbers exist because SQLAlchemy's defaults do not fit this deployment.
# QueuePool defaults to pool_size=5 with max_overflow=10, which is 15 connections
# *per process*. The production shape is three processes -- bot, scheduler and the
# occasional CLI command (deploy/docker-compose.yml) -- so the default ceiling is 45
# against a server configured for 25, and the failure mode is
# `FATAL: sorry, too many clients already` under load rather than at startup.
#
# Each process here does one thing at a time: a scan, an ingest, a bot update. Five
# is already generous. 3 x 5 = 15 leaves real headroom under max_connections=25.
# tests/test_deploy.py pins that inequality against the compose file, because these
# two numbers live in different files and drift silently otherwise.
POOL_SIZE = 2
POOL_MAX_OVERFLOW = 3


def get_engine(db_url: str) -> Engine:
    if not db_url:
        raise RuntimeError("No DATABASE_URL. Pass --db-url or set DATABASE_URL in .env.")
    return create_engine(
        db_url,
        future=True,
        pool_size=POOL_SIZE,
        max_overflow=POOL_MAX_OVERFLOW,
        # ⭐ The bot runs for weeks. A connection that sat idle overnight has often
        # been dropped at the far end -- by the server, by a NAT table, by a
        # container restart -- and without pre_ping the first query of the morning
        # fails on a dead socket instead of reconnecting. The cost is one trivial
        # round trip per checkout.
        pool_pre_ping=True,
        # Recycle hourly so no socket is held open indefinitely.
        pool_recycle=3600,
    )


def migration_sql(name: str) -> str:
    """Read one migration file that ships inside the package."""
    return resources.files("ptkt.data.migrations").joinpath(name).read_text(encoding="utf-8")


MIGRATIONS: tuple[str, ...] = (
    "001_drop_retention.sql",
    "002_add_market_interval.sql",
    "003_new_tables.sql",
)


# Tables this package may be asked to count. count_rows interpolates the name into
# SQL, which an identifier cannot be bound as a parameter, so the set of acceptable
# names is closed rather than trusted.
KNOWN_TABLES: frozenset[str] = frozenset(
    {
        "ohlcv",
        "symbol_meta",
        "qmv_bar",
        "orderflow_bar",
        "signal",
        "recommendation",
        "pushed_signal",
        "bot_user",
        "llm_call",
        "run_log",
    }
)


def count_rows(engine: Engine, table: str) -> int | None:
    """Row count, or ``None`` when the table does not exist yet.

    ``None`` means exactly one thing: the relation is absent. Every other problem --
    the server being unreachable, a permission error -- is raised.

    That distinction is the whole point of this function. ``ptkt migrate --apply``
    compares the row count before and after, and an earlier version returned ``None``
    for any exception at all; a migration that lost the table therefore produced
    ``None != None`` -> ``False``, the guard said nothing, and the command printed
    success in green.
    """
    if table not in KNOWN_TABLES:
        raise ValueError(f"Refusing to count an unknown table: {table!r}.")
    with engine.connect() as conn:
        present = conn.execute(text("SELECT to_regclass(:name)"), {"name": table}).scalar()
        if present is None:
            return None
        return int(conn.execute(text(f"SELECT count(*) FROM {table}")).scalar_one())  # noqa: S608


@dataclass
class MigrationResult:
    name: str
    applied: bool
    error: str | None = None


def apply_migrations(
    engine: Engine,
    names: Sequence[str] = MIGRATIONS,
    *,
    stop_on_error: bool = True,
) -> list[MigrationResult]:
    """Run migration files in order.

    Each file is executed as a script with autocommit on, so the ``BEGIN``/``COMMIT``
    the file itself contains controls its own transaction. That matters for 002,
    which swaps a primary key and must not be left half-done.

    The caller is responsible for counting rows before and after; see
    :func:`count_rows`. None of these files deletes data, and there is a test
    asserting that, but a schema change on a database holding real history should
    still be measured rather than trusted.
    """
    results: list[MigrationResult] = []
    for name in names:
        sql = migration_sql(name)
        try:
            # AUTOCOMMIT: without it SQLAlchemy opens its own transaction and the
            # file's BEGIN becomes a nested-transaction warning or an error.
            with engine.connect().execution_options(isolation_level="AUTOCOMMIT") as conn:
                conn.exec_driver_sql(sql)
        except Exception as exc:  # noqa: BLE001 - reported, not swallowed
            results.append(MigrationResult(name, False, str(exc)))
            log.error("Migration %s failed: %s", name, exc)
            if stop_on_error:
                break
        else:
            results.append(MigrationResult(name, True))
            log.info("Migration %s applied.", name)
    return results


@dataclass
class InitReport:
    """What :func:`init_db` found and did, so the CLI can show it.

    Measuring the result rather than assuming it: this code path spent its first two
    sessions never touching a server, so the command that runs it reports state
    instead of printing "done".
    """

    tables: list[str] = field(default_factory=list)
    partitions: list[str] = field(default_factory=list)
    retention: list[str] = field(default_factory=list)


class UnpartitionedOhlcv(RuntimeError):
    """Raised when ``ohlcv`` exists but is not partitioned by interval."""


def partition_name(interval: str) -> str:
    """The physical table that holds one timeframe: ``1D`` -> ``ohlcv_1d``."""
    return f"ohlcv_{interval.lower()}"


def partition_statements() -> list[str]:
    """DDL creating one physical table per timeframe in :data:`STORED_INTERVALS`.

    Separate from :func:`init_db` so the SQL can be read and asserted on without a
    server, the same reason :func:`migration_sql` exists.

    ``IF NOT EXISTS`` so re-running ``ptkt init-db`` is a no-op.

    ⛔ No DEFAULT partition, on purpose. Without one, a row whose interval is not in
    :data:`STORED_INTERVALS` -- ``'1d'`` in the wrong case, say, or a typo in a future
    resampler -- fails its insert with ``no partition of relation "ohlcv" found for
    row``. That is a loud failure, which is what is wanted here: a DEFAULT partition
    would quietly accept a class of bar that nothing else in the system can read.
    """
    return [
        f"CREATE TABLE IF NOT EXISTS {partition_name(interval)} "
        f"PARTITION OF ohlcv FOR VALUES IN ('{interval}');"
        for interval in STORED_INTERVALS
    ]


def _ohlcv_partition_state(conn) -> tuple[bool, bool]:
    """``(exists, partitioned)`` for the ``ohlcv`` relation."""
    exists = conn.execute(text("SELECT to_regclass('public.ohlcv')")).scalar() is not None
    if not exists:
        return False, False
    partitioned = bool(
        conn.execute(
            text(
                "SELECT count(*) FROM pg_partitioned_table "
                "WHERE partrelid = 'public.ohlcv'::regclass"
            )
        ).scalar_one()
    )
    return True, partitioned


def init_db(engine: Engine) -> InitReport:
    """Create the tables and the per-interval partitions of ``ohlcv``.

    Safe to run repeatedly. It does not drop or rewrite data.

    ⭐ This is the only code in the project that can create ``ohlcv``. The migration
    files cannot: 001 and 002 only alter a table that already exists, and 003 creates
    the nine supporting tables but not ``ohlcv`` itself. So a new database is set up
    here and nowhere else, which is why ``ptkt init-db`` exists and why
    ``ptkt migrate --apply`` calls this first.

    **Plain PostgreSQL, no TimescaleDB.** An earlier revision created a hypertable
    and a compression policy here, unconditionally -- five Timescale statements that
    made ``init-db`` unable to run on a stock PostgreSQL server even though every
    other code path already tolerated the extension being absent. Partitioning by
    interval replaces the hypertable, and at this data volume it loses nothing worth
    having: measured 2026-12-10, the whole market over five years is 1,617,980 rows,
    roughly 300 MB, growing about 318,500 rows a year. Hypertable chunking earns its
    keep around a hundred million rows, and columnar compression earns its keep when
    disk is scarce; neither is true here, while both added a failure mode (migration
    002 refuses to run against compressed chunks) and an unanswered question
    (re-ingesting a corrected history into a compressed chunk).

    A retention policy is still removed if the extension happens to be installed,
    because someone may point this at the earlier project's database, where a
    300-day policy deletes history faster than a backfill can write it.
    """
    with engine.begin() as conn:
        exists, partitioned = _ohlcv_partition_state(conn)
        if exists and not partitioned:
            # ⭐ Refuse rather than leave a half-converted database. PostgreSQL has
            # no ALTER TABLE ... PARTITION BY, so an existing flat ohlcv cannot be
            # converted in place; pretending otherwise would silently keep writing
            # 1D and 1W bars into one unpartitioned heap.
            raise UnpartitionedOhlcv(
                "The table 'ohlcv' exists but is not partitioned by interval, and "
                "PostgreSQL cannot partition a table in place. Either point "
                "DATABASE_URL at a fresh database, or dump the bars, drop the table "
                "and reload them after running init-db:\n"
                "  pg_dump -t ohlcv ... > bars.sql   # keep this\n"
                "  psql -c 'DROP TABLE ohlcv'\n"
                "  ptkt init-db                      # recreates it partitioned\n"
                "  # then reload the rows with ptkt ingest/backfill, or by COPY"
            )

        metadata.create_all(conn)

        for statement in partition_statements():
            conn.execute(text(statement))

        if has_timescaledb_conn(conn):
            conn.execute(text("SELECT remove_retention_policy('ohlcv', if_exists => TRUE);"))

    report = InitReport()
    with engine.connect() as conn:
        report.tables = sorted(
            row[0]
            for row in conn.execute(
                text(
                    "SELECT tablename FROM pg_tables "
                    "WHERE schemaname = 'public' ORDER BY tablename"
                )
            ).fetchall()
        )
        report.partitions = sorted(
            row[0]
            for row in conn.execute(
                text(
                    "SELECT c.relname FROM pg_inherits i "
                    "JOIN pg_class c ON c.oid = i.inhrelid "
                    "WHERE i.inhparent = 'public.ohlcv'::regclass "
                    "ORDER BY c.relname"
                )
            ).fetchall()
        )
    report.retention = retention_policies(engine) if has_timescaledb(engine) else []
    return report


def history_span(engine: Engine, market: str = "vn", interval: str = "1D") -> pd.DataFrame:
    """How much history is actually stored, per symbol.

    This is the measurement that tells you whether a retention policy has already
    deleted the past. Run it before trusting any backtest.
    """
    query = text(
        "SELECT symbol, min(ts) AS first_ts, max(ts) AS last_ts, count(*) AS bars "
        "FROM ohlcv WHERE market = :market AND interval = :interval "
        "GROUP BY symbol ORDER BY symbol"
    )
    with engine.connect() as conn:
        rows = conn.execute(query, {"market": market, "interval": interval}).fetchall()
    if not rows:
        return pd.DataFrame(columns=["symbol", "first_ts", "last_ts", "bars"])
    return pd.DataFrame(rows, columns=["symbol", "first_ts", "last_ts", "bars"])


def has_timescaledb_conn(conn) -> bool:
    """:func:`has_timescaledb` for code that is already inside a transaction.

    ``init_db`` does all of its work in one ``engine.begin()`` block and cannot open a
    second connection to ask this, so the query lives here and both entry points share
    it. ⛔ Do not replace the call in ``init_db`` with a ``try``/``except`` around the
    Timescale statement: in PostgreSQL an error poisons the whole transaction, so the
    next statement would fail even though the exception was caught.
    """
    return bool(
        conn.execute(
            text("SELECT count(*) FROM pg_extension WHERE extname = 'timescaledb'")
        ).scalar_one()
    )


def has_timescaledb(engine: Engine) -> bool:
    """Whether the timescaledb extension is installed on this database.

    Separate from :func:`retention_policies` on purpose. Without this, the callers had
    to wrap that query in ``except Exception`` to tolerate a plain PostgreSQL server --
    and the same clause then swallowed a real failure, so the guard that refuses to
    backfill into a table with a retention policy passed quietly whenever the check
    itself broke.

    ⭐ Still needed even though this project no longer uses TimescaleDB for its own
    schema: ``DATABASE_URL`` may point at the earlier project's database, where a
    300-day retention policy deletes history faster than a backfill writes it.
    """
    with engine.connect() as conn:
        return has_timescaledb_conn(conn)


def retention_policies(engine: Engine) -> list[str]:
    """Names of any retention jobs still attached. Should be empty.

    Call :func:`has_timescaledb` first: on a database without the extension this query
    fails, because the information schema it reads does not exist. Any other failure
    is a real one and is raised.
    """
    query = text(
        "SELECT hypertable_name FROM timescaledb_information.jobs "
        "WHERE proc_name = 'policy_retention'"
    )
    with engine.connect() as conn:
        return [row[0] for row in conn.execute(query).fetchall()]


def _records(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Turn a normalised frame into insert parameters.

    ``to_dict("records")`` rather than iterating rows: the old implementation used
    ``df.iterrows()``, which rebuilds a Series per row and dominates the runtime of a
    whole-market upsert.
    """
    missing = [column for column in OHLCV_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"OHLCV frame is missing column(s): {', '.join(missing)}")
    # The nine core columns always, plus whichever resample columns the frame carries.
    extra = [column for column in OHLCV_RESAMPLE_COLUMNS if column in df.columns]
    frame = df.loc[:, [*OHLCV_COLUMNS, *extra]].copy()
    for column in ("open", "high", "low", "close", "volume"):
        frame[column] = frame[column].astype(float)
    records = frame.to_dict("records")
    for record in records:
        record["ts"] = pd.Timestamp(record["ts"]).to_pydatetime()
        # pandas hands back numpy scalars here. psycopg has no adapter for numpy
        # bool_ or int64, so they are cast to the Python types the driver knows.
        if "sessions" in record and record["sessions"] is not None:
            record["sessions"] = int(record["sessions"])
        if "partial" in record and record["partial"] is not None:
            record["partial"] = bool(record["partial"])
    return records


def upsert_ohlcv(engine: Engine, df: pd.DataFrame, *, chunk_size: int = 5_000) -> int:
    """Insert bars, overwriting any existing bar with the same key.

    Overwrite rather than ignore: a same-day re-run should pick up a corrected close,
    and a re-ingest after a split adjustment should replace the old prices.
    """
    if df.empty:
        return 0
    records = _records(df)

    # ❗`sessions` and `partial` have to be updated on conflict, not just inserted.
    #
    # A resampled week is rewritten every time it is rebuilt: on Wednesday it is
    # partial with three sessions, on Friday it is final with five. If DO UPDATE SET
    # leaves these two columns alone, the row keeps whatever it was first written
    # with, so a finished week stays `partial = true` for ever -- which is exactly
    # the bug fixed in resample.py on 2026-12-10, re-entering through the write path
    # instead of the flag calculation. Pinned by tests/test_db.py.
    extra = [column for column in OHLCV_RESAMPLE_COLUMNS if column in df.columns]

    written = 0
    with engine.begin() as conn:
        for start in range(0, len(records), chunk_size):
            batch = records[start : start + chunk_size]
            stmt = pg_insert(ohlcv_table).values(batch)
            updates = {
                "open": stmt.excluded.open,
                "high": stmt.excluded.high,
                "low": stmt.excluded.low,
                "close": stmt.excluded.close,
                "volume": stmt.excluded.volume,
            }
            for column in extra:
                updates[column] = stmt.excluded[column]
            stmt = stmt.on_conflict_do_update(
                index_elements=["market", "symbol", "interval", "ts"],
                set_=updates,
            )
            conn.execute(stmt)
            written += len(batch)
    return written


def upsert_symbol_meta(engine: Engine, rows: Sequence[dict[str, Any]]) -> int:
    """Record what we learned about each symbol from an ingest run.

    ``first_seen`` keeps the earliest value it has ever been given and ``last_seen``
    the latest. Both have to be order-independent, because the two commands that
    write here run in opposite directions: ``ptkt ingest vn`` fetches the newest
    sessions while ``ptkt backfill vn`` walks from 2022 forward
    (``sources/_common.session_days`` yields oldest first), and README's quick start
    runs ingest before backfill.

    An earlier version took ``EXCLUDED.last_seen`` unconditionally. That is a plain
    regression: after today's ingest set ``last_seen`` to today, the next backfill
    rewound every symbol to 2022-01-13, and any later "is this symbol still trading"
    check would have read a five-year-old date.
    """
    if not rows:
        return 0
    with engine.begin() as conn:
        stmt = pg_insert(symbol_meta_table).values(list(rows))
        stmt = stmt.on_conflict_do_update(
            index_elements=["market", "symbol"],
            set_={
                "exchange": stmt.excluded.exchange,
                "first_seen": text(
                    "LEAST(symbol_meta.first_seen, EXCLUDED.first_seen)"
                ),
                "last_seen": text(
                    "GREATEST(symbol_meta.last_seen, EXCLUDED.last_seen)"
                ),
                "active": stmt.excluded.active,
            },
        )
        conn.execute(stmt)
    return len(rows)


def market_boundary(value: date | datetime, tz_name: str = HCM) -> datetime:
    """Turn a query boundary into a timezone-aware instant in the market's own zone.

    ❗A plain ``pd.Timestamp(date(...)).to_pydatetime()`` is **naive**, and PostgreSQL
    resolves a naive literal against the session's ``TimeZone``. The VPS runs UTC, so
    ``start=2026-01-02`` became ``2026-01-02T00:00Z`` while that session's bar is
    stored at ``2026-01-02T00:00+07`` = ``2026-01-01T17:00Z`` -- earlier than the
    boundary, and therefore dropped. One trading session was silently lost at each
    end of every range.

    That is the same seven-hour class of error as bug #4 of the earlier project
    (see memory/MEMORY.md), reappearing on the read path instead of the write path.
    Ruff's DTZ rules do not catch it because the naive value is produced by pandas
    rather than by ``datetime``.
    """
    ts = pd.Timestamp(value)
    if ts.tz is None:
        ts = ts.tz_localize(ZoneInfo(tz_name))
    return ts.to_pydatetime()


def query_ohlcv(
    engine: Engine,
    *,
    market: str = "vn",
    interval: str = "1D",
    symbols: Iterable[str] | None = None,
    start: date | datetime | None = None,
    end: date | datetime | None = None,
    tz_name: str = HCM,
    lookback: int | None = None,
) -> pd.DataFrame:
    """Read bars back, repairing sessions that did not trade.

    A Vietnamese session with no matched order can be stored as a zero price. Left
    alone that reads as a 100% crash, so a zero price is replaced by the previous
    close. The number of repaired rows is logged, because silent repair of market
    data is how a wrong backtest starts.

    ``start`` and ``end`` are market-calendar bounds, inclusive, and are interpreted
    in ``tz_name`` rather than in the server's zone; see :func:`market_boundary`.

    ``lookback`` keeps only the most recent N bars **of each symbol**. ⭐ This is the
    "read shallow, store deep" split, and it is the single biggest lever on this
    program's memory. Measured 2026-12-10: the whole market over five years is
    1,617,980 rows and a 169.7 MB frame, which peaks the process at 482.5 MB. The
    same query with ``lookback=250`` is 318,500 rows and about 33 MB. A screener
    needs no more than that -- Ichimoku's longest chain is senkou B's 52 periods
    plotted 26 back, so 78 bars form a complete cloud -- while a backtest needs all
    of it, so the limit belongs here at the call site rather than in storage.

    ❗It is a count of **bars**, resolved in SQL, not a date arithmetic. "250 sessions
    ago" is not "250 days ago" on a market with Tet and a dozen other closures, and
    subtracting days would quietly return short frames for exactly the symbols whose
    history has gaps.
    """
    query = select(ohlcv_table).where(
        ohlcv_table.c.market == market,
        ohlcv_table.c.interval == interval,
    )
    symbol_list = list(symbols) if symbols is not None else None
    if symbol_list:
        query = query.where(ohlcv_table.c.symbol.in_(symbol_list))
    if start is not None:
        query = query.where(ohlcv_table.c.ts >= market_boundary(start, tz_name))
    if end is not None:
        query = query.where(ohlcv_table.c.ts <= market_boundary(end, tz_name))

    if lookback is not None:
        if lookback < 1:
            raise ValueError(f"lookback must be at least 1, got {lookback}.")
        # Rank each symbol's bars newest-first inside the window the filters above
        # already describe, then keep the first N. The ordering is re-applied
        # outside the subquery because a window function does not order the result.
        ranked = query.add_columns(
            func.row_number()
            .over(
                partition_by=[
                    ohlcv_table.c.market,
                    ohlcv_table.c.symbol,
                    ohlcv_table.c.interval,
                ],
                order_by=ohlcv_table.c.ts.desc(),
            )
            .label("rn")
        ).subquery("ranked")
        query = (
            select(*[ranked.c[name] for name in OHLCV_COLUMNS])
            .where(ranked.c.rn <= lookback)
            .order_by(ranked.c.symbol.asc(), ranked.c.ts.asc())
        )
    else:
        query = query.order_by(ohlcv_table.c.symbol.asc(), ohlcv_table.c.ts.asc())

    with engine.connect() as conn:
        result = conn.execute(query)
        rows = result.fetchall()
        keys = list(result.keys())

    if not rows:
        return pd.DataFrame(columns=list(OHLCV_COLUMNS))
    df = pd.DataFrame(rows, columns=keys).loc[:, list(OHLCV_COLUMNS)]
    for column in ("open", "high", "low", "close", "volume"):
        df[column] = df[column].astype(float)
    return repair_zero_prices(df)


_PRICE_COLUMNS = ("open", "high", "low", "close")


def repair_zero_prices(df: pd.DataFrame) -> pd.DataFrame:
    """Replace zero prices with the previous close, per symbol, and drop what is left.

    A Vietnamese session with no matched order can be stored as a zero price; left
    alone it reads as a 100% crash.

    Two corrections over the first version, both about what reaches an indicator:

    * The repair now looks at **every** price column. Before, it only ran when some
      ``close`` was zero, so a row with ``open = 0`` and a good ``close`` was neither
      repaired nor counted.
    * A row that is still unusable afterwards is **dropped**, not returned as NaN.
      When a symbol's very first stored bar is a zero, there is no previous close to
      carry, and ``ffill`` leaves NaN. Returning that put NaN into Ichimoku and ATR,
      while the write path (``sources/_common.finalize``) deliberately refuses NaN --
      so the two paths disagreed about what a usable bar is. The count of dropped
      rows is logged, because quietly shortening a price series is how a wrong
      backtest starts.
    """
    if df.empty:
        return df
    out = df.copy()
    zero_rows = int((out.loc[:, list(_PRICE_COLUMNS)] == 0).any(axis=1).sum())
    if not zero_rows:
        return out

    out["close"] = (
        out.groupby("symbol", sort=False)["close"]
        .transform(lambda s: s.mask(s.eq(0)).ffill())
        .astype(float)
    )
    for column in ("open", "high", "low"):
        out[column] = out[column].mask(out[column].eq(0), out["close"])
    log.info("Repaired %d row(s) with a zero price by carrying the previous close.", zero_rows)

    unusable = out.loc[:, list(_PRICE_COLUMNS)].isna().any(axis=1)
    dropped = int(unusable.sum())
    if dropped:
        log.warning(
            "Dropped %d row(s) that stayed unusable after repair (no earlier close to "
            "carry). They would have entered the indicators as NaN.",
            dropped,
        )
        out = out.loc[~unusable].reset_index(drop=True)
    return out

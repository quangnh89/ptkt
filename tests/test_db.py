"""Tests for the storage layer that need no database.

The schema-shape assertions are cheap and they pin two decisions that were wrong in
the earlier project: the primary key has to carry market and interval, and nothing
in this package may attach a retention policy.
"""

from __future__ import annotations

from datetime import date

import pandas as pd
import pytest

from ptkt.data import db
from ptkt.data.sources._common import daily_bar_ts


def test_primary_key_carries_market_and_interval():
    """The old key was (symbol, ts), which cannot hold both a 1D and a 1W bar.

    KT06 gates on the weekly frame, so storing both is a requirement, not an option.
    """
    key = {column.name for column in db.ohlcv_table.primary_key.columns}
    assert key == {"market", "symbol", "interval", "ts"}


def test_ohlcv_timestamp_is_timezone_aware():
    assert db.ohlcv_table.c.ts.type.timezone is True


def statements(name: str) -> str:
    """The executable part of a migration, with ``--`` comments removed.

    The files explain themselves at length, including sentences like "no DROP
    TABLE". Checking the raw text would match those comments and say nothing about
    what the migration actually runs.
    """
    lines = []
    for line in db.migration_sql(name).splitlines():
        head = line.split("--", 1)[0]
        if head.strip():
            lines.append(head)
    return "\n".join(lines)


def test_comment_stripper_actually_strips():
    """Guards the three tests below from passing vacuously."""
    assert "remove_retention_policy" in statements("001_drop_retention.sql")
    assert "Evidence:" not in statements("001_drop_retention.sql")


def test_no_migration_adds_a_retention_policy():
    """A 300-day retention policy is what deleted the history before.

    migrations/001 removes it; nothing here may put one back.
    """
    for name in db.MIGRATIONS:
        assert "add_retention_policy" not in statements(name), (
            f"{name} must not add a retention policy"
        )


def test_migration_001_removes_retention_from_both_tables():
    sql = statements("001_drop_retention.sql")
    assert "remove_retention_policy('ohlcv'" in sql
    assert "remove_retention_policy('signal'" in sql


def test_migrations_never_drop_a_table():
    """Migrations run against a database holding the user's own history."""
    for name in db.MIGRATIONS:
        sql = statements(name).upper()
        assert "DROP TABLE" not in sql, f"{name} must not drop a table"
        assert "DELETE FROM" not in sql, f"{name} must not delete rows"
        assert "TRUNCATE" not in sql, f"{name} must not truncate"


def test_qmv_price_targets_are_not_promoted_to_columns():
    """QMV sends TargetPrice1/2 and StopLoss; this system emits no price target.

    Keeping them inside the raw payload means a column cannot be rendered by
    accident. See the plan's section on QMV.
    """
    sql = db.migration_sql("003_new_tables.sql")
    qmv_block = sql.split("CREATE TABLE IF NOT EXISTS qmv_bar")[1].split(");")[0]
    lowered = qmv_block.lower()
    for forbidden in ("targetprice", "target_price", "stop_loss", "stoploss"):
        assert forbidden not in lowered, (
            f"qmv_bar must not promote {forbidden} to a column; it belongs in raw"
        )
    assert "raw" in lowered, "the whole payload is still kept for traceability"


def test_run_log_records_key_names_not_values():
    sql = db.migration_sql("003_new_tables.sql")
    assert "env_keys" in sql
    assert "env_values" not in sql


# --------------------------------------------------------------------------- #
# Zero-price repair
# --------------------------------------------------------------------------- #

def frame(rows: list[tuple[date, float, float, float, float]], symbol: str = "AAA"):
    return pd.DataFrame(
        {
            "market": "vn",
            "symbol": symbol,
            "interval": "1D",
            "ts": [daily_bar_ts(row[0]) for row in rows],
            "open": [row[1] for row in rows],
            "high": [row[2] for row in rows],
            "low": [row[3] for row in rows],
            "close": [row[4] for row in rows],
            "volume": 100.0,
        }
    )


def test_a_zero_close_is_carried_forward():
    """A session with no matched order can store zeros; untouched it reads as -100%."""
    rows = [
        (date(2026, 12, 7), 10.0, 10.5, 9.8, 10.2),
        (date(2026, 12, 8), 0.0, 0.0, 0.0, 0.0),
        (date(2026, 12, 9), 10.3, 10.6, 10.1, 10.4),
    ]
    repaired = db.repair_zero_prices(frame(rows))
    middle = repaired.iloc[1]
    assert middle["close"] == 10.2
    assert middle["open"] == 10.2
    assert middle["high"] == 10.2
    assert middle["low"] == 10.2


def test_repair_does_not_borrow_across_symbols():
    """AAA's previous close must never fill a gap in BBB."""
    aaa = frame([(date(2026, 12, 7), 10.0, 10.0, 10.0, 10.0)], "AAA")
    bbb = frame(
        [
            (date(2026, 12, 7), 0.0, 0.0, 0.0, 0.0),
            (date(2026, 12, 8), 50.0, 50.0, 50.0, 50.0),
        ],
        "BBB",
    )
    repaired = db.repair_zero_prices(pd.concat([aaa, bbb], ignore_index=True))
    first_bbb = repaired[(repaired["symbol"] == "BBB")].iloc[0]
    # Nothing precedes it within its own symbol, so it stays unknown rather than
    # inheriting AAA's 10.0.
    assert pd.isna(first_bbb["close"])


def test_repair_leaves_clean_data_alone():
    rows = [
        (date(2026, 12, 7), 10.0, 10.5, 9.8, 10.2),
        (date(2026, 12, 8), 10.2, 10.7, 10.0, 10.5),
    ]
    original = frame(rows)
    assert db.repair_zero_prices(original).equals(original)


# --------------------------------------------------------------------------- #
# Record preparation
# --------------------------------------------------------------------------- #

def test_records_requires_every_canonical_column():
    incomplete = frame([(date(2026, 12, 7), 1.0, 1.0, 1.0, 1.0)]).drop(columns=["volume"])
    with pytest.raises(ValueError, match="volume"):
        db._records(incomplete)


def test_records_drops_extra_columns_and_keeps_order():
    """`exchange` rides along from the reader but is not an ohlcv column."""
    with_extra = frame([(date(2026, 12, 7), 1.0, 2.0, 0.5, 1.5)])
    with_extra["exchange"] = "HSX"
    records = db._records(with_extra)
    assert list(records[0].keys()) == list(db.OHLCV_COLUMNS)


def test_empty_frame_writes_nothing():
    assert db.upsert_ohlcv(engine=None, df=pd.DataFrame()) == 0  # type: ignore[arg-type]


# --------------------------------------------------------------------------- #
# Applying migrations
# --------------------------------------------------------------------------- #

class FakeConn:
    def __init__(self, fail_on: str | None = None):
        self.executed: list[str] = []
        self.fail_on = fail_on

    def exec_driver_sql(self, sql: str):
        if self.fail_on and self.fail_on in sql:
            raise RuntimeError("relation does not exist")
        self.executed.append(sql)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class FakeEngine:
    def __init__(self, fail_on: str | None = None):
        self.conn = FakeConn(fail_on)
        self.isolation_levels: list[str] = []

    def connect(self):
        return self

    def execution_options(self, **kwargs):
        self.isolation_levels.append(kwargs.get("isolation_level", ""))
        return self.conn


def test_migrations_run_in_order():
    """001 must precede the rest: until retention is gone, a backfill fights it."""
    engine = FakeEngine()
    results = db.apply_migrations(engine)  # type: ignore[arg-type]
    assert [r.name for r in results] == list(db.MIGRATIONS)
    assert all(r.applied for r in results)
    assert "001_drop_retention" in engine.conn.executed[0]


def test_migrations_run_with_autocommit():
    """The files carry their own BEGIN/COMMIT, so SQLAlchemy must not open one."""
    engine = FakeEngine()
    db.apply_migrations(engine)  # type: ignore[arg-type]
    assert set(engine.isolation_levels) == {"AUTOCOMMIT"}


def test_a_failing_migration_stops_the_rest():
    """Running 003 after 002 failed would build tables on a half-changed schema."""
    engine = FakeEngine(fail_on="002_add_market_interval")
    results = db.apply_migrations(engine)  # type: ignore[arg-type]
    assert [r.applied for r in results] == [True, False]
    assert results[1].error is not None
    assert len(results) == 2, "003 was never attempted"


def test_count_rows_returns_none_for_a_missing_table():
    """A fresh database has no ohlcv yet; that is an answer, not an error."""
    class Exploding:
        def connect(self):
            raise RuntimeError('relation "ohlcv" does not exist')

    assert db.count_rows(Exploding(), "ohlcv") is None  # type: ignore[arg-type]

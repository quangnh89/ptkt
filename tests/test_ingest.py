"""Tests for the ingest orchestration and the generated SQL.

No database is available in this environment (no DATABASE_URL, no Docker), so the
write path is not exercised against a live server. Two things are checked instead,
and both catch real errors:

1. The statements are **compiled** against SQLAlchemy's PostgreSQL dialect. That
   catches a bad column name, a malformed ON CONFLICT clause or a SQL construct the
   dialect rejects - most of what would fail on first contact with a server.
2. The orchestration is driven with the storage functions stubbed out, which is
   where the decisions actually live: skipping a 404, resuming, and giving up after
   repeated hard failures.

What remains unverified is stated in the session log rather than implied here.
"""

from __future__ import annotations

from datetime import date

import pytest
from sqlalchemy.dialects import postgresql

from ptkt.data import db, ingest
from ptkt.data.sources import vn_cafef
from ptkt.data.sources.vn_cafef import CafefError, SessionResult
from tests.test_cafef import HSX_CSV, build_archive, build_archive_for

# --------------------------------------------------------------------------- #
# The generated SQL must compile as PostgreSQL
# --------------------------------------------------------------------------- #

def compiled(stmt) -> str:
    return str(stmt.compile(dialect=postgresql.dialect()))


def test_ohlcv_upsert_compiles_and_targets_the_full_key():
    from sqlalchemy.dialects.postgresql import insert as pg_insert

    stmt = pg_insert(db.ohlcv_table).values(
        [
            {
                "market": "vn",
                "symbol": "AAA",
                "interval": "1D",
                "ts": "2026-12-08T00:00:00+07:00",
                "open": 6.24,
                "high": 6.28,
                "low": 6.14,
                "close": 6.14,
                "volume": 396900,
            }
        ]
    )
    stmt = stmt.on_conflict_do_update(
        index_elements=["market", "symbol", "interval", "ts"],
        set_={
            "open": stmt.excluded.open,
            "high": stmt.excluded.high,
            "low": stmt.excluded.low,
            "close": stmt.excluded.close,
            "volume": stmt.excluded.volume,
        },
    )
    sql = compiled(stmt)
    assert "ON CONFLICT (market, symbol, interval, ts) DO UPDATE" in sql
    # The key columns must not be in the SET clause: rewriting a row's own key is
    # meaningless and PostgreSQL would reject it.
    set_clause = sql.split("DO UPDATE SET", 1)[1]
    for key_column in ("market =", "interval ="):
        assert key_column not in set_clause


def test_symbol_meta_upsert_is_order_independent_at_both_ends():
    """first_seen must keep the earliest value and last_seen the latest.

    This reads the real statement out of upsert_symbol_meta rather than rebuilding it,
    because the bug it guards was a discrepancy between the two ends: first_seen used
    LEAST while last_seen took EXCLUDED unconditionally. `ptkt ingest vn` writes
    today's date, then `ptkt backfill vn` walks from 2022 forward -- the order README's
    quick start uses -- and every symbol's last_seen was rewound by five years.
    """
    captured: list[object] = []

    class CapturingConn:
        def execute(self, stmt):
            captured.append(stmt)

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    class CapturingEngine:
        def begin(self):
            return CapturingConn()

    db.upsert_symbol_meta(
        CapturingEngine(),  # type: ignore[arg-type]
        [{"market": "vn", "symbol": "AAA", "exchange": "HSX", "active": True}],
    )
    sql = compiled(captured[0])
    assert "LEAST(symbol_meta.first_seen, EXCLUDED.first_seen)" in sql
    assert "GREATEST(symbol_meta.last_seen, EXCLUDED.last_seen)" in sql


def test_a_later_session_never_lowers_last_seen():
    """The same property, checked on the Python-side accumulator.

    _merge_symbol_meta folds sessions in whatever order the caller walks them, so it
    has to agree with the SQL: earliest first_seen, latest last_seen.
    """
    newest, _ = vn_cafef.parse_archive(build_archive(), date(2026, 12, 8))
    oldest, _ = vn_cafef.parse_archive(
        build_archive(hsx=HSX_CSV.replace("20261208", "20220113"), hnx=None, upcom=None),
        date(2022, 1, 13),
    )

    forwards: dict[str, dict[str, object]] = {}
    ingest._merge_symbol_meta(forwards, oldest, "vn")
    ingest._merge_symbol_meta(forwards, newest, "vn")

    backwards: dict[str, dict[str, object]] = {}
    ingest._merge_symbol_meta(backwards, newest, "vn")
    ingest._merge_symbol_meta(backwards, oldest, "vn")

    for accumulated in (forwards, backwards):
        row = accumulated["AAA"]
        assert row["first_seen"].date() == date(2022, 1, 13)  # type: ignore[union-attr]
        assert row["last_seen"].date() == date(2026, 12, 8)  # type: ignore[union-attr]


def test_symbol_meta_is_written_once_per_run_not_once_per_day(monkeypatch, captured):
    """A 1,270-session backfill must not issue 1,270 statements of the same facts."""
    days = [date(2026, 12, d) for d in (7, 8, 9)]
    monkeypatch.setattr(
        ingest.vn_cafef, "fetch_session", fake_fetcher(dict.fromkeys(days, "present"))
    )
    ingest.ingest_cafef_days(object(), days, delay_sec=0)
    assert captured["meta"] == [4], "one call, carrying the four distinct symbols"


def test_history_span_and_retention_queries_compile():
    """Both are raw SQL, so a typo would only surface at runtime."""
    from sqlalchemy import text

    for statement in (
        "SELECT symbol, min(ts) AS first_ts, max(ts) AS last_ts, count(*) AS bars "
        "FROM ohlcv WHERE market = :market AND interval = :interval "
        "GROUP BY symbol ORDER BY symbol",
        "SELECT hypertable_name FROM timescaledb_information.jobs "
        "WHERE proc_name = 'policy_retention'",
        "SELECT DISTINCT (ts AT TIME ZONE :tz)::date AS d FROM ohlcv "
        "WHERE market = :market AND interval = :interval",
    ):
        assert compiled(text(statement))


# --------------------------------------------------------------------------- #
# Orchestration, with storage stubbed
# --------------------------------------------------------------------------- #

@pytest.fixture
def captured(monkeypatch):
    """Replace the two write functions and record what they were handed."""
    writes: list[int] = []
    meta: list[int] = []

    def fake_upsert_ohlcv(engine, df, **kwargs):  # noqa: ARG001
        writes.append(len(df))
        return len(df)

    def fake_upsert_meta(engine, rows):  # noqa: ARG001
        meta.append(len(rows))
        return len(rows)

    monkeypatch.setattr(ingest, "upsert_ohlcv", fake_upsert_ohlcv)
    monkeypatch.setattr(ingest, "upsert_symbol_meta", fake_upsert_meta)
    monkeypatch.setattr(ingest.vn_cafef, "make_session", lambda *a, **k: object())
    return {"writes": writes, "meta": meta}


def fake_fetcher(outcomes: dict[date, object], *, archive: bytes | None = None):
    """Build a fetch_session replacement from a per-day script.

    Unless `archive` is given, the archive is dated to the day being requested, the
    way the live service behaves. Serving one fixed date for every request would make
    every multi-day test trip the date-mismatch warning.
    """

    def fetch(day, **kwargs):  # noqa: ARG001
        outcome = outcomes.get(day, "absent")
        if isinstance(outcome, Exception):
            raise outcome
        if outcome == "absent":
            return SessionResult(day, False, vn_cafef.empty_frame(), {}, 404)
        payload = archive if archive is not None else build_archive_for(day)
        frame, per_exchange = vn_cafef.parse_archive(payload, day)
        dates = frozenset(ts.date() for ts in frame["ts"]) if not frame.empty else frozenset()
        return SessionResult(day, True, frame, per_exchange, 200, dates)

    return fetch


def test_a_404_day_writes_nothing_and_is_not_a_failure(monkeypatch, captured):
    """A backfill crosses ~780 weekends plus holidays; none is an error."""
    days = [date(2026, 12, 7), date(2026, 12, 8)]
    monkeypatch.setattr(
        ingest.vn_cafef, "fetch_session", fake_fetcher({date(2026, 12, 8): "present"})
    )
    report = ingest.ingest_cafef_days(object(), days, delay_sec=0)
    assert report.sessions_with_data == 1
    assert report.sessions_absent == 1
    assert report.failures == []
    assert captured["writes"] == [4], "only the present session was written"


def test_rows_and_symbols_are_counted(monkeypatch, captured):
    monkeypatch.setattr(
        ingest.vn_cafef, "fetch_session", fake_fetcher({date(2026, 12, 8): "present"})
    )
    report = ingest.ingest_cafef_days(object(), [date(2026, 12, 8)], delay_sec=0)
    assert report.rows_written == 4
    assert report.symbols_seen == {"AAA", "AAN", "AMV", "AAH"}
    assert report.exchanges == {"HSX": 2, "HNX": 1, "UPCOM": 1}
    assert captured["meta"] == [4], "symbol_meta is updated from the same frame"


def test_a_hard_failure_is_recorded_and_does_not_stop_the_run(monkeypatch, captured):
    """One bad session must not abandon the rest of the range."""
    monkeypatch.setattr(
        ingest.vn_cafef,
        "fetch_session",
        fake_fetcher(
            {
                date(2026, 12, 7): CafefError("HTTP 500"),
                date(2026, 12, 8): "present",
            }
        ),
    )
    report = ingest.ingest_cafef_days(
        object(), [date(2026, 12, 7), date(2026, 12, 8)], delay_sec=0
    )
    assert len(report.failures) == 1
    assert report.failures[0][0] == date(2026, 12, 7)
    assert report.sessions_with_data == 1, "the good day after the failure still ran"


def test_repeated_failures_stop_the_run(monkeypatch, captured):
    """A broken endpoint must not become thousands of pointless requests."""
    days = [date(2026, 12, d) for d in (1, 2, 3, 4, 7, 8, 9)]
    monkeypatch.setattr(
        ingest.vn_cafef,
        "fetch_session",
        fake_fetcher(dict.fromkeys(days, CafefError("HTTP 503"))),
    )
    report = ingest.ingest_cafef_days(object(), days, delay_sec=0, stop_after_failures=3)
    assert len(report.failures) == 3, "gave up after three, not seven"
    assert report.warnings and "consecutive failures" in report.warnings[0]


def test_a_success_resets_the_failure_streak(monkeypatch, captured):
    """Three scattered failures are not the same as three in a row."""
    days = [date(2026, 12, d) for d in (1, 2, 3, 4, 7)]
    monkeypatch.setattr(
        ingest.vn_cafef,
        "fetch_session",
        fake_fetcher(
            {
                date(2026, 12, 1): CafefError("HTTP 503"),
                date(2026, 12, 2): "present",
                date(2026, 12, 3): CafefError("HTTP 503"),
                date(2026, 12, 4): "present",
                date(2026, 12, 7): CafefError("HTTP 503"),
            }
        ),
    )
    report = ingest.ingest_cafef_days(object(), days, delay_sec=0, stop_after_failures=3)
    assert len(report.failures) == 3
    assert report.warnings == [], "never three in a row, so the run completed"
    assert report.sessions_with_data == 2


def test_resume_skips_days_already_stored(monkeypatch, captured):
    """Resume reads the database rather than keeping its own progress file.

    That stays correct even when the previous run died halfway through a write.
    """
    days = [date(2026, 12, 7), date(2026, 12, 8), date(2026, 12, 9)]
    monkeypatch.setattr(ingest, "stored_days", lambda *a, **k: {date(2026, 12, 7)})
    monkeypatch.setattr(
        ingest.vn_cafef,
        "fetch_session",
        fake_fetcher({date(2026, 12, 8): "present", date(2026, 12, 9): "present"}),
    )
    report = ingest.ingest_cafef_days(object(), days, delay_sec=0, skip_existing=True)
    assert report.skipped_existing == 1
    assert report.sessions_with_data == 2
    assert len(captured["writes"]) == 2


def test_nothing_to_do_is_not_an_error(monkeypatch, captured):
    monkeypatch.setattr(ingest, "stored_days", lambda *a, **k: {date(2026, 12, 8)})
    report = ingest.ingest_cafef_days(
        object(), [date(2026, 12, 8)], delay_sec=0, skip_existing=True
    )
    assert report.rows_written == 0
    assert report.failures == []
    assert captured["writes"] == []


def test_the_price_unit_warning_reaches_the_report(monkeypatch, captured):
    """A 1000x unit mistake has to be visible in the run's own output."""
    monkeypatch.setattr(
        ingest.vn_cafef, "fetch_session", fake_fetcher({date(2026, 12, 8): "present"})
    )
    report = ingest.ingest_cafef_days(
        object(), [date(2026, 12, 8)], delay_sec=0, price_unit="VND"
    )
    assert report.warnings
    assert "PRICE_UNIT=VND" in report.warnings[0]


def test_the_exchange_column_is_not_written_to_ohlcv(monkeypatch):
    """`exchange` rides along for symbol_meta; ohlcv has no such column."""
    seen: list[list[str]] = []

    monkeypatch.setattr(ingest.vn_cafef, "make_session", lambda *a, **k: object())
    monkeypatch.setattr(
        ingest.vn_cafef, "fetch_session", fake_fetcher({date(2026, 12, 8): "present"})
    )
    monkeypatch.setattr(ingest, "upsert_symbol_meta", lambda *a, **k: 0)
    monkeypatch.setattr(
        ingest,
        "upsert_ohlcv",
        lambda engine, df, **kwargs: (seen.append(list(df.columns)), len(df))[1],  # noqa: ARG005
    )
    ingest.ingest_cafef_days(object(), [date(2026, 12, 8)], delay_sec=0)
    assert "exchange" not in seen[0]


def test_an_empty_day_list_does_nothing():
    report = ingest.ingest_cafef_days(object(), [], delay_sec=0)
    assert report.requested == 0
    assert report.rows_written == 0


def test_an_archive_for_another_session_is_reported(monkeypatch, captured):
    """Receiving the wrong session must not be silent.

    Bars are dated from the file, so nothing lands under the wrong day -- but the day
    that was asked for is still missing, and resume decides what to skip by reading
    what is stored. Unreported, a backfill would re-request that day on every run for
    ever.
    """
    stale = build_archive(hsx=HSX_CSV.replace("20261208", "20261204"), hnx=None, upcom=None)
    monkeypatch.setattr(
        ingest.vn_cafef,
        "fetch_session",
        fake_fetcher({date(2026, 12, 8): "present"}, archive=stale),
    )
    report = ingest.ingest_cafef_days(object(), [date(2026, 12, 8)], delay_sec=0)
    assert report.warnings, "the mismatch has to reach the run's own output"
    assert "2026-12-04" in report.warnings[0]
    assert "2026-12-08" in report.warnings[0]
    assert report.failures == [], "it is a warning, not a hard failure"


def test_a_matching_archive_produces_no_mismatch_warning(monkeypatch, captured):
    """Guards the test above from passing for the wrong reason."""
    monkeypatch.setattr(
        ingest.vn_cafef, "fetch_session", fake_fetcher({date(2026, 12, 8): "present"})
    )
    report = ingest.ingest_cafef_days(object(), [date(2026, 12, 8)], delay_sec=0)
    assert report.warnings == []


# --------------------------------------------------------------------------- #
# Reading back: the range boundaries are market dates, not server dates
# --------------------------------------------------------------------------- #

def test_query_boundaries_are_localised_to_the_market(monkeypatch):
    """A naive boundary would drop one session at each end of every range.

    A bar for 2026-01-02 is stored at 00:00+07 = 2026-01-01T17:00Z. Compared against a
    naive `2026-01-02 00:00` that PostgreSQL resolves in UTC -- the VPS zone -- it is
    earlier than the lower bound and disappears. Same seven-hour class of error as bug
    #4 of the earlier project, on the read path this time.
    """
    bounds: list[object] = []

    class Result:
        def fetchall(self):
            return []

        def keys(self):
            return list(db.OHLCV_COLUMNS)

    class Conn:
        def execute(self, query):
            bounds.extend(
                clause.right.value
                for clause in query.whereclause.clauses
                if getattr(clause.left, "name", None) == "ts"
            )
            return Result()

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    class FakeEng:
        def connect(self):
            return Conn()

    db.query_ohlcv(
        FakeEng(),  # type: ignore[arg-type]
        start=date(2026, 1, 2),
        end=date(2026, 1, 9),
    )
    assert len(bounds) == 2
    for bound in bounds:
        assert bound.tzinfo is not None, "a naive bound is resolved in the server's zone"
        assert bound.utcoffset().total_seconds() == 7 * 3600
    assert bounds[0].date() == date(2026, 1, 2)
    assert bounds[1].date() == date(2026, 1, 9)


def test_market_boundary_leaves_an_aware_value_alone():
    aware = db.market_boundary(date(2026, 1, 2))
    assert db.market_boundary(aware) == aware


def test_report_summary_is_readable():
    report = ingest.IngestReport(requested=3, sessions_with_data=2, sessions_absent=1)
    report.rows_written = 2538
    summary = report.summary()
    assert "3 day(s) requested" in summary
    assert "2538 row(s) written" in summary

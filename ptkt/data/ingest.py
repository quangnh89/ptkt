"""Orchestration: pull sessions from a source and write them to storage.

Ingest iterates over *days*, because CafeF is a session-scoped source: one request
returns the whole market. A backfill is therefore a loop over trading days, and it
has to be interruptible - 15 years is roughly 3,900 requests against a free service.

Resume works off the data already stored rather than a progress file. Before
starting, the days already present are read out of the database and skipped. That
makes resume correct even if the previous run died mid-write, and it needs no state
of its own.
"""

from __future__ import annotations

import logging
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import date

import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine

from ptkt.data.db import upsert_ohlcv, upsert_symbol_meta
from ptkt.data.sources import vn_cafef
from ptkt.data.sources._common import HCM, session_days
from ptkt.data.sources.vn_cafef import CafefError, SessionResult

log = logging.getLogger(__name__)


@dataclass
class IngestReport:
    """What a run actually did, in enough detail to put in a session log."""

    requested: int = 0
    sessions_with_data: int = 0
    sessions_absent: int = 0
    skipped_existing: int = 0
    rows_written: int = 0
    symbols_seen: set[str] = field(default_factory=set)
    exchanges: dict[str, int] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)
    failures: list[tuple[date, str]] = field(default_factory=list)

    def note_session(self, result: SessionResult) -> None:
        if result.present:
            self.sessions_with_data += 1
            for exchange, count in result.exchanges.items():
                self.exchanges[exchange] = self.exchanges.get(exchange, 0) + count
        else:
            self.sessions_absent += 1

    def summary(self) -> str:
        parts = [
            f"{self.requested} day(s) requested",
            f"{self.sessions_with_data} with data",
            f"{self.sessions_absent} with no session",
            f"{self.rows_written} row(s) written",
            f"{len(self.symbols_seen)} symbol(s)",
        ]
        if self.skipped_existing:
            parts.append(f"{self.skipped_existing} already stored")
        if self.failures:
            parts.append(f"{len(self.failures)} failure(s)")
        return ", ".join(parts)


def stored_days(
    engine: Engine, *, market: str = "vn", interval: str = "1D", tz_name: str = HCM
) -> set[date]:
    """Local-market dates that already have at least one bar.

    The cast runs in the database and in the market's own timezone, so a bar stored
    at 00:00+07 counts as its own date rather than the previous UTC day.
    """
    query = text(
        "SELECT DISTINCT (ts AT TIME ZONE :tz)::date AS d FROM ohlcv "
        "WHERE market = :market AND interval = :interval"
    )
    with engine.connect() as conn:
        rows = conn.execute(
            query, {"tz": tz_name, "market": market, "interval": interval}
        ).fetchall()
    return {row[0] for row in rows}


def _merge_symbol_meta(
    accumulator: dict[str, dict[str, object]], frame: pd.DataFrame, market: str
) -> dict[str, dict[str, object]]:
    """Fold one session's symbols into a running symbol_meta batch.

    Accumulating rather than writing per day keeps a backfill to one statement at the
    end instead of one per session. ``first_seen`` keeps the earliest timestamp seen
    and ``last_seen`` the latest, so the result does not depend on whether the caller
    walked the calendar forwards or backwards -- the same property the SQL upsert
    enforces with LEAST/GREATEST.
    """
    if frame.empty or "exchange" not in frame.columns:
        return accumulator
    for symbol, chunk in frame.groupby("symbol", sort=True):
        exchange = chunk["exchange"].dropna()
        first = chunk["ts"].min().to_pydatetime()
        last = chunk["ts"].max().to_pydatetime()
        key = str(symbol)
        existing = accumulator.get(key)
        if existing is None:
            accumulator[key] = {
                "market": market,
                "symbol": key,
                "exchange": str(exchange.iloc[0]) if not exchange.empty else None,
                "first_seen": first,
                "last_seen": last,
                "active": True,
            }
            continue
        existing["first_seen"] = min(existing["first_seen"], first)  # type: ignore[type-var]
        existing["last_seen"] = max(existing["last_seen"], last)  # type: ignore[type-var]
        if existing["exchange"] is None and not exchange.empty:
            existing["exchange"] = str(exchange.iloc[0])
    return accumulator


def ingest_cafef_days(
    engine: Engine,
    days: list[date],
    *,
    base_url: str = vn_cafef.DEFAULT_BASE_URL,
    delay_sec: float = 1.0,
    timeout_sec: float = 30.0,
    tz_name: str = HCM,
    price_unit: str = "KVND",
    market: str = "vn",
    skip_existing: bool = False,
    stop_after_failures: int = 5,
    progress: Callable[[date, SessionResult], None] | None = None,
) -> IngestReport:
    """Fetch and store the given sessions.

    Args:
        days: trading days to request, oldest first.
        skip_existing: skip days already stored. Makes a backfill resumable.
        stop_after_failures: give up after this many consecutive hard failures, so a
            broken endpoint does not turn into thousands of pointless requests. A
            404 is not a failure.
    """
    report = IngestReport(requested=len(days))
    if not days:
        return report

    todo = list(days)
    if skip_existing:
        present = stored_days(engine, market=market, interval="1D", tz_name=tz_name)
        before = len(todo)
        todo = [day for day in todo if day not in present]
        report.skipped_existing = before - len(todo)

    if not todo:
        log.info("Nothing to do: all %d requested day(s) are already stored.", len(days))
        return report

    http = vn_cafef.make_session(timeout_sec)
    consecutive_failures = 0
    unit_checked = False
    # symbol_meta is accumulated and written once at the end. Writing it per day made
    # a 1,270-session backfill issue 1,270 statements of ~1,100 rows each, all of them
    # restating the same facts about the same symbols.
    meta: dict[str, dict[str, object]] = {}
    last_index = len(todo) - 1

    for index, day in enumerate(todo):
        try:
            result = vn_cafef.fetch_session(
                day, session=http, base_url=base_url, timeout=timeout_sec, tz_name=tz_name
            )
        except CafefError as exc:
            consecutive_failures += 1
            report.failures.append((day, str(exc)))
            log.warning("%s: %s", day, exc)
            if consecutive_failures >= stop_after_failures:
                report.warnings.append(
                    f"Stopped after {consecutive_failures} consecutive failures; "
                    f"last was {day:%Y-%m-%d}. Nothing beyond that day was requested."
                )
                break
            if index != last_index:
                time.sleep(delay_sec)
            continue

        consecutive_failures = 0
        report.note_session(result)

        mismatch = result.date_mismatch
        if mismatch:
            report.warnings.append(mismatch)

        if result.present and not result.frame.empty:
            if not unit_checked:
                for problem in vn_cafef.check_price_unit(result.frame, price_unit):
                    report.warnings.append(problem)
                    log.warning("%s", problem)
                unit_checked = True
            bars = result.frame.drop(columns=["exchange"], errors="ignore")
            report.rows_written += upsert_ohlcv(engine, bars)
            report.symbols_seen.update(result.frame["symbol"].tolist())
            _merge_symbol_meta(meta, result.frame, market)

        if progress is not None:
            progress(day, result)
        if index != last_index:
            time.sleep(delay_sec)

    if meta:
        upsert_symbol_meta(engine, list(meta.values()))
    return report


def backfill_range(
    engine: Engine,
    start: date,
    end: date,
    **kwargs: object,
) -> IngestReport:
    """Ingest every weekday in ``[start, end]``, skipping what is already stored."""
    kwargs.setdefault("skip_existing", True)
    return ingest_cafef_days(engine, session_days(start, end), **kwargs)  # type: ignore[arg-type]


# `iter_sessions` used to live here: it yielded sessions without touching a database.
# Nothing ever called it -- `ptkt probe-source` does its own loop so it can render a
# row per day as it goes -- and it silently ignored tz_name. Removed rather than
# fixed; an unused helper that is wrong in a way no test can see is worse than none.

"""Helpers shared by the source adapters.

The canonical frame every adapter returns has exactly these columns:

    market, symbol, interval, ts, open, high, low, close, volume

``ts`` is always timezone-aware. For a daily bar it is local-market midnight, so a
Vietnamese session on 2026-12-08 is ``2026-12-08 00:00:00+07:00``. The earlier
project built daily bars at 00:00 UTC while documenting them as +07:00, which
shifted every bar into the previous day; pinning the convention in one place is the
fix.
"""

from __future__ import annotations

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import pandas as pd

CANONICAL_COLUMNS = (
    "market",
    "symbol",
    "interval",
    "ts",
    "open",
    "high",
    "low",
    "close",
    "volume",
)

HCM = "Asia/Ho_Chi_Minh"


def local_today(tz_name: str = HCM) -> date:
    """Today's date in the market's timezone, not the server's.

    The VPS runs UTC, where "today" flips seven hours early relative to Ho Chi Minh
    City. Every date decision goes through here.
    """
    return datetime.now(ZoneInfo(tz_name)).date()


def daily_bar_ts(day: date, tz_name: str = HCM) -> pd.Timestamp:
    """The canonical timestamp for a daily bar: local midnight, tz-aware."""
    return pd.Timestamp(
        year=day.year, month=day.month, day=day.day, tz=ZoneInfo(tz_name)
    )


def parse_datenum(datenum: int | str) -> date:
    """Decode the ``YYYYMMDD`` integer that Amibroker-format files use."""
    value = int(datenum)
    year, rest = divmod(value, 10_000)
    month, day = divmod(rest, 100)
    return date(year, month, day)


def session_days(start: date, end: date) -> list[date]:
    """Weekdays in ``[start, end]``, oldest first.

    Weekends are skipped because the source has no file for them. Public holidays
    are not knowable in advance here, so they are requested and come back as a 404,
    which the caller treats as "no session" rather than an error.
    """
    if start > end:
        return []
    days: list[date] = []
    current = start
    while current <= end:
        if current.weekday() < 5:
            days.append(current)
        current += timedelta(days=1)
    return days


def empty_frame() -> pd.DataFrame:
    return pd.DataFrame(columns=list(CANONICAL_COLUMNS))


def finalize(df: pd.DataFrame) -> pd.DataFrame:
    """Coerce types, drop unusable rows, and order the columns canonically.

    A row is unusable if any OHLCV field or the timestamp failed to parse. Dropping
    it is better than storing a NaN that later reads as a gap in the market.
    """
    if df.empty:
        return empty_frame()
    out = df.copy()
    for column in ("open", "high", "low", "close", "volume"):
        out[column] = pd.to_numeric(out[column], errors="coerce")
    out["symbol"] = out["symbol"].astype(str).str.strip().str.upper()
    out = out.dropna(subset=["symbol", "ts", "open", "high", "low", "close", "volume"])
    out = out[out["symbol"] != ""]
    return out.loc[:, list(CANONICAL_COLUMNS)].reset_index(drop=True)

"""Tests for the daily-to-weekly resample.

The test that matters most is ``test_weekly_bar_never_contains_a_future_session``.
KT06 gates entries on the weekly frame, so if a weekly bar is stamped earlier than
the data inside it, every weekly indicator sees the future and the gate silently
becomes an oracle. That failure leaves the row count unchanged, so only an explicit
test catches it.
"""

from __future__ import annotations

from datetime import date

import pandas as pd
import pytest

from ptkt.data.resample import to_weekly
from ptkt.data.sources._common import daily_bar_ts


def daily(days: list[tuple[date, float, float, float, float, float]], symbol: str = "AAA"):
    return pd.DataFrame(
        {
            "market": "vn",
            "symbol": symbol,
            "interval": "1D",
            "ts": [daily_bar_ts(day) for day, *_ in days],
            "open": [row[1] for row in days],
            "high": [row[2] for row in days],
            "low": [row[3] for row in days],
            "close": [row[4] for row in days],
            "volume": [row[5] for row in days],
        }
    )


# A full week: Monday 2026-12-07 through Friday 2026-12-11.
FULL_WEEK = [
    (date(2026, 12, 7), 10.0, 11.0, 9.5, 10.5, 100),
    (date(2026, 12, 8), 10.5, 12.0, 10.0, 11.5, 200),
    (date(2026, 12, 9), 11.5, 11.8, 10.8, 11.0, 150),
    (date(2026, 12, 10), 11.0, 13.0, 10.9, 12.5, 300),
    (date(2026, 12, 11), 12.5, 12.8, 12.0, 12.2, 250),
]


def test_weekly_bar_aggregates_the_week():
    weekly = to_weekly(daily(FULL_WEEK))
    assert len(weekly) == 1
    bar = weekly.iloc[0]
    assert bar["open"] == 10.0, "open is Monday's open"
    assert bar["high"] == 13.0, "high is the week's maximum"
    assert bar["low"] == 9.5, "low is the week's minimum"
    assert bar["close"] == 12.2, "close is Friday's close"
    assert bar["volume"] == 1000, "volume is the week's sum"
    assert bar["interval"] == "1W"
    assert bar["sessions"] == 5


def test_weekly_bar_is_stamped_with_its_last_session():
    weekly = to_weekly(daily(FULL_WEEK))
    ts = weekly["ts"].iloc[0]
    assert (ts.year, ts.month, ts.day) == (2026, 12, 11), "Friday, not Monday"


def test_weekly_bar_never_contains_a_future_session():
    """Every bar's timestamp must be >= every daily bar folded into it.

    Stamping by the Monday would put a bar dated 2026-12-07 in possession of
    Friday's close, which is look-ahead that no row count reveals.
    """
    frame = daily(FULL_WEEK)
    weekly = to_weekly(frame)
    for _, bar in weekly.iterrows():
        contained = frame[
            (frame["ts"] >= bar["ts"] - pd.Timedelta(days=6)) & (frame["ts"] <= bar["ts"])
        ]
        assert len(contained) == bar["sessions"]
        assert contained["ts"].max() <= bar["ts"]


def test_an_unfinished_week_is_marked_partial_and_grows():
    """Mid-week the bar exists, is flagged, and holds only what has happened."""
    through_wednesday = to_weekly(daily(FULL_WEEK[:3]))
    assert len(through_wednesday) == 1
    bar = through_wednesday.iloc[0]
    assert bool(bar["partial"]) is True
    assert bar["sessions"] == 3
    assert bar["close"] == 11.0, "Wednesday's close, because Thursday has not happened"
    assert (bar["ts"].month, bar["ts"].day) == (12, 9)

    complete = to_weekly(daily(FULL_WEEK))
    assert bool(complete.iloc[0]["partial"]) is False


def test_partial_weeks_can_be_dropped_for_backtesting():
    weekly = to_weekly(daily(FULL_WEEK[:3]), keep_partial=False)
    assert weekly.empty


def test_a_week_that_ended_on_a_holiday_friday_is_not_partial():
    """⭐ The bug: `partial` used to mean "this week has no Friday".

    2026-12-11 is a Friday. If it were a public holiday the week would end on
    Thursday, and the first version marked that week partial for ever -- so with
    `keep_partial=False`, the backtest path, the whole week silently vanished from the
    data. The Vietnamese calendar has Tet and several other breaks every year, so this
    is not a hypothetical.

    A week is finished once a later session exists, whatever weekday it ended on.
    """
    short_week = FULL_WEEK[:4]  # Monday..Thursday; Friday the 11th did not trade
    next_week = [(date(2026, 12, 14), 12.0, 12.0, 12.0, 12.0, 50)]
    weekly = to_weekly(daily(short_week + next_week))

    assert len(weekly) == 2
    holiday_week = weekly.iloc[0]
    assert (holiday_week["ts"].month, holiday_week["ts"].day) == (12, 10), "ends Thursday"
    assert bool(holiday_week["partial"]) is False, "a later session exists, so it is done"

    kept = to_weekly(daily(short_week + next_week), keep_partial=False)
    assert (date(2026, 12, 10)) in {ts.date() for ts in kept["ts"]}, (
        "the holiday-shortened week must survive a backtest resample"
    )


def test_the_newest_week_is_still_partial_until_it_reaches_friday():
    """Guards the test above from turning every week into a complete one."""
    weekly = to_weekly(daily(FULL_WEEK[:4]))
    assert len(weekly) == 1
    assert bool(weekly.iloc[0]["partial"]) is True, "nothing later exists yet"


def test_partial_is_judged_per_symbol():
    """One symbol being up to date must not declare another symbol's week finished."""
    stale = daily(FULL_WEEK[:3], "STALE")
    fresh = pd.concat(
        [daily(FULL_WEEK, "FRESH"), daily([(date(2026, 12, 14), 1.0, 1.0, 1.0, 1.0, 1)], "FRESH")],
        ignore_index=True,
    )
    weekly = to_weekly(pd.concat([stale, fresh], ignore_index=True))
    by_symbol = {
        (row["symbol"], row["ts"].date()): bool(row["partial"]) for _, row in weekly.iterrows()
    }
    assert by_symbol[("STALE", date(2026, 12, 9))] is True, "Wednesday, and nothing later"
    assert by_symbol[("FRESH", date(2026, 12, 11))] is False, "Friday, and a later week exists"


def test_weeks_are_split_across_a_year_boundary():
    """ISO week numbering keeps the boundary stable at New Year.

    2026-12-31 is a Thursday in ISO week 53; 2027-01-04 is the Monday of week 1.
    """
    rows = [
        (date(2026, 12, 31), 10.0, 10.0, 10.0, 10.0, 10),
        (date(2027, 1, 4), 20.0, 20.0, 20.0, 20.0, 20),
    ]
    weekly = to_weekly(daily(rows))
    assert len(weekly) == 2, "a December bar and a January bar, not one merged bar"
    assert list(weekly["close"]) == [10.0, 20.0]


def test_symbols_do_not_bleed_into_each_other():
    frame = pd.concat([daily(FULL_WEEK, "AAA"), daily(FULL_WEEK, "BBB")], ignore_index=True)
    weekly = to_weekly(frame)
    assert len(weekly) == 2
    assert set(weekly["symbol"]) == {"AAA", "BBB"}
    assert all(weekly["volume"] == 1000), "each symbol keeps its own volume"


def test_naive_timestamps_are_refused():
    """A naive timestamp makes the week boundary depend on the server's locale."""
    frame = daily(FULL_WEEK)
    frame["ts"] = frame["ts"].dt.tz_localize(None)
    with pytest.raises(ValueError, match="timezone"):
        to_weekly(frame)


def test_empty_input_gives_empty_output():
    empty = pd.DataFrame(
        columns=["market", "symbol", "interval", "ts", "open", "high", "low", "close", "volume"]
    )
    assert to_weekly(empty).empty


def test_a_weekly_frame_is_writable_without_reshaping():
    """⭐ The seam between resample.py and db.py, asserted from both sides.

    `to_weekly` has existed since 2026-12-09, but nothing wrote its output until
    `ohlcv` gained `sessions` and `partial` on 2026-12-15. The two modules agree on a
    column set only by convention, and a rename on either side would surface as a
    runtime error during `ptkt resample-weekly` rather than here.
    """
    from ptkt.data import db

    weekly = to_weekly(
        daily(
            [
                (date(2026, 12, 7), 6.0, 6.2, 5.9, 6.1, 100.0),
                (date(2026, 12, 8), 6.1, 6.4, 6.0, 6.3, 120.0),
                (date(2026, 12, 11), 6.3, 6.6, 6.2, 6.5, 150.0),
            ]
        )
    )
    assert not weekly.empty

    # Every column db.upsert_ohlcv requires, and nothing it would have to invent.
    for column in db.OHLCV_COLUMNS:
        assert column in weekly.columns, f"to_weekly does not produce {column!r}"
    for column in db.OHLCV_RESAMPLE_COLUMNS:
        assert column in weekly.columns, f"to_weekly does not produce {column!r}"

    # And the records actually build, with the numpy scalars cast for the driver.
    records = db._records(weekly)
    assert isinstance(records[0]["sessions"], int)
    assert isinstance(records[0]["partial"], bool)


def test_every_resampled_interval_has_somewhere_to_be_stored():
    """A bar whose interval has no partition is refused by PostgreSQL outright.

    `ohlcv` has no DEFAULT partition on purpose, so `to_weekly` writing an interval
    that `db.STORED_INTERVALS` does not list would fail every insert. Cheap to pin,
    and it is the kind of mismatch a rename introduces.
    """
    from ptkt.data import db

    weekly = to_weekly(
        daily([(date(2026, 12, 7), 6.0, 6.2, 5.9, 6.1, 100.0)])
    )
    assert set(weekly["interval"]) <= set(db.STORED_INTERVALS)

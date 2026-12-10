"""Build the weekly frame from daily bars.

KT06 gates entries on the weekly frame: price must not sit below both the weekly
Tenkan and the weekly Kijun (``materials/kt06/bai8.md:400-401``). Neither earlier
prototype had a weekly frame at all, so this is new rather than ported.

**The labelling convention is the whole point of this module.** A weekly bar is
stamped with the *last session it contains*, not the Monday of its week. Stamp it
with the Monday and a bar dated 2026-12-07 would, by Thursday, already contain
Wednesday's close - a value that did not exist on the 7th. Any indicator computed
from such a series looks into the future, and the mistake is invisible because the
series still has one row per week.

Stamping by the last contained session makes the timestamp an honest "as of": the
bar dated 2026-12-09 contains Monday through Wednesday and nothing later. A week
still in progress therefore produces a bar that grows as the week goes on, which is
correct and is what ``partial`` marks.

❗``sessions`` and ``partial`` are **not** columns of ``ohlcv`` (see
``db.OHLCV_COLUMNS``), so writing a weekly bar to the database loses them: a
half-finished week would be indistinguishable from a complete one once stored. Until
that is decided -- an extra column, or only ever storing complete weeks -- nothing
writes ``interval="1W"`` to the database. See docs/rollout-plan.md, Phase 2.
"""

from __future__ import annotations

import pandas as pd

_AGG = {
    "open": "first",
    "high": "max",
    "low": "min",
    "close": "last",
    "volume": "sum",
}


def to_weekly(df: pd.DataFrame, *, keep_partial: bool = True) -> pd.DataFrame:
    """Resample daily bars to weekly, per symbol.

    Args:
        df: canonical daily frame.
        keep_partial: keep the in-progress week. Scanning live data wants it;
            a backtest generally does not.

    Returns the canonical frame with ``interval="1W"``, plus two extra columns:
    ``sessions`` (how many daily bars went into the bar) and ``partial`` (whether
    more sessions of that week may still arrive).

    ❗``partial`` is **not** "this week contains a Friday". The first version tested
    exactly that, and a week whose Friday was a public holiday -- Tet and several
    other breaks every year on this market -- stayed ``partial=True`` for ever. With
    ``keep_partial=False``, which is the backtest path, that whole week then vanished
    from the data, and nothing said so.

    A week is finished once a later session exists, whatever weekday it ended on. So
    only the newest week of a symbol can be partial, and it is partial until it
    reaches a Friday. A week that ended on Thursday and is still the newest stays
    partial, which is the honest answer: nothing here can know yet whether Friday
    will trade.
    """
    if df.empty:
        out = df.copy()
        for column in ("sessions", "partial"):
            if column not in out.columns:
                out[column] = pd.Series(dtype="object")
        return out

    frame = df.copy()
    frame["ts"] = pd.to_datetime(frame["ts"], utc=False)
    if frame["ts"].dt.tz is None:
        raise ValueError(
            "Daily bars must carry a timezone before resampling; naive timestamps "
            "make the week boundary depend on the server's locale."
        )
    frame = frame.sort_values(["market", "symbol", "ts"])

    # Group by ISO year and week so the boundary does not drift across New Year.
    iso = frame["ts"].dt.isocalendar()
    frame["_iso_year"] = iso["year"].to_numpy()
    frame["_iso_week"] = iso["week"].to_numpy()

    grouped = frame.groupby(["market", "symbol", "_iso_year", "_iso_week"], sort=True)
    weekly = grouped.agg(**{name: (name, how) for name, how in _AGG.items()})
    weekly["ts"] = grouped["ts"].max()
    weekly["sessions"] = grouped["ts"].size()
    weekly = weekly.reset_index()
    weekly["interval"] = "1W"

    # Only the newest week of a symbol can still grow, and it stops being partial
    # once it reaches a Friday. day_of_week: Monday 0 ... Friday 4.
    newest = weekly.groupby(["market", "symbol"], sort=False)["ts"].transform("max")
    weekly["partial"] = weekly["ts"].eq(newest) & weekly["ts"].dt.day_of_week.lt(4)

    if not keep_partial:
        weekly = weekly[~weekly["partial"]]

    columns = [
        "market", "symbol", "interval", "ts",
        "open", "high", "low", "close", "volume",
        "sessions", "partial",
    ]
    return weekly.loc[:, columns].sort_values(["market", "symbol", "ts"]).reset_index(drop=True)

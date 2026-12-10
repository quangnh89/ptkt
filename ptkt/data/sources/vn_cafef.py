"""CafeF end-of-day archive: the whole Vietnamese market, one session per request.

CafeF publishes a zip per trading session at

    <base_url>/<YYYYMMDD>/CafeF.SolieuGD.<DDMMYYYY>.zip

holding one Amibroker-format CSV per exchange. Measured on 2026-12-09 against the
2026-12-08 session: 15,420 bytes, three CSVs, 791 + 181 + 297 = 1,269 rows, columns
``<Ticker>,<DTYYYYMMDD>,<Open>,<High>,<Low>,<Close>,<Volume>``.

Three properties shape this module.

**It is session-scoped, not symbol-scoped.** One request yields every symbol, so
ingest iterates over *days*. The earlier implementation looped over symbols and then
broke out of the loop after the first one
(``materials/stock-screener/app/src/fetch_data.py:182``), which worked but hid the
real shape of the source; it also needed a symbol list from the database, so an
empty database could not be filled.

**Prices are in thousands of dong.** ``AAA`` closing at ``6.14`` means 6,140 VND.
Rows are stored in the source's own unit and ``PRICE_UNIT=KVND`` records that, so
the figure in the database always matches the figure CafeF published.

**A missing session is normal.** Weekends and holidays return 404 with a JSON body
(measured: 2026-12-05, a Saturday). That is "no session", not a failure.
"""

from __future__ import annotations

import io
import logging
import re
import zipfile
from dataclasses import dataclass
from datetime import date

import pandas as pd
import requests

from ptkt.data.sources._common import HCM, daily_bar_ts, empty_frame, finalize, parse_datenum

log = logging.getLogger(__name__)

DEFAULT_BASE_URL = "https://cafef1.mediacdn.vn/data/ami_data"

# The archive does not go back indefinitely. Measured 2026-12-09 by bisection:
# 2022-01-13 returns 200 with 1,108 rows, while 2022-01-12, 2022-01-11, 2022-01-10,
# 2022-01-07, 2022-01-06 and every older date sampled (2021-06-09, 2020-06-09,
# 2020-01-02, 2019-06-11, 2018-06-11, 2016-06-09, 2015-01-02, 2010-01-04) return 404.
#
# Consequence worth stating plainly: CafeF yields roughly five years of history, not
# the fifteen the KT06 backtest reference used (bai7.md ran 808 symbols over
# 2010-2024). Deeper history has to come from FireAnt, on a Windows machine. Asking
# for earlier dates is not an error, it just wastes requests on guaranteed 404s.
EARLIEST_SESSION = date(2022, 1, 13)

# CafeF rejects a bare request; it wants to look like navigation from its own site.
_HEADERS = {
    "referer": "https://cafef.vn/",
    "user-agent": "ptkt-screener/0.1 (OHLCV ingest)",
}
_WARMUP_URL = "https://cafef.vn/du-lieu/du-lieu-download.chn"

_COLUMN_MAP = {
    "<Ticker>": "symbol",
    "<DTYYYYMMDD>": "datenum",
    "<Open>": "open",
    "<High>": "high",
    "<Low>": "low",
    "<Close>": "close",
    "<Volume>": "volume",
}

# CafeF.HSX.08.12.2026.csv -> HSX
_EXCHANGE_RE = re.compile(r"^CafeF\.(?P<exchange>[A-Za-z0-9]+)\.", re.IGNORECASE)


class CafefError(RuntimeError):
    """The request failed for a reason other than "this session does not exist"."""


@dataclass(frozen=True)
class SessionResult:
    """Outcome of asking for one session.

    ``present=False`` with no error means CafeF has no file for that day, which is
    the expected answer for a weekend or holiday.
    """

    day: date
    present: bool
    frame: pd.DataFrame
    exchanges: dict[str, int]
    status_code: int | None = None
    # Session dates actually found inside the archive, from its own <DTYYYYMMDD>
    # column. Normally exactly {day}; see `date_mismatch`.
    dates: frozenset[date] = frozenset()

    @property
    def rows(self) -> int:
        return len(self.frame)

    @property
    def date_mismatch(self) -> str | None:
        """A description of the archive holding a session other than the one asked for.

        Bars are dated from the file's own column rather than from the request, which
        is right -- but the first version then stored them without a word. Asking for
        2026-12-08 and receiving 2026-12-04 wrote bars for the 4th, said nothing, and
        left the 8th missing; a resumable backfill reads what is stored to decide what
        to skip (``ingest.stored_days``), so it would have re-requested that day on
        every single run, for ever.
        """
        if not self.dates or self.dates == {self.day}:
            return None
        listed = ", ".join(d.isoformat() for d in sorted(self.dates))
        return (
            f"The archive served for {self.day:%Y-%m-%d} contains session(s) {listed}. "
            "Bars were dated from the file, so nothing was stored under the wrong day, "
            f"but {self.day:%Y-%m-%d} itself is still missing."
        )


def session_url(day: date, base_url: str = DEFAULT_BASE_URL) -> str:
    return (
        f"{base_url.rstrip('/')}/{day.strftime('%Y%m%d')}"
        f"/CafeF.SolieuGD.{day.strftime('%d%m%Y')}.zip"
    )


def exchange_from_filename(name: str) -> str | None:
    """Pull the exchange out of a CSV name inside the archive.

    This is why ``symbol_meta.exchange`` needs no second data source: CafeF already
    separates HSX, HNX and UPCOM into different files.
    """
    stem = name.rsplit("/", 1)[-1]
    match = _EXCHANGE_RE.match(stem)
    if not match:
        return None
    exchange = match.group("exchange").upper()
    # "SolieuGD" is the outer archive's own name, not an exchange.
    return None if exchange == "SOLIEUGD" else exchange


def make_session(timeout: float = 30.0) -> requests.Session:
    """A requests session primed the way CafeF expects.

    ``timeout`` applies to the warm-up request; pass ``CAFEF_TIMEOUT_SEC`` so the one
    request this module makes outside ``fetch_session`` obeys the same setting as the
    rest.
    """
    session = requests.Session()
    session.headers.update(_HEADERS)
    try:
        session.get(_WARMUP_URL, timeout=timeout)
    except requests.RequestException as exc:  # pragma: no cover - network dependent
        # The warm-up only sets cookies; the archive has been observed to work
        # without it, so a failure here is worth a note and nothing more.
        log.debug("CafeF warm-up request failed, continuing: %s", exc)
    return session


def parse_archive(
    payload: bytes,
    day: date,
    *,
    tz_name: str = HCM,
    market: str = "vn",
    interval: str = "1D",
) -> tuple[pd.DataFrame, dict[str, int]]:
    """Turn one downloaded zip into the canonical frame.

    Returns the frame and a count of rows per exchange. Bars are dated from the
    file's own ``<DTYYYYMMDD>`` column rather than from ``day``, so a mislabelled
    archive cannot quietly shift a session.
    """
    frames: list[pd.DataFrame] = []
    per_exchange: dict[str, int] = {}

    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        for name in archive.namelist():
            if not name.lower().endswith(".csv"):
                continue
            exchange = exchange_from_filename(name)
            with archive.open(name) as handle:
                # utf-8-sig: the files carry a BOM.
                raw = pd.read_csv(handle, encoding="utf-8-sig")
            if raw.empty:
                per_exchange[exchange or "UNKNOWN"] = 0
                continue
            raw = raw.rename(columns={k: v for k, v in _COLUMN_MAP.items() if k in raw.columns})
            missing = [c for c in ("symbol", "datenum", "open", "high", "low", "close", "volume")
                       if c not in raw.columns]
            if missing:
                raise CafefError(
                    f"{name} in the {day:%Y-%m-%d} archive is missing column(s): "
                    f"{', '.join(missing)}. The CafeF format may have changed."
                )
            raw["ts"] = [
                daily_bar_ts(parse_datenum(value), tz_name) for value in raw["datenum"]
            ]
            raw["market"] = market
            raw["interval"] = interval
            raw["exchange"] = exchange
            per_exchange[exchange or "UNKNOWN"] = len(raw)
            frames.append(raw)

    if not frames:
        return empty_frame(), per_exchange

    combined = pd.concat(frames, ignore_index=True)
    exchanges = combined.loc[:, ["symbol", "exchange"]].copy()
    out = finalize(combined)
    # Keep the exchange alongside, for symbol_meta. finalize() drops extra columns,
    # so re-attach it after the symbol has been normalised.
    exchanges["symbol"] = exchanges["symbol"].astype(str).str.strip().str.upper()
    out = out.merge(exchanges.drop_duplicates("symbol"), on="symbol", how="left")
    return out, per_exchange


def fetch_session(
    day: date,
    *,
    session: requests.Session | None = None,
    base_url: str = DEFAULT_BASE_URL,
    timeout: float = 30.0,
    tz_name: str = HCM,
) -> SessionResult:
    """Download and parse one session.

    A 404 yields ``present=False``; any other failure raises, because a 500 or a
    timeout means "we do not know", and treating that as "no trading happened" is
    how a gap becomes permanent.
    """
    http = session or make_session()
    url = session_url(day, base_url)
    try:
        response = http.get(url, timeout=timeout)
    except requests.RequestException as exc:
        raise CafefError(f"Requesting the {day:%Y-%m-%d} session failed: {exc}") from exc

    if response.status_code == 404:
        log.debug("No CafeF archive for %s (404) - treating as a non-trading day.", day)
        return SessionResult(day, False, empty_frame(), {}, response.status_code)

    if response.status_code != 200:
        raise CafefError(
            f"CafeF returned HTTP {response.status_code} for {day:%Y-%m-%d} ({url})."
        )
    if not response.content:
        raise CafefError(f"CafeF returned an empty body for {day:%Y-%m-%d}.")

    try:
        frame, per_exchange = parse_archive(response.content, day, tz_name=tz_name)
    except zipfile.BadZipFile as exc:
        raise CafefError(
            f"The {day:%Y-%m-%d} response was not a zip file "
            f"(content-type {response.headers.get('content-type')!r})."
        ) from exc

    dates = frozenset(ts.date() for ts in frame["ts"]) if not frame.empty else frozenset()
    result = SessionResult(day, True, frame, per_exchange, response.status_code, dates)
    if result.date_mismatch:
        log.warning("%s", result.date_mismatch)
    return result


def check_price_unit(frame: pd.DataFrame, price_unit: str) -> list[str]:
    """Sanity-check that the configured unit matches what arrived.

    A Vietnamese listed share trades between roughly 1,000 and 1,000,000 VND. In
    thousands of dong that is 1 to 1,000. If the configured unit were wrong every
    downstream threshold would be off by 1000x, so this is checked at ingest rather
    than discovered in a position size.

    Returns a list of complaints, empty when the data looks consistent.
    """
    if frame.empty:
        return []
    close = pd.to_numeric(frame["close"], errors="coerce").dropna()
    close = close[close > 0]
    if close.empty:
        return []
    median = float(close.median())
    problems: list[str] = []
    # The bounds are wider than the typical range on purpose: this check exists to
    # catch a 1000x mistake, not to police an unusual penny stock. The message quotes
    # the bound actually applied, so it cannot drift away from the code.
    if price_unit == "KVND":
        if not (0.1 <= median <= 2_000):
            problems.append(
                f"PRICE_UNIT=KVND but the median close is {median:,.2f}; "
                "thousands of dong should land between 0.1 and 2,000."
            )
    elif price_unit == "VND":
        if not (100 <= median <= 2_000_000):
            problems.append(
                f"PRICE_UNIT=VND but the median close is {median:,.2f}; "
                "dong prices should land between 100 and 2,000,000."
            )
    return problems

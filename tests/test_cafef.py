"""Tests for the CafeF reader.

The fixture archive is built in-process from the real format, measured against the
live 2026-12-08 session on 2026-12-09: three CSVs named ``CafeF.<EXCHANGE>.<date>``,
header ``<Ticker>,<DTYYYYMMDD>,<Open>,<High>,<Low>,<Close>,<Volume>``, and prices in
thousands of dong (``AAA,20261208,6.24,6.28,6.14,6.14,396900``).

No test here touches the network. One of them deliberately encodes what the live
service does with a weekend, because that behaviour decides whether a backfill
reports thousands of false failures.
"""

from __future__ import annotations

import io
import zipfile
from datetime import date

import pandas as pd
import pytest
import requests

from ptkt.data.sources import vn_cafef
from ptkt.data.sources._common import parse_datenum, session_days

HSX_CSV = (
    "<Ticker>,<DTYYYYMMDD>,<Open>,<High>,<Low>,<Close>,<Volume>\n"
    "AAA,20261208,6.24,6.28,6.14,6.14,396900\n"
    "AAN,20261208,12.5,12.5,11.9,12.1,151900\n"
)
HNX_CSV = (
    "<Ticker>,<DTYYYYMMDD>,<Open>,<High>,<Low>,<Close>,<Volume>\n"
    "AMV,20261208,1.1,1.1,1,1,223600\n"
)
UPCOM_CSV = (
    "<Ticker>,<DTYYYYMMDD>,<Open>,<High>,<Low>,<Close>,<Volume>\n"
    "AAH,20261208,1.5,1.5,1.4,1.4,129200\n"
)


def build_archive(
    *,
    hsx: str = HSX_CSV,
    hnx: str | None = HNX_CSV,
    upcom: str | None = UPCOM_CSV,
    bom: bool = True,
) -> bytes:
    """Build a zip shaped like the real CafeF archive, BOM included."""
    buffer = io.BytesIO()
    prefix = "﻿" if bom else ""
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("CafeF.HSX.08.12.2026.csv", prefix + hsx)
        if hnx is not None:
            archive.writestr("CafeF.HNX.08.12.2026.csv", prefix + hnx)
        if upcom is not None:
            archive.writestr("CafeF.UPCOM.08.12.2026.csv", prefix + upcom)
    return buffer.getvalue()


def build_archive_for(day: date) -> bytes:
    """The same fixture, dated to `day`, the way the live service answers."""
    stamp = day.strftime("%Y%m%d")
    return build_archive(
        hsx=HSX_CSV.replace("20261208", stamp),
        hnx=HNX_CSV.replace("20261208", stamp),
        upcom=UPCOM_CSV.replace("20261208", stamp),
    )


class FakeResponse:
    def __init__(self, status_code: int, content: bytes = b"", content_type: str = "application/zip"):
        self.status_code = status_code
        self.content = content
        self.headers = {"content-type": content_type}


class FakeSession:
    """Stands in for requests.Session, recording what was asked for."""

    def __init__(self, responses: dict[str, FakeResponse]):
        self.responses = responses
        self.requested: list[str] = []
        self.headers: dict[str, str] = {}

    def get(self, url: str, timeout: float | None = None):  # noqa: ARG002
        self.requested.append(url)
        if url not in self.responses:
            return FakeResponse(404, b'{"error":"not found"}', "application/json")
        return self.responses[url]


# --------------------------------------------------------------------------- #
# URL and filename handling
# --------------------------------------------------------------------------- #

def test_session_url_uses_both_date_formats():
    """The path segment is YYYYMMDD while the filename is DDMMYYYY."""
    url = vn_cafef.session_url(date(2026, 12, 8))
    assert url.endswith("/20261208/CafeF.SolieuGD.08122026.zip")


@pytest.mark.parametrize(
    ("filename", "expected"),
    [
        ("CafeF.HSX.08.12.2026.csv", "HSX"),
        ("CafeF.HNX.08.12.2026.csv", "HNX"),
        ("CafeF.UPCOM.08.12.2026.csv", "UPCOM"),
        ("CafeF.SolieuGD.08122026.zip", None),
        ("something-else.csv", None),
    ],
)
def test_exchange_comes_from_the_filename(filename, expected):
    """symbol_meta.exchange needs no second source; CafeF splits by exchange."""
    assert vn_cafef.exchange_from_filename(filename) == expected


def test_parse_datenum():
    assert parse_datenum(20261208) == date(2026, 12, 8)
    assert parse_datenum("20100104") == date(2010, 1, 4)


# --------------------------------------------------------------------------- #
# Parsing
# --------------------------------------------------------------------------- #

def test_parse_archive_reads_every_exchange():
    frame, per_exchange = vn_cafef.parse_archive(build_archive(), date(2026, 12, 8))
    assert len(frame) == 4
    assert per_exchange == {"HSX": 2, "HNX": 1, "UPCOM": 1}
    assert set(frame["symbol"]) == {"AAA", "AAN", "AMV", "AAH"}
    assert dict(zip(frame["symbol"], frame["exchange"], strict=True))["AMV"] == "HNX"


def test_daily_bar_is_stamped_at_local_midnight():
    """The bar for 2026-12-08 must be 00:00+07:00, not 00:00 UTC.

    The earlier reader built it with utc=True while the column was documented as
    +07:00, which moved every bar into the previous day.
    """
    frame, _ = vn_cafef.parse_archive(build_archive(), date(2026, 12, 8))
    ts = frame["ts"].iloc[0]
    assert ts.tzinfo is not None, "a naive daily bar makes the session boundary ambiguous"
    assert ts.utcoffset().total_seconds() == 7 * 3600
    assert (ts.year, ts.month, ts.day) == (2026, 12, 8)
    assert (ts.hour, ts.minute) == (0, 0)


def test_prices_are_kept_in_the_sources_own_unit():
    """AAA at 6.14 stays 6.14, and 6.14 means 6,140 VND.

    Storing the source's own number keeps the database comparable with what CafeF
    published; the KVND -> VND factor is applied where a value is used.
    """
    frame, _ = vn_cafef.parse_archive(build_archive(), date(2026, 12, 8))
    aaa = frame[frame["symbol"] == "AAA"].iloc[0]
    assert float(aaa["close"]) == pytest.approx(6.14)
    assert float(aaa["volume"]) == pytest.approx(396900)


def test_bar_date_comes_from_the_file_not_the_request():
    """A bar is dated by the file's own column, never by the URL that fetched it.

    ❗This test's docstring used to claim it proved "a mislabelled archive must not
    silently shift a session". It proves no such thing: it shows the bars land on the
    4th when the 8th was requested, which is correct, but on its own that happens
    *silently*. Saying so is a separate property, checked by the two tests below.
    """
    other_day = HSX_CSV.replace("20261208", "20261204")
    frame, _ = vn_cafef.parse_archive(
        build_archive(hsx=other_day, hnx=None, upcom=None), date(2026, 12, 8)
    )
    assert {ts.day for ts in frame["ts"]} == {4}


def test_a_wrong_session_is_named_in_the_result():
    """The day asked for is still missing, and something has to say so.

    `ingest.stored_days` decides what a resumed backfill may skip by reading what is
    stored. If the archive for the 8th actually held the 4th and nobody mentioned it,
    every subsequent run would re-request the 8th and get the same answer, for ever.
    """
    other_day = HSX_CSV.replace("20261208", "20261204")
    url = vn_cafef.session_url(date(2026, 12, 8))
    session = FakeSession(
        {url: FakeResponse(200, build_archive(hsx=other_day, hnx=None, upcom=None))}
    )
    result = vn_cafef.fetch_session(date(2026, 12, 8), session=session)
    assert result.dates == {date(2026, 12, 4)}
    assert result.date_mismatch is not None
    assert "2026-12-04" in result.date_mismatch
    assert "2026-12-08" in result.date_mismatch


def test_a_matching_archive_reports_no_mismatch():
    """Guards the test above from passing vacuously."""
    url = vn_cafef.session_url(date(2026, 12, 8))
    session = FakeSession({url: FakeResponse(200, build_archive())})
    result = vn_cafef.fetch_session(date(2026, 12, 8), session=session)
    assert result.dates == {date(2026, 12, 8)}
    assert result.date_mismatch is None


def test_a_changed_format_raises_instead_of_returning_fewer_columns():
    """If CafeF renames a column, fail loudly rather than drop the data."""
    broken = "<Ticker>,<DTYYYYMMDD>,<Open>,<High>,<Low>,<Close>\nAAA,20261208,6.2,6.3,6.1,6.14\n"
    with pytest.raises(vn_cafef.CafefError, match="volume"):
        vn_cafef.parse_archive(build_archive(hsx=broken, hnx=None, upcom=None), date(2026, 12, 8))


# --------------------------------------------------------------------------- #
# Fetching: a missing session is not a failure
# --------------------------------------------------------------------------- #

def test_404_means_no_session_rather_than_an_error():
    """Measured 2026-12-09: 2026-12-05 was a Saturday and returned 404.

    A backfill crosses ~780 weekends. Treating a 404 as a failure would report
    thousands of false errors and trip the consecutive-failure guard immediately.
    """
    day = date(2026, 12, 5)
    session = FakeSession({})  # anything not listed answers 404
    result = vn_cafef.fetch_session(day, session=session)
    assert result.present is False
    assert result.rows == 0
    assert result.status_code == 404


def test_a_server_error_does_raise():
    """A 500 means "unknown", and must not be recorded as "no trading"."""
    day = date(2026, 12, 8)
    url = vn_cafef.session_url(day)
    session = FakeSession({url: FakeResponse(500)})
    with pytest.raises(vn_cafef.CafefError, match="HTTP 500"):
        vn_cafef.fetch_session(day, session=session)


def test_a_non_zip_body_raises_with_the_content_type():
    day = date(2026, 12, 8)
    url = vn_cafef.session_url(day)
    session = FakeSession({url: FakeResponse(200, b"<html>maintenance</html>", "text/html")})
    with pytest.raises(vn_cafef.CafefError, match="text/html"):
        vn_cafef.fetch_session(day, session=session)


def test_a_network_error_raises_cafef_error():
    class Exploding:
        headers: dict[str, str] = {}

        def get(self, url, timeout=None):  # noqa: ARG002
            raise requests.ConnectionError("no route to host")

    with pytest.raises(vn_cafef.CafefError, match="no route to host"):
        vn_cafef.fetch_session(date(2026, 12, 8), session=Exploding())


def test_fetch_session_parses_a_good_archive():
    day = date(2026, 12, 8)
    url = vn_cafef.session_url(day)
    session = FakeSession({url: FakeResponse(200, build_archive())})
    result = vn_cafef.fetch_session(day, session=session)
    assert result.present is True
    assert result.rows == 4
    assert result.exchanges["HSX"] == 2


# --------------------------------------------------------------------------- #
# The price-unit check
# --------------------------------------------------------------------------- #

def test_price_unit_check_passes_for_thousands_of_dong():
    frame, _ = vn_cafef.parse_archive(build_archive(), date(2026, 12, 8))
    assert vn_cafef.check_price_unit(frame, "KVND") == []


def test_price_unit_check_catches_a_thousandfold_mistake():
    """Declaring VND while the source sends thousands is a 1000x error.

    Every liquidity and price gate would be wrong, and so would every position size,
    so this is caught at ingest rather than discovered in a recommendation.
    """
    frame, _ = vn_cafef.parse_archive(build_archive(), date(2026, 12, 8))
    problems = vn_cafef.check_price_unit(frame, "VND")
    assert len(problems) == 1
    assert "PRICE_UNIT=VND" in problems[0]


def test_price_unit_check_is_silent_on_an_empty_frame():
    assert vn_cafef.check_price_unit(pd.DataFrame(columns=["close"]), "KVND") == []


def test_the_price_unit_message_quotes_the_bound_it_applied():
    """A message that disagrees with the code teaches the reader the wrong threshold.

    The KVND branch accepts 0.1 to 2,000 but used to say "roughly between 1 and
    1,000"; the VND branch accepted 100 to 2,000,000 and said "1,000 and 1,000,000".
    """
    frame = pd.DataFrame({"close": [0.01, 0.01, 0.01]})
    problem = vn_cafef.check_price_unit(frame, "KVND")[0]
    assert "0.1" in problem and "2,000" in problem

    frame = pd.DataFrame({"close": [1.0, 1.0, 1.0]})
    problem = vn_cafef.check_price_unit(frame, "VND")[0]
    assert "100" in problem and "2,000,000" in problem


# --------------------------------------------------------------------------- #
# Day enumeration
# --------------------------------------------------------------------------- #

def test_session_days_skips_weekends():
    # 2026-12-04 is a Friday, 2026-12-07 the following Monday.
    days = session_days(date(2026, 12, 4), date(2026, 12, 8))
    assert days == [date(2026, 12, 4), date(2026, 12, 7), date(2026, 12, 8)]


def test_session_days_is_empty_when_the_range_is_inverted():
    assert session_days(date(2026, 12, 8), date(2026, 12, 4)) == []


# --------------------------------------------------------------------------- #
# How far back the archive reaches
# --------------------------------------------------------------------------- #

def test_earliest_session_records_the_measured_boundary():
    """CafeF serves about five years, not the fifteen the course backtest used.

    Measured 2026-12-09 by bisection: 2022-01-13 returns 1,108 rows while
    2022-01-12 and every older date sampled returns 404. This constant is the only
    place that fact lives in code, so a later session cannot quietly plan a
    2010-2024 backfill that would be 3,100 requests of guaranteed 404.
    """
    assert vn_cafef.EARLIEST_SESSION == date(2022, 1, 13)


def test_the_measured_window_is_long_enough_for_the_kt07_gate():
    """Five years clears the 250-bar minimum comfortably; it is the backtest that suffers."""
    sessions = len(session_days(vn_cafef.EARLIEST_SESSION, date(2026, 12, 9)))
    assert sessions > 1_200


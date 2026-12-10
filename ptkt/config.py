"""Configuration loaded from the environment.

Two rules this module exists to enforce, both from AGENTS.md section 5:

1. Machine-dependent settings and every secret live in ``.env``, never in code.
2. A required setting has **no invented default**. When one is missing the program
   stops and points at ``.env.example``; it never substitutes a plausible number.
   Getting this wrong in a position-sizing system means silently trading a made-up
   account size, so the failure is deliberately loud.

Optional settings do carry defaults, and each default is sourced in a comment back
to the course material it comes from.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from dotenv import load_dotenv

ENV_EXAMPLE = ".env.example"

# Price units a data source may report.
#
# ❗Nothing is converted at ingest. A price is stored in the unit its source reported
# and `PRICE_UNIT` records which that is; the multiplier below is applied at the point
# of use, through `VnSourceConfig.price_to_vnd`. The reasoning is in
# `ptkt/data/db.py:20-24`: converting on the way in would make every stored row depend
# on a config value that can later change, and a mis-set value would rescale the whole
# history by 1000 without a trace.
#
# This comment used to claim the opposite -- "the ingest layer normalises everything to
# VND before anything is stored" -- and so did `.env.example`. Both were wrong, and
# wrong in the expensive direction: code written against them would compare a CafeF
# close of 7.20 with MIN_PRICE_VND=10000 and reject the entire market.
_PRICE_UNIT_TO_VND: dict[str, Decimal] = {
    "VND": Decimal(1),
    "KVND": Decimal(1000),
}

# Accepted spellings for a boolean setting. A value outside this set is an error, not
# a quiet False: `QMV_ENABLED=ture` should say so rather than disable the source.
_TRUE_WORDS = frozenset({"1", "true", "yes", "on", "y", "t"})
_FALSE_WORDS = frozenset({"0", "false", "no", "off", "n", "f"})

_SIZING_MODES = ("min", "kt06", "kt07")
_LLM_EFFORTS = ("low", "medium", "high", "xhigh", "max")
# Sources with a working adapter. vnstock is absent on purpose; see VnSourceConfig.
_VN_SOURCES = ("cafef", "fireant")


class ConfigError(Exception):
    """Base class for configuration problems."""


class MissingConfigError(ConfigError):
    """One or more required settings are absent or empty.

    Reports every missing key at once: fixing a .env one error message at a time
    is a bad experience, and the first run of a fresh clone usually misses several.
    """

    def __init__(self, keys: list[str], purpose: str) -> None:
        self.keys = keys
        self.purpose = purpose
        listed = ", ".join(keys)
        super().__init__(
            f"Missing required setting(s) for {purpose}: {listed}. "
            f"Add them to .env — every key is described in {ENV_EXAMPLE}. "
            f"No default is assumed for these."
        )


class InvalidConfigError(ConfigError):
    """A setting is present but cannot be used as given."""

    def __init__(self, key: str, value: str, reason: str) -> None:
        self.key = key
        super().__init__(f"Setting {key}={value!r} is invalid: {reason}. See {ENV_EXAMPLE}.")


# --------------------------------------------------------------------------- #
# Primitive readers
# --------------------------------------------------------------------------- #

def _raw(key: str) -> str | None:
    """Read a variable, treating whitespace-only as absent.

    A key left as ``NAV_VND=`` in .env is absent, not an empty account.
    """
    value = os.environ.get(key)
    if value is None:
        return None
    value = value.strip()
    return value or None


def _str(key: str, default: str) -> str:
    return _raw(key) or default


def _int(key: str, default: int) -> int:
    raw = _raw(key)
    if raw is None:
        return default
    try:
        return int(raw.replace("_", "").replace(",", ""))
    except ValueError as exc:
        raise InvalidConfigError(key, raw, "expected an integer") from exc


def _decimal(key: str, default: str) -> Decimal:
    """Read a money or ratio value as Decimal.

    Decimal rather than float: these values multiply account size, and binary
    floating point turns 0.003 into 0.0029999999999999996, which then shows up in
    a user-facing risk figure.
    """
    raw = _raw(key)
    source = raw if raw is not None else default
    try:
        value = Decimal(source)
    except InvalidOperation as exc:
        raise InvalidConfigError(key, source, "expected a decimal number") from exc
    # `Decimal` accepts "NaN" and "Infinity", and neither survives contact with a risk
    # calculation. Measured 2026-12-10: `Decimal("Infinity") <= 0` is False, so
    # `NAV_VND=Infinity` passed the positive-amount check and became an unbounded
    # account size, while `Decimal("NaN") <= 0` raises `InvalidOperation` and produced
    # a traceback instead of this module's own error.
    if not value.is_finite():
        raise InvalidConfigError(key, source, "expected a finite number")
    return value


def _bool(key: str, default: bool) -> bool:
    """Read a flag, refusing anything that is neither true nor false.

    An earlier version treated every unrecognised value as False. That made a typo in
    a switch silent -- `QMV_ENABLED=ture` simply turned the source off -- which is the
    opposite of what the rest of this module does: `_int`, `_decimal` and `_choice` all
    raise.
    """
    raw = _raw(key)
    if raw is None:
        return default
    lowered = raw.lower()
    if lowered in _TRUE_WORDS:
        return True
    if lowered in _FALSE_WORDS:
        return False
    raise InvalidConfigError(
        key,
        raw,
        f"expected true ({', '.join(sorted(_TRUE_WORDS))}) "
        f"or false ({', '.join(sorted(_FALSE_WORDS))})",
    )


def _csv(key: str) -> list[str]:
    raw = _raw(key)
    if raw is None:
        return []
    return [part.strip() for part in raw.split(",") if part.strip()]


def _choice(key: str, default: str, allowed: tuple[str, ...]) -> str:
    value = _str(key, default)
    if value not in allowed:
        raise InvalidConfigError(key, value, f"expected one of {', '.join(allowed)}")
    return value


def _ratio(key: str, default: str) -> Decimal:
    """A fraction that must land in (0, 1]."""
    value = _decimal(key, default)
    if not (Decimal(0) < value <= Decimal(1)):
        raise InvalidConfigError(key, str(value), "expected a fraction greater than 0 and at most 1")
    return value


def _positive_int(key: str, default: int) -> int:
    value = _int(key, default)
    if value <= 0:
        raise InvalidConfigError(key, str(value), "expected a positive integer")
    return value


# --------------------------------------------------------------------------- #
# Sections
# --------------------------------------------------------------------------- #

@dataclass(frozen=True)
class DbConfig:
    url: str | None
    local_tz_name: str

    @property
    def tz(self) -> ZoneInfo:
        try:
            return ZoneInfo(self.local_tz_name)
        except ZoneInfoNotFoundError as exc:
            raise InvalidConfigError("LOCAL_TZ", self.local_tz_name, "unknown time zone") from exc

    def require(self) -> str:
        if not self.url:
            raise MissingConfigError(["DATABASE_URL"], "database access")
        return self.url

    @classmethod
    def load(cls) -> DbConfig:
        return cls(
            url=_raw("DATABASE_URL"),
            local_tz_name=_str("LOCAL_TZ", "Asia/Ho_Chi_Minh"),
        )


@dataclass(frozen=True)
class RiskConfig:
    """Position sizing and portfolio limits.

    Two frameworks are kept side by side on purpose. KT06 (materials/kt06/bai8.md
    section 2) sizes from ATR: risk 0.3% of capital per unit, stop at 2*ATR, at most
    3 units per symbol. KT07 (KT07-Phuong-phap-tong-hop.md section 9.4) sizes from a
    structural stop: risk 1-2% per trade, and never more than 10% of NAV in one
    symbol. They disagree, and the user chose on 2026-12-07 to take the smaller of
    the two — ``sizing_mode="min"`` — so a position satisfies both methods.
    """

    nav_vnd: Decimal | None
    risk_pct_per_trade: Decimal
    risk_pct_per_unit: Decimal
    max_weight_per_symbol: Decimal
    max_units_per_symbol: int
    max_symbols: int
    max_units_total: int
    sizing_mode: str
    min_stop_atr_mult: Decimal

    def require_nav(self) -> Decimal:
        if self.nav_vnd is None:
            raise MissingConfigError(["NAV_VND"], "position sizing")
        return self.nav_vnd

    @classmethod
    def load(cls) -> RiskConfig:
        nav_raw = _raw("NAV_VND")
        nav: Decimal | None = None
        if nav_raw is not None:
            nav = _decimal("NAV_VND", "0")
            if nav <= 0:
                raise InvalidConfigError("NAV_VND", nav_raw, "expected a positive amount in VND")
        return cls(
            nav_vnd=nav,
            # KT07 section 9.4: 1-2% per trade; the course uses 2% in its worked example.
            risk_pct_per_trade=_ratio("RISK_PCT_PER_TRADE", "0.02"),
            # KT06 bai8.md section 2: 0.3% of capital per unit.
            risk_pct_per_unit=_ratio("RISK_PCT_PER_UNIT", "0.003"),
            # KT07 section 9.4, second firewall.
            max_weight_per_symbol=_ratio("MAX_WEIGHT_PER_SYMBOL", "0.10"),
            max_units_per_symbol=_positive_int("MAX_UNITS_PER_SYMBOL", 3),
            max_symbols=_positive_int("MAX_SYMBOLS", 10),
            max_units_total=_positive_int("MAX_UNITS_TOTAL", 30),
            sizing_mode=_choice("SIZING_MODE", "min", _SIZING_MODES),
            # KT07 section 7.5: a structural stop must not sit so close that ordinary
            # noise takes it out.
            min_stop_atr_mult=_decimal("MIN_STOP_ATR_MULT", "1.0"),
        )


@dataclass(frozen=True)
class IndicatorConfig:
    """Indicator periods.

    ``atr_period`` is configurable because the course contradicts itself: bai8.md
    section 2 says ATR(14) while bai6.md's formula sheet and the original prototype
    use ATR(20). Default follows bai6.md and the prototype.
    """

    atr_period: int
    tenkan: int
    kijun: int
    senkou_b: int
    value_area_pct: Decimal
    value_area_rows: int
    volume_high_mult: Decimal

    @classmethod
    def load(cls) -> IndicatorConfig:
        return cls(
            atr_period=_positive_int("ATR_PERIOD", 20),
            tenkan=_positive_int("ICHIMOKU_TENKAN", 9),
            kijun=_positive_int("ICHIMOKU_KIJUN", 26),
            senkou_b=_positive_int("ICHIMOKU_SENKOU_B", 52),
            # KT07 appendix E item 1: 70% is the default, 80% keeps only the core.
            value_area_pct=_ratio("VALUE_AREA_PCT", "0.70"),
            value_area_rows=_positive_int("VALUE_AREA_ROWS", 100),
            # KT07 section 5.3: roughly 2x the 20-period volume average counts as high.
            volume_high_mult=_decimal("VOLUME_HIGH_MULT", "2.0"),
        )


@dataclass(frozen=True)
class GateConfig:
    """Hard filters applied before anything is scored.

    These three thresholds come from materials/kt06/bai7.md: applying them cut the
    backtest universe from 1,600+ symbols to 175 and dropped per-trade drawdown
    from 60-100% to 15-26%. They are the highest-leverage part of the system.
    """

    min_trading_value_ma20_vnd: Decimal
    min_price_vnd: Decimal
    min_market_cap_vnd: Decimal
    min_bars_daily: int
    crypto_min_quote_volume_usd: Decimal

    @classmethod
    def load(cls) -> GateConfig:
        return cls(
            min_trading_value_ma20_vnd=_decimal("MIN_TRADING_VALUE_MA20_VND", "10000000000"),
            min_price_vnd=_decimal("MIN_PRICE_VND", "10000"),
            min_market_cap_vnd=_decimal("MIN_MARKET_CAP_VND", "1000000000000"),
            # KT07 needs a long context window to judge a phase; the prototype's
            # 60-bar minimum is far too short for that.
            min_bars_daily=_positive_int("MIN_BARS_DAILY", 250),
            crypto_min_quote_volume_usd=_decimal("CRYPTO_MIN_QUOTE_VOLUME_USD", "10000000"),
        )


@dataclass(frozen=True)
class VnSourceConfig:
    """Where Vietnamese stock OHLCV comes from.

    ``cafef`` is the default and the only source that runs unattended. It publishes
    one zip per trading session containing the whole market, with no login and no API
    key, so a single HTTP request covers every symbol. Measured on 2026-12-09: the
    2026-12-08 archive held 1,269 rows across HSX, HNX and UPCOM.

    ``fireant`` reads the FireAnt desktop app's ``.DAT`` files and therefore only
    works on a Windows machine that has that app installed. It is a fallback for
    sessions CafeF is missing, never part of the scheduler.

    ``vnstock`` is deliberately absent. PyPI removed the project outright (measured
    2026-12-07) and CafeF covers the same ground, so nothing in this system depends
    on it.
    """

    default_source: str
    fireant_db_path: Path | None
    fireant_insert_all: bool
    price_unit: str

    @property
    def price_to_vnd(self) -> Decimal:
        """Multiplier that converts a source price into VND."""
        return _PRICE_UNIT_TO_VND[self.price_unit]

    def require_fireant_path(self) -> Path:
        if self.fireant_db_path is None:
            raise MissingConfigError(["FIREANT_DB_PATH"], "the FireAnt data source")
        return self.fireant_db_path

    @classmethod
    def load(cls) -> VnSourceConfig:
        raw_path = _raw("FIREANT_DB_PATH")
        # .env.example ships a bracketed placeholder; treat it as unset rather than
        # letting a literal "[FireAnt_database_path]" reach the filesystem layer.
        if raw_path and raw_path.startswith("[") and raw_path.endswith("]"):
            raw_path = None
        return cls(
            default_source=_choice("VN_DEFAULT_SOURCE", "cafef", _VN_SOURCES),
            fireant_db_path=Path(raw_path) if raw_path else None,
            fireant_insert_all=_bool("FIREANT_INSERT_ALL", False),
            # KVND, not VND: measured 2026-12-09, CafeF quotes in thousands of dong
            # (AAA closing at 6.14 means 6,140 VND). This is also why the prototype's
            # 10_000_000 liquidity threshold equals the course's 10 billion VND.
            price_unit=_choice("PRICE_UNIT", "KVND", tuple(_PRICE_UNIT_TO_VND)),
        )


@dataclass(frozen=True)
class CafefConfig:
    """The CafeF end-of-day archive.

    URL shape, confirmed by request on 2026-12-09:

        <base_url>/<YYYYMMDD>/CafeF.SolieuGD.<DDMMYYYY>.zip

    A session with no trading returns 404 with a JSON body. That is the normal
    answer for a weekend or a holiday, not a failure, so the ingest layer treats a
    404 as "no session" and only escalates when a session that should exist is
    missing.
    """

    base_url: str
    request_delay_sec: Decimal
    backfill_start: str
    timeout_sec: Decimal

    @classmethod
    def load(cls) -> CafefConfig:
        return cls(
            base_url=_str("CAFEF_BASE_URL", "https://cafef1.mediacdn.vn/data/ami_data"),
            # A full backfill is roughly 1,270 requests against someone else's free
            # service. One second between them keeps that civil.
            request_delay_sec=_decimal("CAFEF_REQUEST_DELAY_SEC", "1.0"),
            # 2022-01-13, not 2010: measured 2026-12-09, that is the oldest session
            # the archive still serves. See vn_cafef.EARLIEST_SESSION.
            backfill_start=_str("CAFEF_BACKFILL_START", "2022-01-13"),
            timeout_sec=_decimal("CAFEF_TIMEOUT_SEC", "30"),
        )


@dataclass(frozen=True)
class QmvConfig:
    """QMV money-flow reference data, behind a student login.

    Endpoints, from the user's earlier project (``materials/stock-screener``):

        POST <base_url>/login                            form: UserName, Password, btnLogin
        GET  <base_url>/bbsym/GetChiSoTienVaoCoPhieu      query: id=<SYMBOL>&nDay=<n>

    Off by default. The credentials are the user's own account, so nothing contacts
    QMV until ``QMV_ENABLED`` is set deliberately.

    The response carries ``TargetPrice1``, ``TargetPrice2`` and ``StopLoss``. Those
    are QMV's own numbers and this system does not emit price targets, so they are
    stored in the raw payload for traceability and never rendered into a message.
    """

    enabled: bool
    username: str | None
    password: str | None
    base_url: str
    nday: int
    timeout_sec: Decimal

    def require_credentials(self) -> tuple[str, str]:
        missing = [
            key
            for key, value in (
                ("QMV_USERNAME", self.username),
                ("QMV_PASSWORD", self.password),
            )
            if not value
        ]
        if missing:
            raise MissingConfigError(missing, "the QMV reference data source")
        assert self.username is not None and self.password is not None
        return self.username, self.password

    @classmethod
    def load(cls) -> QmvConfig:
        return cls(
            enabled=_bool("QMV_ENABLED", False),
            username=_raw("QMV_USERNAME"),
            password=_raw("QMV_PASSWORD"),
            base_url=_str("QMV_BASE_URL", "https://fintech.qmvgroup.com"),
            nday=_positive_int("QMV_NDAY", 50),
            timeout_sec=_decimal("QMV_TIMEOUT_SEC", "30"),
        )


@dataclass(frozen=True)
class CryptoConfig:
    exchange: str
    symbols: list[str] = field(default_factory=list)
    api_key: str | None = None
    api_secret: str | None = None

    @classmethod
    def load(cls) -> CryptoConfig:
        return cls(
            exchange=_str("CRYPTO_EXCHANGE", "binance"),
            symbols=_csv("CRYPTO_SYMBOLS"),
            api_key=_raw("BINANCE_API_KEY"),
            api_secret=_raw("BINANCE_API_SECRET"),
        )


@dataclass(frozen=True)
class TelegramConfig:
    """Telegram front end.

    ``allowed_user_ids`` is a privacy boundary, not a convenience. The push channel
    may be read by other people, so absolute share counts and NAV-derived figures go
    only to these user ids in direct messages.
    """

    bot_token: str | None
    channel_id: str | None
    allowed_user_ids: frozenset[int]
    push_min_score: Decimal | None
    push_max_messages: int

    def require_chat(self) -> tuple[str, frozenset[int]]:
        missing = [
            key
            for key, value in (
                ("TELEGRAM_BOT_TOKEN", self.bot_token),
                ("TELEGRAM_ALLOWED_USER_IDS", self.allowed_user_ids or None),
            )
            if not value
        ]
        if missing:
            raise MissingConfigError(missing, "the Telegram bot")
        assert self.bot_token is not None  # narrowed by the check above
        return self.bot_token, self.allowed_user_ids

    def require_push(self) -> tuple[str, str]:
        missing = [
            key
            for key, value in (
                ("TELEGRAM_BOT_TOKEN", self.bot_token),
                ("TELEGRAM_CHANNEL_ID", self.channel_id),
            )
            if not value
        ]
        if missing:
            raise MissingConfigError(missing, "pushing to the Telegram channel")
        assert self.bot_token is not None and self.channel_id is not None
        return self.bot_token, self.channel_id

    def is_allowed(self, user_id: int) -> bool:
        return user_id in self.allowed_user_ids

    @classmethod
    def load(cls) -> TelegramConfig:
        ids: set[int] = set()
        for part in _csv("TELEGRAM_ALLOWED_USER_IDS"):
            try:
                ids.add(int(part))
            except ValueError as exc:
                raise InvalidConfigError(
                    "TELEGRAM_ALLOWED_USER_IDS", part, "expected comma-separated integers"
                ) from exc
        score_raw = _raw("PUSH_MIN_SCORE")
        return cls(
            bot_token=_raw("TELEGRAM_BOT_TOKEN"),
            channel_id=_raw("TELEGRAM_CHANNEL_ID"),
            allowed_user_ids=frozenset(ids),
            push_min_score=_decimal("PUSH_MIN_SCORE", "0") if score_raw else None,
            push_max_messages=_positive_int("PUSH_MAX_MESSAGES", 10),
        )


@dataclass(frozen=True)
class LlmConfig:
    """Claude API settings for the narration layer.

    The engine is the only source of numbers; the model only writes prose over a
    JSON card, and narrate.guard checks that every number it wrote came from that
    card. Model facts (ids, prices, which parameters this model rejects) were looked
    up on 2026-12-07 — do not edit them from memory.
    """

    enabled: bool
    api_key: str | None
    model: str
    effort: str
    daily_budget_usd: Decimal | None

    def require_key(self) -> str:
        """Return the API key, or explain the two ways to supply credentials.

        The Anthropic SDK also picks up a profile written by ``ant auth login``, so an
        unset ANTHROPIC_API_KEY does not by itself mean there are no credentials. The
        caller decides whether to demand the key or let the SDK resolve it.
        """
        if not self.api_key:
            raise MissingConfigError(["ANTHROPIC_API_KEY"], "the Claude API narration layer")
        return self.api_key

    @classmethod
    def load(cls) -> LlmConfig:
        budget_raw = _raw("LLM_DAILY_BUDGET_USD")
        return cls(
            enabled=_bool("LLM_ENABLED", True),
            api_key=_raw("ANTHROPIC_API_KEY"),
            model=_str("LLM_MODEL", "claude-opus-5-5"),
            effort=_choice("LLM_EFFORT", "medium", _LLM_EFFORTS),
            daily_budget_usd=_decimal("LLM_DAILY_BUDGET_USD", "0") if budget_raw else None,
        )


@dataclass(frozen=True)
class ImportConfig:
    """Directory holding hand-exported reference data.

    VNOrderFlow is behind a student login and its API is not known, so it is read
    from files the user exports by hand. When a field is absent the report says
    "chưa có dữ liệu" rather than guessing.

    QMV used to be read this way too. It has a usable HTTP API, so it moved to
    :class:`QmvConfig`; there is no ``QMV_IMPORT_DIR`` any more.
    """

    vnorderflow_dir: Path | None

    @classmethod
    def load(cls) -> ImportConfig:
        def _dir(key: str) -> Path | None:
            raw = _raw(key)
            return Path(raw) if raw else None

        return cls(
            vnorderflow_dir=_dir("VNORDERFLOW_IMPORT_DIR"),
        )


# --------------------------------------------------------------------------- #
# Top level
# --------------------------------------------------------------------------- #

@dataclass(frozen=True)
class Config:
    db: DbConfig
    risk: RiskConfig
    indicators: IndicatorConfig
    gates: GateConfig
    vn: VnSourceConfig
    cafef: CafefConfig
    qmv: QmvConfig
    crypto: CryptoConfig
    telegram: TelegramConfig
    llm: LlmConfig
    imports: ImportConfig

    @classmethod
    def load(cls, env_file: str | Path | None = None, *, override: bool = False) -> Config:
        """Build the configuration from ``.env`` plus the process environment.

        AGENTS.md section 5 permits reading ``.env`` without asking, and prefers it
        over prompting the user or hardcoding a value.
        """
        load_dotenv(dotenv_path=env_file, override=override)
        return cls(
            db=DbConfig.load(),
            risk=RiskConfig.load(),
            indicators=IndicatorConfig.load(),
            gates=GateConfig.load(),
            vn=VnSourceConfig.load(),
            cafef=CafefConfig.load(),
            qmv=QmvConfig.load(),
            crypto=CryptoConfig.load(),
            telegram=TelegramConfig.load(),
            llm=LlmConfig.load(),
            imports=ImportConfig.load(),
        )

    def env_keys_used(self) -> list[str]:
        """Names — never values — of the variables that are actually set.

        AGENTS.md section 5 forbids printing secrets, and section 3.3 asks every run
        to record which inputs it depended on. Recording names satisfies both: a run
        that produced a wrong number can be traced to the inputs it read.
        """
        known = (
            "DATABASE_URL", "LOCAL_TZ",
            "NAV_VND", "RISK_PCT_PER_TRADE", "RISK_PCT_PER_UNIT", "MAX_WEIGHT_PER_SYMBOL",
            "MAX_UNITS_PER_SYMBOL", "MAX_SYMBOLS", "MAX_UNITS_TOTAL", "SIZING_MODE",
            "MIN_STOP_ATR_MULT",
            "ATR_PERIOD", "ICHIMOKU_TENKAN", "ICHIMOKU_KIJUN", "ICHIMOKU_SENKOU_B",
            "VALUE_AREA_PCT", "VALUE_AREA_ROWS", "VOLUME_HIGH_MULT",
            "MIN_TRADING_VALUE_MA20_VND", "MIN_PRICE_VND", "MIN_MARKET_CAP_VND",
            "MIN_BARS_DAILY",
            "VN_DEFAULT_SOURCE", "FIREANT_DB_PATH", "FIREANT_INSERT_ALL",
            "PRICE_UNIT",
            "CAFEF_BASE_URL", "CAFEF_REQUEST_DELAY_SEC", "CAFEF_BACKFILL_START",
            "CAFEF_TIMEOUT_SEC",
            "QMV_ENABLED", "QMV_USERNAME", "QMV_PASSWORD", "QMV_BASE_URL", "QMV_NDAY",
            "QMV_TIMEOUT_SEC",
            "CRYPTO_EXCHANGE", "CRYPTO_SYMBOLS", "CRYPTO_MIN_QUOTE_VOLUME_USD",
            "BINANCE_API_KEY", "BINANCE_API_SECRET",
            "TELEGRAM_BOT_TOKEN", "TELEGRAM_CHANNEL_ID", "TELEGRAM_ALLOWED_USER_IDS",
            "PUSH_MIN_SCORE", "PUSH_MAX_MESSAGES",
            "ANTHROPIC_API_KEY", "LLM_MODEL", "LLM_EFFORT", "LLM_DAILY_BUDGET_USD",
            "LLM_ENABLED",
            "VNORDERFLOW_IMPORT_DIR",
        )
        return [key for key in known if _raw(key) is not None]

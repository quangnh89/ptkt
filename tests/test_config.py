"""Tests for ptkt.config.

The point of these tests is not coverage of a settings loader. It is to pin down one
behaviour that matters more than the rest: a missing required setting must stop the
program, never be replaced by a plausible number. A position-sizing system that
quietly assumes an account size is worse than one that refuses to run.

The other group of tests pins the defaults to the course material, so that editing a
number in config.py without editing the material it cites fails here.
"""

from __future__ import annotations

from decimal import Decimal
from pathlib import Path

import pytest

from ptkt.config import (
    Config,
    InvalidConfigError,
    MissingConfigError,
)

# Every variable the loader reads. Cleared before each test so a developer's own
# .env or shell cannot change a result.
ALL_KEYS = (
    "DATABASE_URL", "LOCAL_TZ",
    "NAV_VND", "RISK_PCT_PER_TRADE", "RISK_PCT_PER_UNIT", "MAX_WEIGHT_PER_SYMBOL",
    "MAX_UNITS_PER_SYMBOL", "MAX_SYMBOLS", "MAX_UNITS_TOTAL", "SIZING_MODE",
    "MIN_STOP_ATR_MULT",
    "ATR_PERIOD", "ICHIMOKU_TENKAN", "ICHIMOKU_KIJUN", "ICHIMOKU_SENKOU_B",
    "VALUE_AREA_PCT", "VALUE_AREA_ROWS", "VOLUME_HIGH_MULT",
    "MIN_TRADING_VALUE_MA20_VND", "MIN_PRICE_VND", "MIN_MARKET_CAP_VND", "MIN_BARS_DAILY",
    "VN_DEFAULT_SOURCE", "FIREANT_DB_PATH", "FIREANT_INSERT_ALL",
    "PRICE_UNIT",
    "CAFEF_BASE_URL", "CAFEF_REQUEST_DELAY_SEC", "CAFEF_BACKFILL_START", "CAFEF_TIMEOUT_SEC",
    "QMV_ENABLED", "QMV_USERNAME", "QMV_PASSWORD", "QMV_BASE_URL", "QMV_NDAY",
    "QMV_TIMEOUT_SEC",
    "CRYPTO_EXCHANGE", "CRYPTO_SYMBOLS", "CRYPTO_MIN_QUOTE_VOLUME_USD",
    "BINANCE_API_KEY", "BINANCE_API_SECRET",
    "TELEGRAM_BOT_TOKEN", "TELEGRAM_CHANNEL_ID", "TELEGRAM_ALLOWED_USER_IDS",
    "PUSH_MIN_SCORE", "PUSH_MAX_MESSAGES",
    "ANTHROPIC_API_KEY", "LLM_MODEL", "LLM_EFFORT", "LLM_DAILY_BUDGET_USD", "LLM_ENABLED",
    "VNORDERFLOW_IMPORT_DIR",
)


@pytest.fixture
def clean_env(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    """Remove every known variable and point the loader at a file that does not exist.

    ``load_dotenv`` walks up the tree looking for a .env when given no path, which in
    a developer checkout would silently feed the real configuration into these tests.
    """
    for key in ALL_KEYS:
        monkeypatch.delenv(key, raising=False)
    return tmp_path / "absent.env"


# --------------------------------------------------------------------------- #
# Required settings have no default
# --------------------------------------------------------------------------- #

def test_nav_missing_raises_and_names_the_key(clean_env):
    cfg = Config.load(clean_env)
    assert cfg.risk.nav_vnd is None, "an absent NAV must stay absent, not become a number"
    with pytest.raises(MissingConfigError) as exc:
        cfg.risk.require_nav()
    assert exc.value.keys == ["NAV_VND"]
    assert ".env.example" in str(exc.value)


def test_blank_nav_is_absent_not_zero(clean_env, monkeypatch):
    """``NAV_VND=`` in a .env means "not filled in", not "an empty account"."""
    monkeypatch.setenv("NAV_VND", "   ")
    cfg = Config.load(clean_env)
    assert cfg.risk.nav_vnd is None
    with pytest.raises(MissingConfigError):
        cfg.risk.require_nav()


def test_database_url_missing_raises(clean_env):
    cfg = Config.load(clean_env)
    with pytest.raises(MissingConfigError) as exc:
        cfg.db.require()
    assert exc.value.keys == ["DATABASE_URL"]


def test_telegram_chat_reports_every_missing_key_at_once(clean_env):
    """A fresh clone misses several keys; reporting them one per run is hostile."""
    cfg = Config.load(clean_env)
    with pytest.raises(MissingConfigError) as exc:
        cfg.telegram.require_chat()
    assert exc.value.keys == ["TELEGRAM_BOT_TOKEN", "TELEGRAM_ALLOWED_USER_IDS"]


def test_telegram_push_needs_channel_even_when_chat_is_configured(clean_env, monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "token-placeholder")
    monkeypatch.setenv("TELEGRAM_ALLOWED_USER_IDS", "111")
    cfg = Config.load(clean_env)
    cfg.telegram.require_chat()  # chat is ready
    with pytest.raises(MissingConfigError) as exc:
        cfg.telegram.require_push()
    assert exc.value.keys == ["TELEGRAM_CHANNEL_ID"]


def test_fireant_path_placeholder_is_treated_as_unset(clean_env, monkeypatch):
    """.env.example ships ``[FireAnt_database_path]``; it must not reach the filesystem."""
    monkeypatch.setenv("FIREANT_DB_PATH", "[FireAnt_database_path]")
    cfg = Config.load(clean_env)
    assert cfg.vn.fireant_db_path is None
    with pytest.raises(MissingConfigError):
        cfg.vn.require_fireant_path()


# --------------------------------------------------------------------------- #
# Defaults are tied to the course material
# --------------------------------------------------------------------------- #

def test_risk_defaults_match_the_course(clean_env):
    cfg = Config.load(clean_env)
    # materials/kt06/bai8.md section 2: 0.3% per unit, at most 3 units per symbol,
    # at most 10 symbols, at most 30 units.
    assert cfg.risk.risk_pct_per_unit == Decimal("0.003")
    assert cfg.risk.max_units_per_symbol == 3
    assert cfg.risk.max_symbols == 10
    assert cfg.risk.max_units_total == 30
    # KT07 section 9.4: 1-2% per trade (the course's worked example uses 2%),
    # and never more than 10% of NAV in one symbol.
    assert cfg.risk.risk_pct_per_trade == Decimal("0.02")
    assert cfg.risk.max_weight_per_symbol == Decimal("0.10")
    # The user's decision on 2026-12-07: satisfy both frameworks.
    assert cfg.risk.sizing_mode == "min"


def test_indicator_defaults_match_the_course(clean_env):
    cfg = Config.load(clean_env)
    # bai6.md's formula sheet and the original prototype use ATR(20); bai8.md says 14.
    # The default follows bai6.md, and the setting exists because they disagree.
    assert cfg.indicators.atr_period == 20
    assert (cfg.indicators.tenkan, cfg.indicators.kijun, cfg.indicators.senkou_b) == (9, 26, 52)
    # KT07 appendix E item 1 settles on 70%.
    assert cfg.indicators.value_area_pct == Decimal("0.70")
    # KT07 section 5.3: roughly 2x the 20-period volume average counts as high.
    assert cfg.indicators.volume_high_mult == Decimal("2.0")


def test_gate_defaults_match_bai7_filters(clean_env):
    cfg = Config.load(clean_env)
    # materials/kt06/bai7.md: liquidity >= 10 billion VND, price > 10,000 VND,
    # market cap > 1,000 billion VND. These three cut 1,600+ symbols to 175.
    assert cfg.gates.min_trading_value_ma20_vnd == Decimal("10000000000")
    assert cfg.gates.min_price_vnd == Decimal("10000")
    assert cfg.gates.min_market_cap_vnd == Decimal("1000000000000")
    # KT07 needs a long context window; the prototype's 60-bar minimum is too short.
    assert cfg.gates.min_bars_daily == 250


def test_ratios_are_decimal_not_float(clean_env):
    """0.003 as a float is 0.0029999999999999996, which would surface in a risk figure."""
    cfg = Config.load(clean_env)
    assert isinstance(cfg.risk.risk_pct_per_unit, Decimal)
    assert str(cfg.risk.risk_pct_per_unit) == "0.003"


def test_llm_defaults(clean_env):
    cfg = Config.load(clean_env)
    # Looked up 2026-12-07: Opus 5.5 defaults to medium effort.
    assert cfg.llm.model == "claude-opus-5-5"
    assert cfg.llm.effort == "medium"
    assert cfg.llm.daily_budget_usd is None, "an unset budget must not become a zero budget"


# --------------------------------------------------------------------------- #
# Invalid values are rejected rather than coerced
# --------------------------------------------------------------------------- #

@pytest.mark.parametrize(
    ("key", "value", "why"),
    [
        ("SIZING_MODE", "aggressive", "not one of min/kt06/kt07"),
        ("RISK_PCT_PER_TRADE", "5", "a fraction above 1 would risk 500% of capital"),
        ("RISK_PCT_PER_TRADE", "0", "zero risk sizes every position at zero"),
        ("MAX_WEIGHT_PER_SYMBOL", "-0.1", "negative weight"),
        ("NAV_VND", "a lot", "not a number"),
        ("NAV_VND", "-1000", "negative capital"),
        ("ATR_PERIOD", "0", "a zero period cannot produce an average"),
        ("ATR_PERIOD", "twenty", "not a number"),
        ("PRICE_UNIT", "USD", "only VND and KVND are handled by the ingest layer"),
        # vnstock was removed from PyPI and CafeF replaced it, so naming it is now an
        # error rather than the default it used to be.
        ("VN_DEFAULT_SOURCE", "vnstock", "no adapter exists for it any more"),
        ("QMV_NDAY", "0", "asking for zero sessions returns nothing useful"),
        ("LLM_EFFORT", "turbo", "not an effort level the API accepts"),
        ("TELEGRAM_ALLOWED_USER_IDS", "alice,bob", "Telegram ids are integers"),
        ("VALUE_AREA_PCT", "70", "must be a fraction, not a percentage"),
        # Decimal() accepts these two spellings and neither survives a risk
        # calculation. Measured 2026-12-10: Decimal("Infinity") <= 0 is False, so an
        # infinite NAV passed the positive-amount check, and Decimal("NaN") <= 0
        # raises InvalidOperation, so a traceback replaced this module's own error.
        ("NAV_VND", "Infinity", "an unbounded account size is not an account size"),
        ("NAV_VND", "NaN", "must be this module's error, not a decimal traceback"),
        ("MIN_STOP_ATR_MULT", "Infinity", "a stop multiplier has to be finite"),
        ("MIN_PRICE_VND", "NaN", "a gate threshold has to be a number"),
        # An unrecognised boolean used to be silently false, so a typo turned a data
        # source off and said nothing.
        ("QMV_ENABLED", "ture", "a misspelled flag must not quietly disable QMV"),
        ("LLM_ENABLED", "maybe", "not a boolean"),
    ],
)
def test_invalid_values_raise(clean_env, monkeypatch, key, value, why):
    monkeypatch.setenv(key, value)
    with pytest.raises(InvalidConfigError) as exc:
        Config.load(clean_env)
    assert key in str(exc.value), why


@pytest.mark.parametrize("value", ["1", "true", "TRUE", "yes", "on", "y", "t"])
def test_boolean_true_spellings(clean_env, monkeypatch, value):
    monkeypatch.setenv("QMV_ENABLED", value)
    assert Config.load(clean_env).qmv.enabled is True


@pytest.mark.parametrize("value", ["0", "false", "FALSE", "no", "off", "n", "f"])
def test_boolean_false_spellings(clean_env, monkeypatch, value):
    monkeypatch.setenv("LLM_ENABLED", value)
    assert Config.load(clean_env).llm.enabled is False


def test_nav_accepts_grouped_digits(clean_env, monkeypatch):
    """A user typing a billion with separators should not be told it is not a number."""
    monkeypatch.setenv("NAV_VND", "1000000000")
    assert Config.load(clean_env).risk.require_nav() == Decimal("1000000000")


# --------------------------------------------------------------------------- #
# Privacy boundary and provenance
# --------------------------------------------------------------------------- #

def test_allowed_user_ids_gate_direct_messages(clean_env, monkeypatch):
    """Absolute share counts and NAV go only to these ids; the channel never sees them."""
    monkeypatch.setenv("TELEGRAM_ALLOWED_USER_IDS", "111, 222 ,333")
    cfg = Config.load(clean_env)
    assert cfg.telegram.allowed_user_ids == frozenset({111, 222, 333})
    assert cfg.telegram.is_allowed(222)
    assert not cfg.telegram.is_allowed(444)


def test_empty_allowlist_denies_everyone(clean_env):
    """An unset allowlist must fail closed, not open."""
    cfg = Config.load(clean_env)
    assert cfg.telegram.allowed_user_ids == frozenset()
    assert not cfg.telegram.is_allowed(111)


def test_env_keys_used_reports_names_never_values(clean_env, monkeypatch):
    """AGENTS.md section 5: record which inputs a run depended on, without the secrets."""
    secret = "super-secret-token-value"
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", secret)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-ant-not-a-real-key")
    cfg = Config.load(clean_env)
    keys = cfg.env_keys_used()
    assert "TELEGRAM_BOT_TOKEN" in keys
    assert "ANTHROPIC_API_KEY" in keys
    joined = " ".join(keys)
    assert secret not in joined
    assert "sk-ant" not in joined


def test_unset_keys_are_not_reported_as_used(clean_env, monkeypatch):
    monkeypatch.setenv("NAV_VND", "500000000")
    assert Config.load(clean_env).env_keys_used() == ["NAV_VND"]


# --------------------------------------------------------------------------- #
# Unit conversion
# --------------------------------------------------------------------------- #

def test_price_unit_conversion_factor(clean_env, monkeypatch):
    """The prototype filtered liquidity at 10_000_000 while the course says 10 billion.

    Measured on 2026-12-09, those agree exactly: CafeF quotes thousands of dong, so
    10_000_000 thousand dong *is* 10 billion dong. KVND is therefore the default,
    and the factor stays explicit rather than guessed per data source.
    """
    assert Config.load(clean_env).vn.price_to_vnd == Decimal(1000), "KVND is the default"
    monkeypatch.setenv("PRICE_UNIT", "VND")
    assert Config.load(clean_env).vn.price_to_vnd == Decimal(1)


def test_nothing_in_the_data_layer_converts_a_price_at_ingest():
    """⭐ The invariant two documents used to deny.

    `ptkt/config.py` and `.env.example` both claimed "the ingest layer normalises
    everything to VND before anything is stored". They were wrong, and wrong in the
    expensive direction: code written against that sentence would compare a CafeF
    close of 7.20 against MIN_PRICE_VND=10000 and reject the entire market.

    This checks the behaviour rather than the prose. A price that goes through the
    reader comes out in the source's own unit, untouched.
    """
    from datetime import date

    from ptkt.data.sources import vn_cafef
    from tests.test_cafef import build_archive

    frame, _ = vn_cafef.parse_archive(build_archive(), date(2026, 12, 8))
    aaa = frame[frame["symbol"] == "AAA"].iloc[0]
    assert float(aaa["close"]) == 6.14, "6.14 thousand dong, not 6140"


def test_the_price_unit_documents_state_that_explicitly():
    """And the prose has to agree with it.

    A behaviour test cannot catch a comment that teaches the next reader to double the
    scale, and AGENTS.md section 3.2 forbids two statements about one subject
    disagreeing. Both files now carry the rule in the negative, next to the setting.

    ⚠️ This asserts what the files *do* say, not what they no longer say. Checking for
    the absence of the old sentence looked stronger and was in fact broken: both files
    deliberately quote it while explaining the correction, so an absence assertion
    failed on the very text that fixes the problem. Same trap as the migration-comment
    tests of 2026-12-09 (see that session log's Correction #2), from the other side.
    """
    root = Path(__file__).resolve().parents[1]
    config_source = (root / "ptkt" / "config.py").read_text(encoding="utf-8")
    env_example = (root / ".env.example").read_text(encoding="utf-8")

    assert "Nothing is converted at ingest" in config_source
    assert "price_to_vnd" in config_source

    assert "KHÔNG quy đổi lúc nạp" in env_example
    assert "đúng đơn vị nguồn" in env_example


def test_cafef_is_the_default_vn_source(clean_env):
    """vnstock was removed from PyPI; CafeF needs no login and covers the market."""
    cfg = Config.load(clean_env)
    assert cfg.vn.default_source == "cafef"
    assert "cafef1.mediacdn.vn" in cfg.cafef.base_url


def test_qmv_is_off_until_turned_on(clean_env):
    """Nothing contacts QMV with the user's own credentials by default."""
    cfg = Config.load(clean_env)
    assert cfg.qmv.enabled is False
    assert cfg.qmv.username is None
    assert cfg.qmv.password is None


def test_qmv_reports_both_missing_credentials_at_once(clean_env, monkeypatch):
    monkeypatch.setenv("QMV_ENABLED", "true")
    cfg = Config.load(clean_env)
    with pytest.raises(MissingConfigError) as exc:
        cfg.qmv.require_credentials()
    assert exc.value.keys == ["QMV_USERNAME", "QMV_PASSWORD"]


def test_qmv_password_is_reported_by_name_only(clean_env, monkeypatch):
    """env_keys_used feeds run_log; a credential must never reach it."""
    secret = "qmv-password-that-must-not-appear"
    monkeypatch.setenv("QMV_USERNAME", "someone@example.com")
    monkeypatch.setenv("QMV_PASSWORD", secret)
    keys = Config.load(clean_env).env_keys_used()
    assert "QMV_PASSWORD" in keys
    assert secret not in keys
    assert not any(secret in key for key in keys)


def test_timezone_resolves(clean_env):
    """The VPS runs UTC, so the market calendar must come from this setting."""
    cfg = Config.load(clean_env)
    assert cfg.db.local_tz_name == "Asia/Ho_Chi_Minh"
    assert cfg.db.tz.key == "Asia/Ho_Chi_Minh"


def test_unknown_timezone_raises(clean_env, monkeypatch):
    monkeypatch.setenv("LOCAL_TZ", "Asia/Nowhere")
    cfg = Config.load(clean_env)
    with pytest.raises(InvalidConfigError):
        _ = cfg.db.tz

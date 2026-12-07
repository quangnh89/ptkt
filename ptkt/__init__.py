"""ptkt — market screener and position-sizing engine for the KT06 and KT07 methods.

Layout (see docs/methodology-mapping.md for the rule -> source mapping):

    config      configuration loaded from .env, with no invented defaults
    data        ingestion, database schema, timeframe resampling
    indicators  Ichimoku, ATR, volume, volume profile, swings, CVD
    kt06        Ichimoku signal classification, market stage, Sakata structures
    kt07        trading range detection, Wyckoff phases, VSA, POE
    decision    gates, scoring, position sizing, take-profit ladders, portfolio
    backtest    scenario engine and SQN metrics
    narrate     engine -> analysis card -> narrated text, with a numeric guard
    bot         Telegram front end (chat handlers and channel push)
"""

__version__ = "0.1.0"

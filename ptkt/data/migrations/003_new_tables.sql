-- 003_new_tables.sql
--
-- Tables the engine, the bot and the audit trail need. Created with IF NOT EXISTS
-- so this is safe to re-run.
--
-- `run_log` and `llm_call` implement AGENTS.md section 1 and 3.3 inside the running
-- system: a wrong output can be traced back to the exact run that produced it.
-- `run_log.env_keys` stores variable NAMES only, never values (section 5).

BEGIN;

CREATE TABLE IF NOT EXISTS symbol_meta (
    market          text NOT NULL,
    symbol          text NOT NULL,
    exchange        text,
    sector          text,
    market_cap_vnd  numeric,
    lot_size        integer,
    listed_on       timestamptz,
    price_adjusted  boolean,
    active          boolean NOT NULL DEFAULT true,
    first_seen      timestamptz,
    last_seen       timestamptz,
    extra           jsonb,
    CONSTRAINT pk_symbol_meta PRIMARY KEY (market, symbol)
);

-- One row per session per symbol from QMV's GetChiSoTienVaoCoPhieu.
-- Promoted columns are the fields the engine actually reads; `raw` keeps the whole
-- payload (roughly 150 fields) so nothing is lost and nothing has to be guessed.
--
-- TargetPrice1, TargetPrice2 and StopLoss stay inside `raw` on purpose. They are
-- QMV's own price targets, this system does not emit price targets, and promoting
-- them to columns would invite exactly that.
CREATE TABLE IF NOT EXISTS qmv_bar (
    symbol              text NOT NULL,
    ts                  timestamptz NOT NULL,
    close               numeric,
    volume              numeric,
    trading_score       numeric,
    dspi                numeric,
    dspi_ma20           numeric,
    tien_vao_manh       integer,
    tien_ra_manh        integer,
    flag_spring         integer,
    flag_upthrust       integer,
    val_20              numeric,
    raw                 jsonb NOT NULL,
    fetched_at          timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT pk_qmv_bar PRIMARY KEY (symbol, ts)
);

CREATE TABLE IF NOT EXISTS orderflow_bar (
    market      text NOT NULL,
    symbol      text NOT NULL,
    interval    text NOT NULL,
    ts          timestamptz NOT NULL,
    source      text NOT NULL,
    delta       numeric,
    cvd         numeric,
    developing_poc numeric,
    buy_volume  numeric,
    sell_volume numeric,
    raw         jsonb,
    CONSTRAINT pk_orderflow_bar PRIMARY KEY (market, symbol, interval, ts, source)
);

CREATE TABLE IF NOT EXISTS signal (
    market      text NOT NULL,
    symbol      text NOT NULL,
    interval    text NOT NULL,
    asof        timestamptz NOT NULL,
    kind        text NOT NULL,
    strength    numeric,
    payload     jsonb,
    CONSTRAINT pk_signal PRIMARY KEY (market, symbol, interval, asof, kind)
);

CREATE TABLE IF NOT EXISTS recommendation (
    asof            timestamptz NOT NULL,
    market          text NOT NULL,
    symbol          text NOT NULL,
    action          text NOT NULL,
    poe             text,
    entry_low       numeric,
    entry_high      numeric,
    stop_loss       numeric,
    pct_nav         numeric,
    qty             numeric,
    score           numeric,
    rationale       jsonb,
    CONSTRAINT pk_recommendation PRIMARY KEY (asof, market, symbol)
);

-- Stops the channel reposting the same setup every day. A phase change counts as a
-- new signal, which is why `kind` is part of the key.
CREATE TABLE IF NOT EXISTS pushed_signal (
    market          text NOT NULL,
    symbol          text NOT NULL,
    kind            text NOT NULL,
    first_pushed_at timestamptz NOT NULL DEFAULT now(),
    last_pushed_at  timestamptz,
    message_id      text,
    CONSTRAINT pk_pushed_signal PRIMARY KEY (market, symbol, kind)
);

CREATE TABLE IF NOT EXISTS bot_user (
    telegram_user_id bigint NOT NULL,
    username         text,
    watchlist        jsonb,
    daily_limit      integer,
    usage_date       date,
    current_usage    integer NOT NULL DEFAULT 0,
    created_at       timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT pk_bot_user PRIMARY KEY (telegram_user_id)
);

CREATE TABLE IF NOT EXISTS llm_call (
    call_id             text NOT NULL,
    ts                  timestamptz NOT NULL DEFAULT now(),
    model               text NOT NULL,
    input_tokens        integer,
    output_tokens       integer,
    cache_read_tokens   integer,
    cost_usd            numeric,
    guard_passed        boolean,
    guard_detail        jsonb,
    CONSTRAINT pk_llm_call PRIMARY KEY (call_id)
);

CREATE TABLE IF NOT EXISTS run_log (
    run_id      text NOT NULL,
    started_at  timestamptz NOT NULL DEFAULT now(),
    finished_at timestamptz,
    command     text NOT NULL,
    status      text,
    -- Variable NAMES only. AGENTS.md section 5: never record a value.
    env_keys    jsonb,
    git_sha     text,
    detail      jsonb,
    CONSTRAINT pk_run_log PRIMARY KEY (run_id)
);

COMMIT;

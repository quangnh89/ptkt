-- 002_add_market_interval.sql
--
-- Widen the ohlcv primary key from (symbol, ts) to
-- (market, symbol, interval, ts).
--
-- Why: the old key cannot hold a daily and a weekly bar for the same symbol, and
-- KT06 requires the weekly frame (bai8.md:400-401). It also cannot separate a VN
-- ticker from a crypto pair of the same name.
--
-- Existing rows came from the CafeF and FireAnt readers, which only ever produced
-- daily Vietnamese stock bars, so backfilling the two new columns with 'vn' and
-- '1D' is correct for every row already stored.
--
-- No DROP TABLE, no DELETE. Count rows before and after and compare:
--
--   SELECT count(*) FROM ohlcv;

BEGIN;

ALTER TABLE ohlcv ADD COLUMN IF NOT EXISTS market   text NOT NULL DEFAULT 'vn';
ALTER TABLE ohlcv ADD COLUMN IF NOT EXISTS interval text NOT NULL DEFAULT '1D';

-- Drop the default once the backfill has happened: new writes must state the
-- market and interval explicitly rather than silently inheriting 'vn'/'1D'.
ALTER TABLE ohlcv ALTER COLUMN market   DROP DEFAULT;
ALTER TABLE ohlcv ALTER COLUMN interval DROP DEFAULT;

ALTER TABLE ohlcv DROP CONSTRAINT IF EXISTS pk_ohlcv_symbol_ts;
ALTER TABLE ohlcv DROP CONSTRAINT IF EXISTS ohlcv_pkey;

ALTER TABLE ohlcv
  ADD CONSTRAINT pk_ohlcv PRIMARY KEY (market, symbol, interval, ts);

COMMIT;

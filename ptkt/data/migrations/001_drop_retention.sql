-- 001_drop_retention.sql
--
-- Remove the retention policies the earlier project attached to both tables.
--
-- Evidence: materials/stock-screener/app/src/models/timescaledb/ohlcv.py:76 and
-- .../signal.py:62 both call add_retention_policy(..., INTERVAL '300 days'), and
-- the QuestDB variant's comment (questdb/ohlcv.py:49, "toi uu cho 300 ngay")
-- confirms the horizon was intended rather than accidental.
--
-- Why this must run first: 300 calendar days is about 205 trading bars. That is
-- below this system's own MIN_BARS_DAILY of 250, and it makes the KT06 backtest
-- over 2010-2024 impossible. Backfilling before the policy is gone would mean
-- the background job deletes the history as fast as it arrives.
--
-- This script only detaches jobs. It does not delete, move or rewrite any row.

SELECT remove_retention_policy('ohlcv', if_exists => TRUE);
SELECT remove_retention_policy('signal', if_exists => TRUE);

-- Verification, to be read by a human rather than asserted here:
--
--   SELECT hypertable_name, proc_name, schedule_interval
--     FROM timescaledb_information.jobs
--    WHERE proc_name = 'policy_retention';
--   -- expected: zero rows
--
--   SELECT min(ts) AS oldest, max(ts) AS newest, count(*) AS bars FROM ohlcv;
--   -- If `oldest` is roughly 300 days ago, the deep history is already gone and
--   -- the full range has to be backfilled from CafeF.

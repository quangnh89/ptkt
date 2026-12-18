-- 001_drop_retention.sql
--
-- ⭐ LEGACY-ONLY as of 2026-12-15. On a database created by `ptkt init-db` this file
-- does nothing and always will: that database has no timescaledb extension, so the
-- guard below returns immediately. It is kept, rather than deleted, because
-- DATABASE_URL may still be pointed at the earlier project's TimescaleDB, where the
-- policy this removes deletes history faster than a backfill can write it -- and
-- because deleting the file would delete the record of how that was found.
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
--
-- Everything is guarded, because this file is a migration for the *earlier
-- project's* database and it also has to run against a brand new one. On a fresh
-- database there is no policy to remove, and "nothing to do" must not be an error:
-- remove_retention_policy() takes a REGCLASS, so naming a table that does not
-- exist raises 42P01 regardless of if_exists (if_exists speaks about the policy,
-- not about the table). Unguarded, this file failed on the very first statement of
-- a new install and apply_migrations() then stopped before 002 and 003.

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_extension WHERE extname = 'timescaledb') THEN
        RAISE NOTICE 'timescaledb is not installed, so no retention policy can exist. Nothing to do.';
        RETURN;
    END IF;

    IF to_regclass('public.ohlcv') IS NOT NULL THEN
        PERFORM remove_retention_policy('ohlcv', if_exists => TRUE);
        RAISE NOTICE 'Any retention policy on ohlcv has been detached.';
    ELSE
        RAISE NOTICE 'Table ohlcv does not exist yet; no retention policy to detach.';
    END IF;

    IF to_regclass('public.signal') IS NOT NULL THEN
        PERFORM remove_retention_policy('signal', if_exists => TRUE);
        RAISE NOTICE 'Any retention policy on signal has been detached.';
    ELSE
        RAISE NOTICE 'Table signal does not exist yet; it is created by 003.';
    END IF;
END $$;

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
--
-- `ptkt db-status` runs both of these for you.

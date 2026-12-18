-- 002_add_market_interval.sql
--
-- ⭐ LEGACY-ONLY as of 2026-12-15. On a database created by `ptkt init-db` this file
-- does nothing: init_db already builds ohlcv with this key -- it has to, because
-- PostgreSQL requires the partition key inside every unique constraint and ohlcv is
-- partitioned by interval -- so the pk_ohlcv guard below returns immediately. Kept
-- for a database that came from the earlier project.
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
--
-- `ptkt migrate --apply` does that counting for you and refuses to report success
-- if the number moved.
--
-- Three guards, all for the same reason: this file is a migration for the *earlier
-- project's* database, and it also has to run on a database where ptkt's own
-- init_db() has already created ohlcv with the right key.
--
--   1. Table absent  -> nothing to migrate. Unguarded, ALTER TABLE raised 42P01 on
--      every fresh install, which is the normal state of a new deployment.
--   2. Key already correct -> leave it alone. Unguarded, ADD CONSTRAINT pk_ohlcv
--      failed with "already exists" on a database init_db() had just set up.
--   3. Compressed chunks present -> stop with an instruction instead of a cryptic
--      storage-layer error. The earlier project compressed after one day
--      (materials/stock-screener: compress_after => 1 day), so its database very
--      likely has compressed chunks, and TimescaleDB will not let a primary key be
--      replaced while they exist.
--      ⚠️ UNVERIFIED: this branch has never run against a real TimescaleDB server.

DO $$
DECLARE
    compressed_chunks bigint := 0;
BEGIN
    IF to_regclass('public.ohlcv') IS NULL THEN
        RAISE NOTICE 'Table ohlcv does not exist; nothing to migrate. init_db() creates it with the wide key already.';
        RETURN;
    END IF;

    ALTER TABLE ohlcv ADD COLUMN IF NOT EXISTS market   text NOT NULL DEFAULT 'vn';
    ALTER TABLE ohlcv ADD COLUMN IF NOT EXISTS interval text NOT NULL DEFAULT '1D';

    -- Drop the default once the backfill has happened: new writes must state the
    -- market and interval explicitly rather than silently inheriting 'vn'/'1D'.
    ALTER TABLE ohlcv ALTER COLUMN market   DROP DEFAULT;
    ALTER TABLE ohlcv ALTER COLUMN interval DROP DEFAULT;

    IF EXISTS (
        SELECT 1 FROM pg_constraint
         WHERE conname = 'pk_ohlcv' AND conrelid = 'public.ohlcv'::regclass
    ) THEN
        RAISE NOTICE 'pk_ohlcv is already in place; the key is not touched.';
        RETURN;
    END IF;

    IF EXISTS (SELECT 1 FROM pg_extension WHERE extname = 'timescaledb') THEN
        SELECT count(*) INTO compressed_chunks
          FROM timescaledb_information.chunks
         WHERE hypertable_name = 'ohlcv' AND is_compressed;

        IF compressed_chunks > 0 THEN
            RAISE EXCEPTION
                'ohlcv has % compressed chunk(s), and the primary key cannot be replaced while they exist. Decompress first, then re-run: SELECT decompress_chunk(c, true) FROM show_chunks(''ohlcv'') c;',
                compressed_chunks;
        END IF;
    END IF;

    ALTER TABLE ohlcv DROP CONSTRAINT IF EXISTS pk_ohlcv_symbol_ts;
    ALTER TABLE ohlcv DROP CONSTRAINT IF EXISTS ohlcv_pkey;
    ALTER TABLE ohlcv ADD CONSTRAINT pk_ohlcv PRIMARY KEY (market, symbol, interval, ts);
    RAISE NOTICE 'ohlcv primary key is now (market, symbol, interval, ts).';
END $$;

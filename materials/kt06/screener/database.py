# database.py
# -*- coding: utf-8 -*-

#pylint: disable=missing-module-docstring,missing-function-docstring,missing-class-docstring,broad-exception-caught,logging-fstring-interpolation

import logging
from datetime import date
import pandas as pd
from sqlalchemy import (
    create_engine, MetaData, Table, Column,
    Text, DateTime, Float, PrimaryKeyConstraint, text
)
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.engine import Engine

from dotenv import load_dotenv
load_dotenv()

# --------------------------- Logging ---------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
log = logging.getLogger("ohlcv")

# --------------------------- DB Schema ---------------------------
metadata = MetaData()

ohlcv_table = Table(
    "ohlcv", metadata,
    Column("symbol", Text, nullable=False),
    Column("ts", DateTime(timezone=True), nullable=False),  # lưu 00:00:00+07:00 cho nến D
    Column("open", Float, nullable=False),
    Column("high", Float, nullable=False),
    Column("low",  Float, nullable=False),
    Column("close", Float, nullable=False),
    Column("volume", Float, nullable=False),
    PrimaryKeyConstraint("symbol", "ts", name="pk_ohlcv_symbol_ts")
)

# --------------------------- Helpers ---------------------------
def get_engine(db_url: str) -> Engine:
    """Tạo SQLAlchemy Engine từ DB URL."""
    if not db_url:
        raise RuntimeError("No DATABASE_URL. Use --db-url or DATABASE_URL.")
    return create_engine(db_url, future=True)

def ensure_timescale(engine: Engine):
    """Tạo extension TimescaleDB, bảng, và hypertable nếu chưa có."""
    with engine.begin() as conn:
        # Bật extension (an toàn nếu đã tồn tại)
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS timescaledb;"))
        # Tạo bảng nếu chưa có
        metadata.create_all(conn)
        # Tạo hypertable nếu chưa có (TimescaleDB >=2.0 hỗ trợ if_not_exists)
        conn.execute(text("""
            SELECT create_hypertable('ohlcv', by_range('ts'),
                   if_not_exists => TRUE, migrate_data => TRUE);
        """))


def query_all_symbols(engine: Engine, sorted_by_desc=False) -> pd.DataFrame:
    """Truy vấn danh sách symbol từ bảng ohlcv."""
    query = ohlcv_table.select().with_only_columns(ohlcv_table.c.symbol).distinct()
    with engine.connect() as conn:
        result = conn.execute(query)
        rows = result.fetchall()
        symbols = [row[0] for row in rows]
    return pd.DataFrame(sorted(symbols, reverse=sorted_by_desc), columns=["symbol"])


def query_ohlcv(engine: Engine, symbol: str, start: date, end: date) -> pd.DataFrame:
    """Truy vấn OHLCV từ TimescaleDB cho symbol trong [start, end]."""
    if symbol is not None and len(symbol) > 0:
        query = ohlcv_table.select().where(
            (ohlcv_table.c.symbol == symbol) &
            (ohlcv_table.c.ts >= pd.Timestamp(start).to_pydatetime()) &
            (ohlcv_table.c.ts <= pd.Timestamp(end).to_pydatetime())
        ).order_by(ohlcv_table.c.ts.asc())
    else:
        query = ohlcv_table.select().where(
            (ohlcv_table.c.ts >= pd.Timestamp(start).to_pydatetime()) &
            (ohlcv_table.c.ts <= pd.Timestamp(end).to_pydatetime())
        ).group_by(ohlcv_table.c.symbol, ohlcv_table.c.ts).order_by(ohlcv_table.c.ts.asc())

    with engine.connect() as conn:
        result = conn.execute(query)
        rows = result.fetchall()
        if not rows:
            return pd.DataFrame(columns=["symbol", "ts", "open", "high", "low", "close", "volume"])
        df = pd.DataFrame(rows, columns=result.keys())
        df = df[["symbol", "ts", "open", "high", "low", "close", "volume"]]

        df['close'] = df['close'].mask(df['close'].eq(0)).ffill().astype(float)
        df['open'] = df['open'].mask(df['open'].eq(0), df['close'])
        df['high'] = df['high'].mask(df['high'].eq(0), df['close'])
        df['low'] = df['low'].mask(df['low'].eq(0), df['close'])
        return df

def upsert_ohlcv(engine: Engine, symbol: str, df: pd.DataFrame):
    if df.empty:
        return 0
    # Chuẩn bị records
    records = []
    for _, r in df.iterrows():
        records.append({
            "symbol": r["symbol"] if symbol is None else symbol,
            "ts":     pd.Timestamp(r["ts"]).to_pydatetime(),  # timezone-aware
            "open":   float(r["open"]),
            "high":   float(r["high"]),
            "low":    float(r["low"]),
            "close":  float(r["close"]),
            "volume": float(r["volume"]),
        })

    stmt = pg_insert(ohlcv_table).values(records)
    do_update_stmt = stmt.on_conflict_do_update(
        index_elements=["symbol", "ts"],
        set_={
            "open":   stmt.excluded.open,
            "high":   stmt.excluded.high,
            "low":    stmt.excluded.low,
            "close":  stmt.excluded.close,
            "volume": stmt.excluded.volume,
        }
    )

    with engine.begin() as conn:
        conn.execute(do_update_stmt)
        conn.commit()

    return len(records)

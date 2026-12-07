# ohlcv.py
# -*- coding: utf-8 -*-

#pylint: disable=missing-module-docstring,missing-function-docstring,missing-class-docstring,broad-exception-caught,logging-fstring-interpolation


import os
import sys
import time
import argparse
import logging
from datetime import datetime, timedelta, date
from zoneinfo import ZoneInfo
import pandas as pd
from utils import normalize_df, utc7_today, resolve_date_args, last_n_bars
from dotenv import load_dotenv
from database import get_engine,ensure_timescale, upsert_ohlcv
from sqlalchemy.exc import SQLAlchemyError

load_dotenv()

# vnstock API (yêu cầu cài đặt thư viện tương ứng bạn đang dùng)
import vnstock as vs

try:
    import fireant_reader as fr
    def fetch_symbol_ohlcv_from_fireant(ticker):
        fireant_db_path = os.environ.get("FIREANT_DB_PATH", None)
        if fireant_db_path is None:
            return None
        data_file = fr.find_data_file(ticker, fireant_db_path, fr.DATABASE_EOD)
        if data_file is None:
            return None
        df = fr.read_data(data_file)
        df['date'] = df.apply(lambda row: pd.to_datetime(datetime(int(row['datenum']/10000), int(row['datenum']/100)%100, int(row['datenum']%100)), errors='coerce', utc=True), axis=1)
        df.columns = df.columns.str.lower()
        return normalize_df(df)
except ImportError:
    fetch_symbol_ohlcv_from_fireant = None

# --------------------------- Logging ---------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
log = logging.getLogger("ohlcv")

# --------------------------- Helpers ---------------------------
def fetch_symbol_ohlcv(symbol: str, start: date, end: date, source='VCI') -> pd.DataFrame:
    """Gọi API vnstock để lấy OHLCV ngày cho [start, end].
       Bạn có thể thay đổi hàm dưới cho đúng phiên bản vnstock bạn đang dùng.
    """
    # Ví dụ API phổ biến: stock_historical_data(symbol, start, end, resolution='1D')
    # Nếu thư viện của bạn khác tên hàm/columns, hãy điều chỉnh tại đây.
    df_raw = None
    try:
        if fetch_symbol_ohlcv_from_fireant is not None:
            df_raw = fetch_symbol_ohlcv_from_fireant(symbol)
            if df_raw is not None:
                # Lọc ngày
                #df_raw = df_raw[(df_raw['ts'].dt.date >= start) & (df_raw['ts'].dt.date <= end)].reset_index(drop=True)
                return normalize_df(df_raw)
        stock = vs.Vnstock().stock(symbol=symbol, source=source)
        df_raw = stock.quote.history(
            start=start.strftime("%Y-%m-%d"),
            end=end.strftime("%Y-%m-%d"),
            interval='1D'
        )
    except Exception as e:
        log.warning(f"[{symbol}] Exception: {str(e)}")

    return normalize_df(df_raw)


def main():
    parser = argparse.ArgumentParser(description="Get OHLCV TimescaleDB.")
    parser.add_argument("--db-url", default=os.getenv("DATABASE_URL"), help="SQLAlchemy DB URL")
    parser.add_argument("--tz", default=os.getenv("LOCAL_TZ", "Asia/Ho_Chi_Minh"), help="Timezone local (default Asia/Ho_Chi_Minh)")
    parser.add_argument("--start", help="YYYY-MM-DD")
    parser.add_argument("--end", help="YYYY-MM-DD (optional)")
    parser.add_argument("--count", type=int, help="count D candle (skip weekends/holidays)")
    parser.add_argument("--symbols", help="symbol list, split by comma.")
    parser.add_argument("--max-lookback-days", type=int, default=0, help="use with --count to limit lookback days")
    args = parser.parse_args()

    # Kết nối DB & chuẩn bị Timescale
    try:
        engine = get_engine(args.db_url)
    except Exception as e:
        log.error(f"Database exception: {e}")
        sys.exit(1)

    try:
        ensure_timescale(engine)
    except SQLAlchemyError as e:
        log.error(f"TimescaleDB exception: {e}")
        sys.exit(2)

    # Lấy danh sách symbols
    if args.symbols:
        symbols = [s.strip().upper() for s in args.symbols.split(",") if s.strip()]
    else:
        try:
            listing = vs.Listing()
            symbols = listing.all_symbols()
            # Chuẩn hoá về list string
            if isinstance(symbols, pd.DataFrame) and 'symbol' in [c.lower() for c in symbols.columns]:
                # một số phiên bản trả về DataFrame; cố gắng đọc cột 'symbol'
                df_tmp = symbols.copy()
                df_tmp.columns = [c.lower() for c in df_tmp.columns]
                symbols = df_tmp['symbol'].dropna().astype(str).str.upper().unique().tolist()
            elif isinstance(symbols, (list, tuple)):
                symbols = [str(s).upper() for s in symbols]
            else:
                raise ValueError("not support format.")
        except Exception as e:
            log.error(f"Can not get symbols from vnstock: {e}")
            sys.exit(3)

    if not symbols:
        log.warning("No symbol.")
        sys.exit(0)

    symbols = sorted(symbols)

    # Xác định chế độ ngày
    start, end, mode = resolve_date_args(args, args.tz)
    tz = ZoneInfo(args.tz)
    log.info(f"Mode: {mode}. Timezone: {args.tz}. Symbol: {len(symbols)}")

    total_rows = 0
    for idx, symbol in enumerate(symbols, 1):
        try:
            if mode == "today":
                df = fetch_symbol_ohlcv(symbol, start, end)
            elif mode == "range":
                if start > end:
                    log.warning(f"[{symbol}] start > end, skipped.")
                    continue
                df = fetch_symbol_ohlcv(symbol, start, end)
            else:  # count mode
                # Lấy cửa sổ thô đủ lớn rồi lọc N nến gần nhất
                end_d = utc7_today(args.tz)
                if args.max_lookback_days > 0:
                    start_d = end_d - timedelta(days=args.max_lookback_days)
                else:
                    start_d = end_d - timedelta(days=int(args.count/5)*7 + 30)

                df = fetch_symbol_ohlcv(symbol, start_d, end_d)
                if os.environ.get("FIREANT_INSERT_ALL", None) is None:
                    df = last_n_bars(df, args.count)

            if df.empty:
                if idx % 100 == 0:
                    log.info(f"[{idx}/{len(symbols)}] {symbol}: invalid data.")
                continue

            n = upsert_ohlcv(engine, symbol, df)
            total_rows += n

            #if idx % 50 == 0:
            log.info(f"[{idx}/{len(symbols)}] {symbol}: upsert {n} rows (total: {total_rows}).")
            if os.environ.get("FIREANT_INSERT_ALL", None) is None:
                time.sleep(1)  # tránh gọi API quá nhanh
        except Exception as e:
            log.warning(f"[{symbol}] Exception: {str(e)}")

    log.info(f"Finish. Total records: {total_rows}")

if __name__ == "__main__":
    main()

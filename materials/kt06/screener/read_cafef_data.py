# -*- coding: utf-8 -*-

#pylint: disable=missing-module-docstring,missing-function-docstring,missing-class-docstring,broad-exception-caught,logging-fstring-interpolation


import sys
import os
import io
import argparse
import zipfile
import logging
from datetime import datetime, timedelta
import pandas as pd
import requests
from sqlalchemy.exc import SQLAlchemyError

from database import get_engine,ensure_timescale, upsert_ohlcv
from utils import resolve_date_args, utc7_today

# --------------------------- Logging ---------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
log = logging.getLogger("ohlcv")

def get_cafef_eod(dt: datetime):
    df = None
    try:
        s = requests.Session()
        s.get("https://cafef.vn/du-lieu/du-lieu-download.chn")
        s.headers.update({'referer':"https://cafef.vn/"})
        eod_url = f'https://cafef1.mediacdn.vn/data/ami_data/{dt.strftime("%Y%m%d")}/CafeF.SolieuGD.{dt.strftime("%d%m%Y")}.zip'

        response = s.get(eod_url)
        if response.status_code == 200:
            with zipfile.ZipFile(io.BytesIO(response.content)) as f:
                file_names = f.namelist()
                for name in file_names:
                    with f.open(name) as myfile:
                        exchange_df = pd.read_csv(myfile)
                        exchange_df.rename(columns={
                            "<Ticker>": 'symbol',
                            "<DTYYYYMMDD>": "datenum",
                            "<Open>": 'open',
                            "<High>": 'high',
                            "<Low>": 'low',
                            "<Close>": 'close',
                            "<Volume>": "volume"
                        }, inplace=True)
                        exchange_df['ts'] = exchange_df.apply(lambda row: pd.to_datetime(datetime(int(row['datenum']/10000), int(row['datenum']/100)%100, int(row['datenum']%100)), errors='coerce', utc=True), axis=1)
                        if df is None:
                            df = exchange_df.copy()
                        else:
                            df = pd.concat([df, exchange_df.copy()], ignore_index=True)
        else:
            print(f"Failed to download the file. Status code: {response.status_code}")
    except Exception as e:
        log.warning(f"Exception: {str(e)}")
        df = None

    if df is None or df.empty:
        return pd.DataFrame(columns=["symbol", "ts", "open", "high", "low", "close", "volume"])

    return df[["symbol", "ts", "open", "high", "low", "close", "volume"]]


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

    # Xác định chế độ ngày
    start, end, mode = resolve_date_args(args, args.tz)
    log.info(f"Mode: {mode}. Timezone: {args.tz}.")

    try:
        if mode == "today":
            df = get_cafef_eod(datetime.now())
        elif mode == "range" or mode == "count":
            start_d = end_d = datetime.now()
            if mode == "range":
                if start > end:
                    log.warning("start > end, skipped.")
                else:
                    start_d = start
                    end_d = end
            else:  # count mode
                # Lấy cửa sổ thô đủ lớn rồi lọc N nến gần nhất
                end_d = utc7_today(args.tz)
                if args.max_lookback_days > 0:
                    start_d = end_d - timedelta(days=args.max_lookback_days)
                else:
                    start_d = end_d - timedelta(days=int(args.count/5)*7 + 30)

            delta = end_d - start_d
            num_days = delta.days
            df = None
            for i in range(num_days + 1):
                current_date = start_d + datetime.timedelta(days=i)
                print(current_date)
                current_df = get_cafef_eod(current_date)
                if current_df:
                    if df is None:
                        df = current_df.copy()
                    else:
                        df = pd.concat([df, current_df.copy()], ignore_index=True)
        if (df is not None) and (not df.empty):
            n = upsert_ohlcv(engine, None, df)
            log.info(f"Finish. upsert {n} rows.")
    except Exception as e:
        log.warning(f"Exception: {str(e)}")


if __name__ == "__main__":
    main()

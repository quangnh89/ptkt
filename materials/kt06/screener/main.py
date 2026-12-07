import os
import sys
import argparse
import logging
from datetime import timedelta
import pandas as pd
from utils import utc7_today
from database import get_engine, query_ohlcv
from ichimoku import find_ichimoku_signals as find_signals
from ichimoku import signal_type_to_str as signal_str
from tqdm import tqdm
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
log = logging.getLogger("screener")


def main():
    parser = argparse.ArgumentParser(description="Screener.")
    parser.add_argument("--db-url", default=os.getenv("DATABASE_URL"), help="SQLAlchemy DB URL")
    parser.add_argument("--tz", default=os.getenv("LOCAL_TZ", "Asia/Ho_Chi_Minh"), help="Timezone local (default Asia/Ho_Chi_Minh)")
    parser.add_argument("--start", help="YYYY-MM-DD")
    parser.add_argument("--end", help="YYYY-MM-DD (optional)")
    parser.add_argument("--count", type=int, default=200, help="count D candle (skip weekends/holidays)")
    parser.add_argument("--symbol", default=None, help="Symbol to check.")
    parser.add_argument("--max-lookback-days", type=int, default=0, help="use with --count to limit lookback days")
    args = parser.parse_args()
    start_d = end_d = None
    if args.end:
        end_d = pd.to_datetime(args.end).tz_localize(args.tz)
    else:
        end_d = utc7_today(args.tz)
    if args.start:
        start_d = pd.to_datetime(args.start).tz_localize(args.tz)
    elif args.count:
        # Tính ngày bắt đầu dựa trên số lượng nến D yêu cầu
        if args.max_lookback_days > 0:
            start_d = end_d - timedelta(days=args.max_lookback_days)
        else:
            start_d = end_d - timedelta(days=int(args.count/5)*7 + 30)

    if start_d is None or end_d is None:
        log.error("You must supply --start and/or --end or --count.")
        sys.exit(1)
    print(f"--- Query interval: from {start_d} to {end_d} ---")
    # Kết nối DB & chuẩn bị Timescale
    try:
        engine = get_engine(args.db_url)
    except Exception as e:
        log.error(f"Database exception: {e}")
        sys.exit(1)
    if args.symbol:
        df = query_ohlcv(engine, args.symbol, start_d, end_d)
    else:
        df = query_ohlcv(engine, None, start_d, end_d)
    # Chuẩn bị danh sách mã chứng khoán
    if df.empty:
        log.error("No OHLCV data available for the given time period.")
        sys.exit(1)
    df.rename(columns={
                "symbol": "Ticker",
                "ts": "Date",
                "open": "Open",
                "high": "High",
                "low": "Low",
                "close": "Close",
                "volume": "Volume"}, inplace=True)

    print("--- Searching for Ichimoku signals in queried OHLCV data ---")
    found_signals_df, golden_df, death_df, silver_df = find_signals(df)
    found_signals_df['Signal'] = found_signals_df['Signal'].apply(signal_str)

    print("\n\n" + "="*80)
    print("                      SUMMARY OF ICHIMOKU SIGNALS FOUND")
    print("="*80)

    if found_signals_df.empty:
        print("No signal found.")
    else:
        # Sắp xếp kết quả theo ngày mới nhất trước để dễ theo dõi
        found_signals_df.sort_values(by='Date', ascending=False, inplace=True)

        # Sử dụng các phương thức của pandas để hiển thị bảng đẹp hơn
        pd.set_option('display.max_rows', 500)
        pd.set_option('display.width', 1000)
        pd.set_option('display.precision', 2)

        # Chỉ hiển thị 100 tín hiệu gần nhất để tránh làm ngập màn hình
        print(found_signals_df.head(100).to_string(index=False))
        #print(found_signals_df.to_string(index=False))
        print("\n" + f"(Show 100 of the total {len(found_signals_df)} signals found)")
        print("="*80 + "\n")
        print("Golden Ichimoku Signals:")
        if golden_df.empty:
            print("No Golden Ichimoku signal found.")
        else:
            golden_df.sort_values(by=['price_breakout_kumo', 'volume_ratio', "Ticker"], ascending=[False, False, True], inplace=True)
            print(golden_df.head(100).to_string(index=False))
            print("\n" + f"(Show 100 of the total {len(golden_df)} Golden Ichimoku signals found)")
        print("="*80 + "\n")
        print("Death Ichimoku Signals:")
        if death_df.empty:
            print("No Death Ichimoku signal found.")
        else:
            death_df.sort_values(by=['price_breakdown_kumo', 'volume_ratio', "Ticker"], ascending=[False, False, True], inplace=True)
            print(death_df.head(100).to_string(index=False))
            print("\n" + f"(Show 100 of the total {len(death_df)} Death Ichimoku signals found)")

        print("="*80 + "\n")
        print("Silver Ichimoku Signals:")
        if silver_df.empty:
            print("No Silver Ichimoku signal found.")
        else:
            silver_df.sort_values(by=['tk_cross_up', 'volume_ratio', "Ticker"], ascending=[False, False, True], inplace=True)
            print(silver_df.head(100).to_string(index=False))
            print("\n" + f"(Show 100 of the total {len(silver_df)} Silver Ichimoku signals found)")


if __name__ == "__main__":
    sys.exit(main())
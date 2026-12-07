from datetime import datetime, timedelta, date
from zoneinfo import ZoneInfo
from dateutil.parser import isoparse
import pandas as pd

from dotenv import load_dotenv
load_dotenv()

def utc7_today(tz_name: str) -> date:
    """Lấy ngày hiện tại theo timezone."""
    tz = ZoneInfo(tz_name)
    now = datetime.now(tz)
    return now.date()

def resolve_date_args(args, tz_name: str):
    today_local = utc7_today(tz_name)
    if args.count is not None:
        # Count mode: không cần start/end cố định; sẽ quyết định phạm vi rộng rồi cắt N cuối
        return None, None, "count"
    if args.start and not args.end:
        start = isoparse(args.start).date()
        end = today_local
        return start, end, "range"
    if args.start and args.end:
        start = isoparse(args.start).date()
        end = isoparse(args.end).date()
        return start, end, "range"
    # Default: only today
    return today_local-timedelta(days=1), today_local, "today"


def normalize_df(df: pd.DataFrame) -> pd.DataFrame:
    """Chuẩn hoá cột về: ts, open, high, low, close, volume (lowercase).
       Tự nhận biết tên cột khác nhau giữa các phiên bản vnstock.
    """
    if df is None or df.empty:
        return pd.DataFrame(columns=["ts", "open", "high", "low", "close", "volume"])

    # Chuẩn hoá tên cột
    cols = {c.lower(): c for c in df.columns}
    # Tên khả dĩ
    time_keys   = [k for k in cols if k in ("time", "date", "tradingdate", "ts")]
    open_keys   = [k for k in cols if k in ("open", "o")]
    high_keys   = [k for k in cols if k in ("high", "h")]
    low_keys    = [k for k in cols if k in ("low", "l")]
    close_keys  = [k for k in cols if k in ("close", "c")]
    vol_keys    = [k for k in cols if k in ("volume", "vol", "v")]

    if not time_keys or not open_keys or not high_keys or not low_keys or not close_keys or not vol_keys:
        # Thử đổi sang lowercase toàn bộ để truy xuất trực tiếp
        dfn = df.copy()
        dfn.columns = [c.lower() for c in dfn.columns]
        for need, keys in (("time", time_keys), ("open", open_keys), ("high", high_keys),
                           ("low", low_keys), ("close", close_keys), ("volume", vol_keys)):
            if not keys and need in dfn.columns:
                # gán để sử dụng bên dưới
                if need == "time":     time_keys = ["time"]
                elif need == "open":   open_keys = ["open"]
                elif need == "high":   high_keys = ["high"]
                elif need == "low":    low_keys  = ["low"]
                elif need == "close":  close_keys = ["close"]
                elif need == "volume": vol_keys = ["volume"]
        # nếu vẫn thiếu => trả về empty
        if not (time_keys and open_keys and high_keys and low_keys and close_keys and vol_keys):
            return pd.DataFrame(columns=["ts", "open", "high", "low", "close", "volume"])
        df = dfn  # dùng bản lowercase

    # Lấy cột
    tcol = time_keys[0]
    ocol = open_keys[0]
    hcol = high_keys[0]
    lcol = low_keys[0]
    ccol = close_keys[0]
    vcol = vol_keys[0]

    out = pd.DataFrame({
        "ts":     pd.to_datetime(df[tcol], errors="coerce", utc=False),
        "open":   pd.to_numeric(df[ocol], errors="coerce"),
        "high":   pd.to_numeric(df[hcol], errors="coerce"),
        "low":    pd.to_numeric(df[lcol], errors="coerce"),
        "close":  pd.to_numeric(df[ccol], errors="coerce"),
        "volume": pd.to_numeric(df[vcol], errors="coerce"),
    })

    out = out.dropna(subset=["ts", "open", "high", "low", "close", "volume"]).reset_index(drop=True)
    # Select specific columns
    out = out[["ts", "open", "high", "low", "close", "volume"]]
    return out


def last_n_bars(df: pd.DataFrame, n: int) -> pd.DataFrame:
    if df.empty:
        return df
    # Sort theo ts tăng dần, lấy N cuối
    df = df.sort_values("ts")
    return df.tail(n)
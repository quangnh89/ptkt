#!/usr/bin/env python
# -*- coding: utf-8 -*-
# pylint: disable=missing-function-docstring, missing-class-docstring, too-many-locals, line-too-long

"""
ICHIMOKU CROSSOVER SIGNAL SCANNER

Mục đích:
- Đọc dữ liệu OHLCV từ file CSV cho toàn bộ thị trường.
- Với mỗi cổ phiếu, tính toán các thành phần của chỉ báo Ichimoku Kinko Hyo.
- Phát hiện và in ra các tín hiệu giao cắt quan trọng:
  1. Tenkan-sen / Kijun-sen Crossover.
  2. Chikou Span / Price Crossover.
  3. Price / Kumo Crossover (Breakout & Breakdown).

Yêu cầu file CSV đầu vào (data__ohlcv_eod.csv):
- Phải có các cột tối thiểu: 'Ticker', 'Date', 'Open', 'High', 'Low', 'Close'.
- Cột 'Date' phải có định dạng mà pandas có thể nhận diện (ví dụ: YYYY-MM-DD).

Yêu cầu thư viện:
- pandas
- pandas_ta
- tqdm (để hiển thị thanh tiến trình)

Phiên bản ngày 2024-06-12

Cải tiến so với phiên bản 2:
- Đơn giản hóa logic phát hiện tín hiệu
- Sửa lỗi xử lý NaN và tính toán Kumo
- Tách riêng logic tìm Golden/Death Ichimoku
- Code dễ đọc và maintain hơn
"""

import os
import pandas as pd
import pandas_ta
from tqdm import tqdm

# Signal type constants
TK_CROSS_UP = 1
TK_CROSS_DOWN = -1
CHIKOU_CROSS_UP = 2
CHIKOU_CROSS_DOWN = -2
PRICE_BREAKOUT_KUMO = 3
PRICE_BREAKDOWN_KUMO = -3

signal_type_str_map = {
    TK_CROSS_UP: "Tenkan cắt lên Kijun",
    TK_CROSS_DOWN: "Tenkan cắt xuống Kijun",
    CHIKOU_CROSS_UP: "Chikou cắt lên Giá",
    CHIKOU_CROSS_DOWN: "Chikou cắt xuống Giá",
    PRICE_BREAKOUT_KUMO: "Giá breakout khỏi Mây Kumo",
    PRICE_BREAKDOWN_KUMO: "Giá breakdown khỏi Mây Kumo"
}


def signal_type_to_str(signal_type: int) -> str:
    """Chuyển mã tín hiệu số sang chuỗi mô tả."""
    return signal_type_str_map.get(signal_type, "Không xác định")


def calculate_ichimoku_signals(ticker_df):
    """
    Tính toán các tín hiệu Ichimoku từ DataFrame đã có các indicator.

    Args:
        ticker_df: DataFrame có sẵn các cột Ichimoku (tenkan_sen, kijun_sen, etc.)

    Returns:
        DataFrame với các cột tín hiệu đã được thêm vào
    """
    # 1. Tenkan-sen cắt Kijun-sen
    #ticker_df['tk_cross_up'] = \
                            #    ((0 < ticker_df['tenkan_sen'].shift(1)) & \
                            #     (ticker_df['tenkan_sen'].shift(1) <= ticker_df['kijun_sen'].shift(1)) & \
                            #     (ticker_df['tenkan_sen'] > ticker_df['kijun_sen'] ) & \
                            #     (ticker_df['kijun_sen'] > 0)) | \
    ticker_df['tk_cross_up'] =  ((0 < ticker_df['tenkan_sen'].shift(1)) & \
                                (ticker_df['tenkan_sen'].shift(1) < ticker_df['kijun_sen'].shift(1)) & \
                                (ticker_df['tenkan_sen'] >= ticker_df['kijun_sen'] ) & \
                                (ticker_df['kijun_sen'] > 0))

    ticker_df['tk_cross_down'] =((ticker_df['tenkan_sen'].shift(1) >= ticker_df['kijun_sen'].shift(1) ) & \
                                (ticker_df['kijun_sen'].shift(1)> 0) & \
                                (0 < ticker_df['tenkan_sen']) & \
                                (ticker_df['tenkan_sen'] < ticker_df['kijun_sen']))
                                # ((ticker_df['tenkan_sen'].shift(1) > ticker_df['kijun_sen'].shift(1) ) & \
                                # (ticker_df['kijun_sen'].shift(1)> 0) & \
                                # (0 < ticker_df['tenkan_sen']) & \
                                # (ticker_df['tenkan_sen'] <= ticker_df['kijun_sen']))
    # 2. Chikou Span cắt Giá
        # Chikou Span là giá Close được dịch về quá khứ, nên ta so sánh nó trực tiếp với giá Close
    ticker_df['chikou_cross_up'] = (0 < ticker_df['chikou_span'].shift(1)) & \
                                    (ticker_df['chikou_span'].shift(1) < ticker_df['Close'].shift(1)) & \
                                    (ticker_df['chikou_span'] > 0) & (ticker_df['chikou_span'] >= ticker_df['Close'])

    ticker_df['chikou_cross_down'] = (ticker_df['chikou_span'].shift(1) >= ticker_df['Close'].shift(1)) & (ticker_df['chikou_span'].shift(1) > 0) & \
                                        (ticker_df['chikou_span'] > 0) & (ticker_df['chikou_span'] < ticker_df['Close'])

    # 3. Giá cắt Mây Kumo
    # Xác định cạnh trên và cạnh dưới của Mây
    filtered_df_loc = ticker_df.loc[(ticker_df['senkou_span_a'] > 0) & (ticker_df['senkou_span_b'] > 0)]
    ticker_df['kumo_top'] = filtered_df_loc[['senkou_span_a', 'senkou_span_b']].max(axis=1)
    ticker_df['kumo_bottom'] = filtered_df_loc[['senkou_span_a', 'senkou_span_b']].min(axis=1)
    # Breakout: Giá cắt lên trên Kumo
    ticker_df['price_breakout_kumo'] = (
        (ticker_df['Close'].shift(1) <= ticker_df['kumo_top'].shift(1)) &
        (ticker_df['Close'] > ticker_df['kumo_top'])
    )

    # Breakdown: Giá cắt xuống dưới Kumo
    ticker_df['price_breakdown_kumo'] = (
        (ticker_df['Close'].shift(1) >= ticker_df['kumo_bottom'].shift(1)) &
        (ticker_df['Close'] < ticker_df['kumo_bottom'])
    )

    return ticker_df


def find_triple_signal(ticker_df, ticker_symbol, signal_type='golden', only_two_signals=False):
    """
    Tìm tín hiệu tam hợp (Golden hoặc Death Ichimoku).

    Golden: TK cross up -> Chikou cross up -> Price breakout Kumo
    Death: TK cross down -> Chikou cross down -> Price breakdown Kumo

    Args:
        ticker_df: DataFrame đã có các cột tín hiệu
        ticker_symbol: Mã cổ phiếu
        signal_type: 'golden' hoặc 'death'

    Returns:
        Dict chứa thông tin tín hiệu nếu tìm thấy, None nếu không
    """
    if signal_type == 'golden':
        signal_1 = 'tk_cross_up'
        signal_2 = 'chikou_cross_up'
        signal_3 = 'price_breakout_kumo'
        opposite_1 = 'tk_cross_down'
        opposite_2 = 'chikou_cross_down'
        opposite_3 = 'price_breakdown_kumo'
    elif signal_type == 'golden2':
        signal_1 = 'chikou_cross_up'
        signal_2 = 'tk_cross_up'
        signal_3 = 'price_breakout_kumo'
        opposite_1 = 'chikou_cross_down'
        opposite_2 = 'tk_cross_down'
        opposite_3 = 'price_breakdown_kumo'
    elif signal_type == 'death':
        signal_1 = 'tk_cross_down'
        signal_2 = 'chikou_cross_down'
        signal_3 = 'price_breakdown_kumo'
        opposite_1 = 'tk_cross_up'
        opposite_2 = 'chikou_cross_up'
        opposite_3 = 'price_breakout_kumo'
    elif signal_type == 'death2':
        signal_1 = 'chikou_cross_down'
        signal_2 = 'tk_cross_down'
        signal_3 = 'price_breakdown_kumo'
        opposite_1 = 'chikou_cross_up'
        opposite_2 = 'tk_cross_up'
        opposite_3 = 'price_breakout_kumo'
    else:
        raise ValueError("signal_type must be 'golden', 'golden2', 'death', or 'death2'")

    # Tìm tín hiệu đầu tiên (TK cross)
    signal_1_df = ticker_df[ticker_df[signal_1]]
    if signal_1_df.empty:
        return None

    # Lấy ngày mới nhất của tín hiệu 1
    signal_1_date = signal_1_df['Date'].max()

    # Lọc dữ liệu sau signal 1
    after_signal_1 = ticker_df[ticker_df['Date'] >= signal_1_date]

    # Kiểm tra không có tín hiệu ngược lại của signal 1
    if not after_signal_1[after_signal_1[opposite_1]].empty:
        return None

    # Tìm tín hiệu thứ 2 (Chikou cross)
    signal_2_df = after_signal_1[after_signal_1[signal_2]]
    if signal_2_df.empty:
        return None

    signal_2_date = signal_2_df['Date'].max()

    # Lọc dữ liệu sau signal 2
    after_signal_2 = after_signal_1[after_signal_1['Date'] >= signal_2_date]

    # Kiểm tra không có tín hiệu ngược lại của signal 2
    if not after_signal_2[after_signal_2[opposite_2]].empty:
        return None

    if only_two_signals:
        # Chỉ kiểm tra 2 tín hiệu
        return {
            'Ticker': ticker_symbol,
            signal_1: signal_1_date.date(),
            signal_2: signal_2_date.date(),
            signal_3: None
        }

    # Tìm tín hiệu thứ 3 (Price breakout/breakdown)
    signal_3_df = after_signal_2[after_signal_2[signal_3]]
    if signal_3_df.empty:
        return None

    signal_3_date = signal_3_df['Date'].min()

    # Lọc dữ liệu sau signal 3
    after_signal_3 = after_signal_2[after_signal_2['Date'] >= signal_3_date]

    # Kiểm tra không có tín hiệu ngược lại của signal 3
    if not after_signal_3[after_signal_3[opposite_3]].empty:
        return None

    # Tìm thấy tín hiệu tam hợp hoàn chỉnh
    return {
        'Ticker': ticker_symbol,
        signal_1: signal_1_date.date(),
        signal_2: signal_2_date.date(),
        signal_3: signal_3_date.date()
    }


def collect_signals(ticker_df, ticker_symbol):
    """
    Thu thập tất cả các tín hiệu đơn lẻ từ một ticker.

    Args:
        ticker_df: DataFrame đã có các cột tín hiệu
        ticker_symbol: Mã cổ phiếu

    Returns:
        List các dict chứa thông tin tín hiệu
    """
    signals = []
    signal_columns = {
        'tk_cross_up': TK_CROSS_UP,
        'tk_cross_down': TK_CROSS_DOWN,
        'chikou_cross_up': CHIKOU_CROSS_UP,
        'chikou_cross_down': CHIKOU_CROSS_DOWN,
        'price_breakout_kumo': PRICE_BREAKOUT_KUMO,
        'price_breakdown_kumo': PRICE_BREAKDOWN_KUMO
    }

    # Lọc các dòng có ít nhất một tín hiệu
    has_signal = ticker_df[list(signal_columns.keys())].any(axis=1)
    signals_df = ticker_df[has_signal]

    # Thu thập tín hiệu
    for _, row in signals_df.iterrows():
        for col_name, signal_code in signal_columns.items():
            if row[col_name]:
                signals.append({
                    'Date': row['Date'],
                    'Ticker': ticker_symbol,
                    'Signal': signal_code
                })

    return signals


def is_good_ticker(df: pd.DataFrame, **kwargs) -> bool:
    """
    Lọc ticker dựa trên các tham số về khối lượng và giá trị giao dịch.

    Args:
        df: DataFrame của một ticker
        trading_value_ma20: Ngưỡng giá trị giao dịch trung bình 20 phiên (nếu có)
        volume_ma20: Ngưỡng khối lượng giao dịch trung bình 20 phiên (nếu có)

    Returns:
        bool: True nếu ticker thoả mãn, False nếu không
    """
    ticker_df = df.copy()
    ticker_df['trading_value'] = ticker_df['Volume'] * ticker_df['Close']
    if 'trading_value_ma20' in kwargs:
        trading_value_ma20_threshold = kwargs['trading_value_ma20']
        ticker_df['trading_value_ma20'] = ticker_df['trading_value'].rolling(window=20).mean()
        # Lọc mã có tổng tiền giao dịch trung bình 20 phiên lớn hơn 10 tỷ
        if ticker_df[ticker_df['trading_value_ma20'] >= trading_value_ma20_threshold].empty:
            return False

    if 'volume_ma20' in kwargs:
        volume_ma20_threshold = kwargs['volume_ma20']
        ticker_df['volume_ma20'] = ticker_df['Volume'].rolling(window=20).mean()
        # Lọc mã có khối lượng giao dịch trung bình 20 phiên lớn hơn 50,000 cổ phiếu
        if ticker_df[ticker_df['volume_ma20'] > volume_ma20_threshold].empty:
            return False

    return True

def find_ichimoku_signals(df: pd.DataFrame):
    """
    Tìm tín hiệu Ichimoku - Phiên bản đã tối ưu.

    Args:
        df: DataFrame chứa dữ liệu OHLCV của toàn bộ thị trường

    Returns:
        Tuple gồm 3 DataFrame:
        - all_signals: Tất cả tín hiệu đơn lẻ
        - golden_signals: Tín hiệu Golden Ichimoku (tam hợp tăng)
        - death_signals: Tín hiệu Death Ichimoku (tam hợp giảm)
    """
    # Sắp xếp dữ liệu theo Ticker và Date
    df = df.sort_values(by=['Ticker', 'Date']).copy()

    all_signals = []
    golden_signals = []
    death_signals = []
    silver_signals = []

    # Xử lý từng ticker
    grouped = df.groupby('Ticker')
    for ticker_symbol, ticker_df in tqdm(grouped, desc="Đang quét các mã"):
        # Bỏ qua ticker có ít dữ liệu
        if len(ticker_df) < 60:
            continue

        # Tính toán Ichimoku indicators
        ticker_df = ticker_df.copy()
        if not is_good_ticker(ticker_df, trading_value_ma20=10_000_000, volume_ma20=50_000):
            continue

        ticker_df.ta.atr(length=20, append=True)
        atr = ticker_df['ATRr_20'].copy()
        atr.dropna(inplace=True)
        atr_max = 0
        atr_min = 0
        atr_current = 0
        atr_percent = 0
        if not atr.empty:
            atr_max = atr.max()
            atr_min = atr.min()
            atr_current = atr.tail(1)
            atr_current = atr_current.values[0]
            atr_percent = (atr_current - atr_min) / (atr_max - atr_min) * 100 if (atr_max - atr_min) != 0 else 0

        ticker_df['volume_ma20'] = ticker_df['Volume'].rolling(window=20).mean()
        current_volume_ma20 = ticker_df.tail(1)['volume_ma20'].values[0]
        current_volume = ticker_df.tail(1)['Volume'].values[0]

        additional_info = {
            'volume_ratio': current_volume / current_volume_ma20 if current_volume_ma20 > 0 else 0,
            'ATR': f"{atr_current:6.2f}  ({atr_percent:6.2f}%) ({atr_min:6.2f} --> {atr_max:6.2f})"
        }

        # Tính toán Ichimoku
        ticker_df.ta.ichimoku(append=True)

        # Đổi tên cột cho dễ đọc
        ticker_df.rename(columns={
            "ITS_9": 'tenkan_sen',
            "IKS_26": 'kijun_sen',
            "ISA_9": 'senkou_span_a',
            "ISB_26": 'senkou_span_b',
            "ICS_26": 'chikou_span'
        }, inplace=True)

        # Loại bỏ các dòng NaN
        if ticker_df.dropna(subset=['tenkan_sen', 'kijun_sen', 'senkou_span_a',
                                  'senkou_span_b', 'chikou_span'], inplace=False).empty:
            continue
        # Bỏ các dòng đầu tiên có giá trị NaN do quá trình tính toán
        ticker_df.fillna(0, inplace=True)

        # Tính toán các tín hiệu crossover
        ticker_df = calculate_ichimoku_signals(ticker_df)
        try:
            if (os.environ.get("DEBUG", None) == "1"):
                ticker_df.to_csv(f"{ticker_symbol}_ichimoku_signals.csv", index=False, mode='wb', encoding='utf-8')
        except:
            pass

        # Thu thập tín hiệu đơn lẻ
        all_signals.extend(collect_signals(ticker_df, ticker_symbol))

        # Tìm tín hiệu Golden Ichimoku (tam hợp tăng)
        found_golden = False
        golden = find_triple_signal(ticker_df, ticker_symbol, signal_type='golden')
        if golden:
            golden.update(additional_info)
            golden_signals.append(golden)
            found_golden = True

        golden = find_triple_signal(ticker_df, ticker_symbol, signal_type='golden2')
        if golden:
            golden.update(additional_info)
            golden_signals.append(golden)
            found_golden = True

        # Tìm tín hiệu Death Ichimoku (tam hợp giảm)
        death = find_triple_signal(ticker_df, ticker_symbol, signal_type='death')
        if death:
            death.update(additional_info)
            death_signals.append(death)

        death = find_triple_signal(ticker_df, ticker_symbol, signal_type='death2')
        if death:
            death.update(additional_info)
            death_signals.append(death)

        # tìm các mã thoả mãn hai tín hiệu
        if not found_golden:
            silver = find_triple_signal(ticker_df, ticker_symbol, signal_type='golden', only_two_signals=True)
            if silver:
                silver.update(additional_info)
                silver_signals.append(silver)

            silver = find_triple_signal(ticker_df, ticker_symbol, signal_type='golden2', only_two_signals=True)
            if silver:
                silver.update(additional_info)
                silver_signals.append(silver)

    return (
        pd.DataFrame(all_signals),
        pd.DataFrame(golden_signals),
        pd.DataFrame(death_signals),
        pd.DataFrame(silver_signals)
    )


def main():
    """Hàm chính thực thi toàn bộ quy trình."""
    csv_file_path = 'data_ohlcv_eod.csv'

    print(f"--- Đang đọc dữ liệu từ file '{csv_file_path}' ---")
    if not os.path.exists(csv_file_path):
        print(f"\n[LỖI] Không tìm thấy file '{csv_file_path}'. Vui lòng đặt file dữ liệu vào cùng thư mục.")
        return

    try:
        # Đọc file CSV, chỉ định các cột cần thiết và chuyển đổi kiểu dữ liệu cho cột Date
        df = pd.read_csv(
            csv_file_path,
            usecols=['Ticker', 'Date', 'Open', 'High', 'Low', 'Close'],
            parse_dates=['Date']
        )
        print(f"-> Đọc thành công {len(df)} dòng dữ liệu.")
    except Exception as e:
        print(f"\n[LỖI] Không thể đọc file CSV. Vui lòng kiểm tra lại định dạng file. Lỗi chi tiết: {e}")
        return

    # Chạy hàm tìm kiếm tín hiệu
    found_signals_df, golden_df, death_df = find_ichimoku_signals(df)
    found_signals_df['Signal'] = found_signals_df['Signal'].apply(signal_type_to_str)

    # --- IN KẾT QUẢ ---
    print("\n\n" + "="*80)
    print("                      TỔNG HỢP CÁC TÍN HIỆU ICHIMOKU ĐƯỢC TÌM THẤY")
    print("="*80)

    if found_signals_df.empty:
        print("Không tìm thấy tín hiệu nào.")
    else:
        # Sắp xếp kết quả theo ngày mới nhất trước để dễ theo dõi
        found_signals_df.sort_values(by='Date', ascending=False, inplace=True)

        # Sử dụng các phương thức của pandas để hiển thị bảng đẹp hơn
        pd.set_option('display.max_rows', 500)
        pd.set_option('display.width', 1000)

        # Chỉ hiển thị 100 tín hiệu gần nhất để tránh làm ngập màn hình
        print(found_signals_df.head(100).to_string(index=False))
        print("\n" + f"(Hiển thị 100 trong tổng số {len(found_signals_df)} tín hiệu được tìm thấy)")
        print("="*80 + "\n")
        print("Golden Ichimoku Signals:")
        if golden_df.empty:
            print("No Golden Ichimoku signal found.")
        else:
            golden_df.sort_values(by='Ticker', ascending=True, inplace=True)
            print(golden_df.head(100).to_string(index=False))
            print("\n" + f"(Show 100 of the total {len(golden_df)} Golden Ichimoku signals found)")
        print("="*80 + "\n")
        print("Death Ichimoku Signals:")
        if death_df.empty:
            print("No Death Ichimoku signal found.")
        else:
            death_df.sort_values(by='Ticker', ascending=True, inplace=True)
            print(death_df.head(100).to_string(index=False))
            print("\n" + f"(Show 100 of the total {len(death_df)} Death Ichimoku signals found)")


if __name__ == "__main__":
    main()

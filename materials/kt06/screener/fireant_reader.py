import os
import ctypes
from io import BytesIO
import pandas as pd

DATABASE_EOD=1
DATABASE_INTRADAY=2


class STOCK_DATA_HEADER(ctypes.LittleEndianStructure):
    _pack_ = 1
    _fields_ = [
        ("count", ctypes.c_uint),
        ("padding", ctypes.c_ubyte * (0x20 - 4))
    ]

class OhlcvPrice(ctypes.LittleEndianStructure):
    _pack_ = 1
    _fields_ = [
        ('datenum', ctypes.c_uint32),
        ('timenum', ctypes.c_uint32),
        ('Open', ctypes.c_float),
        ('High', ctypes.c_float),
        ('Low', ctypes.c_float),
        ('Close', ctypes.c_float),
        ('Volume', ctypes.c_float),
        ('MarketCap', ctypes.c_float),
    ]


def structure_to_dataframe(structure):
    field_names = [field_name for field_name, _ in structure._fields_]
    return pd.DataFrame(columns=field_names)


def structure_to_tuple(structure):
    fields = [(field, getattr(structure, field)) for field, _ in structure._fields_]
    return tuple(value for _, value in fields)


def read_data(file_path):
    df = structure_to_dataframe(OhlcvPrice)
    if not os.path.exists(file_path):
        return df

    try:
        with BytesIO() as memory_file:
            memory_file_size = len(memory_file.getvalue())

            with open(file_path, "rb") as f:
                memory_file.seek(0)
                memory_file.write(f.read())
                memory_file.seek(0)
                memory_file_size = len(memory_file.getvalue())
                memory_file.seek(0)

            if memory_file_size == 0:
                return df

            header = STOCK_DATA_HEADER()
            n = memory_file.readinto(header)
            if n != ctypes.sizeof(STOCK_DATA_HEADER):
                    return df
            for _ in range(header.count):
                ohlcv = OhlcvPrice()
                n = memory_file.readinto(ohlcv)
                if n != ctypes.sizeof(OhlcvPrice):
                    return df
                if df.empty:
                    df = pd.DataFrame([structure_to_tuple(ohlcv)], columns=df.columns)
                else:
                    df = pd.concat([df, pd.DataFrame([structure_to_tuple(ohlcv)], columns=df.columns)], ignore_index=True)
            memory_file.close()
    except Exception as e:
        print (e)
    return df


def find_data_file(ticker, fireant_base_path, database_type):
    if not os.path.exists(fireant_base_path):
        return None
    if not os.path.exists(os.path.join(fireant_base_path, "Amibroker")):
        return None
    if database_type == DATABASE_EOD:
        database_path = os.path.join(fireant_base_path, "Amibroker", "EOD")
    elif database_type == DATABASE_INTRADAY:
        database_path = os.path.join(fireant_base_path, "Amibroker", "Intraday")
    else:
        return None

    for (dirpath, _, filenames) in os.walk(database_path):
        if (f'{ticker}.DAT' in filenames) or (f'{ticker}.dat' in filenames):
            return os.path.join(dirpath, f'{ticker}.dat')
    return None


def main():
    fireant_db_path = os.environ.get("FIREANT_DB_PATH", None)
    data_file = find_data_file("NKG", fireant_db_path, DATABASE_EOD)
    df = read_data(data_file)
    print (df)


if __name__=="__main__":
    main()

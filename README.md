# ptkt — screener KT06 + phân tích pha KT07

Hệ thống biến hai phương pháp đang ở dạng tài liệu trong `materials/` thành một thứ chạy được: quét toàn thị trường chứng khoán VN theo **KT06** (Ichimoku), phân tích pha theo **KT07** (Volume Profile, Wyckoff, VSA), rồi phát ra khuyến nghị kèm **tỷ lệ % NAV**, **stop-loss theo cấu trúc** và **vùng chốt lời**. Giao diện cuối là một bot Telegram chạy 24/7; CLI là đường kiểm chứng và vận hành.

> ⚠️ **Trạng thái: đang xây dựng.** Hôm nay chỉ **tầng dữ liệu** chạy được. Chưa có tín hiệu, chưa có khuyến nghị, chưa có bot. Xem [§7 Cái gì đã chạy, cái gì chưa](#7-cái-gì-đã-chạy-cái-gì-chưa) trước khi kỳ vọng điều gì.

Tài liệu này hướng dẫn **từ đầu**: dựng môi trường → dựng database → nạp dữ liệu → kiểm chứng.

---

## 0. Tóm tắt nhanh

Nếu bạn đã có PostgreSQL 17 và chỉ muốn chạy (⛔ không cần TimescaleDB):

```bash
python -m venv .venv && .venv/Scripts/activate      # Windows
pip install -e ".[dev]"
cp .env.example .env                                 # rồi điền DATABASE_URL và NAV_VND

ptkt config                      # xem cấu hình đã nhận được gì, thiếu gì
ptkt init-db                     # dựng schema (DB trắng thì BẮT BUỘC bước này)
ptkt migrate                     # XEM các câu SQL (chưa chạy gì)
ptkt migrate --apply             # chạy thật — BẮT BUỘC làm trước khi nạp dữ liệu
ptkt db-status                   # còn bao nhiêu lịch sử trong DB
ptkt ingest vn                   # nạp 2 phiên gần nhất
ptkt backfill vn                 # nạp toàn bộ lịch sử CafeF (~1.270 phiên)
ptkt resample-weekly vn          # dựng nến tuần 1W từ nến ngày đã lưu
```

❗Thứ tự ở trên là quan trọng, không phải tuỳ ý:

- ⭐ **`init-db` là thứ **duy nhất** tạo được bảng `ohlcv`.** Ba file migration ⛔ không tạo nó: `001` và `002` chỉ **sửa** một bảng đã có, còn `003` tạo 9 bảng phụ trợ nhưng ⛔ không có `ohlcv`. ⇒ Trên một DB trắng, bỏ bước này thì ⛔ không có gì chạy được.
- **`migrate --apply` cũng tự chạy `init-db` trước**, nên nếu bạn chạy nó thì ⛔ không cần gọi `init-db` riêng. Lệnh `init-db` tồn tại để bạn **xem** trạng thái schema mà ⛔ chưa chạm vào migration nào.
- `migrate --apply` phải xong **trước** `ingest`/`backfill`. Lý do ở [§3c](#3c-❗retention-policy-300-ngày).

- ⭐ **`resample-weekly` phải chạy lại sau mỗi `ingest`/`backfill`.** KT06 lọc trên khung tuần và vào lệnh trên khung ngày, nên cả hai phải tồn tại. ⛔ Cố ý **không** gắn tự động vào `ingest` — lý do ở [`docs/rollout-plan.md`](docs/rollout-plan.md) Phase 2.

⛔ **Chưa có PostgreSQL?** Dùng Docker: `make image` → `make up` → `make init`. Xem [§3b](#3b-nếu-muốn-dựng-mới-bằng-docker). ⚠️ Đường Docker **chưa từng được chạy lần nào** ([§7](#7-cái-gì-đã-chạy-cái-gì-chưa)).

---

## 1. Yêu cầu

| Thứ | Phiên bản | Ghi chú |
|---|---|---|
| Python | **3.11** | 🔬 Đã kiểm trên 3.11.9. ⛔ Không dùng 3.14: các package dữ liệu chưa chắc có wheel. `pyproject.toml` giới hạn `>=3.11,<3.13` |
| PostgreSQL | **17** | ⭐ **TimescaleDB ⛔ không còn bắt buộc** (từ 2026-12-15): `ohlcv` dùng declarative **LIST partition** theo `interval`, ⛔ không phải hypertable. `deploy/` dùng `postgres:17-alpine`. Trỏ vào một DB cũ **có** TimescaleDB vẫn chạy — hàng rào retention được giữ lại |
| Mạng ra ngoài | | Để tải zip từ `cafef1.mediacdn.vn`. ⛔ Không cần API key, ⛔ không cần đăng nhập |
| Docker Compose | **v2** | Chỉ khi dùng `deploy/`. ⛔ **Không** dùng `docker-compose` v1 của distro: nó ⛔ không có `depends_on.condition` và `profiles`. Kiểm bằng `docker compose version` |
| VPS (khi deploy) | 2 vCPU / **4 GB** / 40–80 GB | ⭐ Hạ từ 8 GB xuống 4 GB ngày 2026-12-15. Định cỡ đầy đủ: [`docs/server-sizing.md`](docs/server-sizing.md) · ⚠️ giá thật và dự toán: [§10](docs/server-sizing.md#10-chi-phí-thật--dự-toán-tại-một-nhà-cung-cấp-cụ-thể) (~605.000 đ/tháng cả Claude API) |

⛔ **Không cần `vnstock`.** PyPI đã xoá hẳn package đó (🔬 đo 2026-12-07) và hệ này dùng CafeF thay thế. Nếu bạn thấy tài liệu cũ nào nhắc `vnstock`, nó đã lạc hậu.

---

## 2. Dựng môi trường

```bash
cd d:/projects/ptkt

# 1. Virtualenv bằng đúng Python 3.11
C:/Python311/python.exe -m venv .venv
.venv/Scripts/activate              # Windows; Linux/macOS: source .venv/bin/activate

# 2. Cài package ở chế độ editable, kèm nhóm dev (pytest, ruff)
pip install -e ".[dev]"

# 3. Kiểm tra
ptkt --version                      # -> ptkt 0.1.0
pytest -q                           # -> 168 passed
ruff check .                         # -> All checks passed!
```

Nếu `ptkt` không có trong PATH, mọi lệnh dưới đây đều chạy được bằng `python -m ptkt.cli <lệnh>`.

### File `.env`

```bash
cp .env.example .env
```

`.env.example` là **nơi công bố mọi key**, mỗi key có comment giải thích nó từ đâu ra. ⛔ Không commit `.env` (đã bị `.gitignore` loại).

Hai key **bắt buộc, không có giá trị mặc định** để chạy tầng dữ liệu:

```conf
DATABASE_URL=postgresql+psycopg://postgres:<mật-khẩu>@localhost:5432/stockdata
NAV_VND=                 # tổng vốn, tính bằng VND — cần cho sizing ở Phase 5
```

⛔ Hệ thống **không bao giờ tự bày ra** giá trị mặc định cho những key này. Thiếu thì nó dừng và chỉ vào `.env.example` — vì một hệ tính khối lượng mua mà đoán sai số vốn thì tệ hơn là không chạy.

Xem mình đã cấu hình được gì:

```bash
ptkt config
```

Lệnh này in **tên** biến môi trường, ⛔ **không in giá trị**, nên dán nó vào một bug report là an toàn. Nó cũng có bảng "Readiness" nói rõ từng năng lực còn thiếu key nào.

---

## 3. Database

### 3a. Nếu bạn đã có PostgreSQL đang chạy

Chỉ cần trỏ `DATABASE_URL` vào đó. **PostgreSQL 17 thuần là đủ** — ⛔ không cần TimescaleDB. Nếu nó là DB của project cũ `materials/stock-screener`, hãy đọc kỹ [§3c](#3c-❗retention-policy-300-ngày) — có một thứ đang xoá dữ liệu của bạn.

⚠️ **Một DB cũ đã có bảng `ohlcv` phẳng thì `ptkt init-db` sẽ dừng** chứ ⛔ không tự chuyển: PostgreSQL ⛔ không có `ALTER TABLE … PARTITION BY`. Đường xử lý: [`docs/deployment.md`](docs/deployment.md) §3.

### 3b. Nếu muốn dựng mới bằng Docker

Dùng `deploy/docker-compose.yml`. ⚠️ **Nó chưa từng được chạy** — xem [§7](#7-cái-gì-đã-chạy-cái-gì-chưa).

Điền bốn key vào `.env` trước. ⭐ Chúng phải **khớp nhau**, và trong Docker host là **`db`** (tên service), ⛔ **không** phải `localhost`:

```conf
POSTGRES_USER=...
POSTGRES_PASSWORD=...
POSTGRES_DB=...
DATABASE_URL=postgresql+psycopg://<POSTGRES_USER>:<POSTGRES_PASSWORD>@db:5432/<POSTGRES_DB>
```

```bash
make image     # build image ptkt, và tự kiểm 3 file migration .sql đã vào bản install
make up        # PostgreSQL 17 thuần, đợi tới khi healthcheck xanh
make init      # dựng schema + hai partition ohlcv_1d / ohlcv_1w
```

⭐ `make up` ⛔ **không** publish 5432 ra ngoài — database chỉ tới được từ trong network của compose. Cần kết nối từ máy khác (backfill FireAnt) thì đi SSH tunnel: [`docs/deployment.md`](docs/deployment.md) §3.

Thứ tự đầy đủ kèm tiêu chí từng bước, và cách gỡ khi healthcheck ⛔ không xanh: [`docs/deployment.md`](docs/deployment.md) §2. Mua server nào và tune PostgreSQL thế nào: [`docs/server-sizing.md`](docs/server-sizing.md).

<details>
<summary>Nếu bạn đã có PostgreSQL riêng, ⛔ không qua Docker</summary>

Trỏ `DATABASE_URL` vào nó rồi dựng schema trực tiếp:

```bash
ptkt init-db
```
</details>

```
Schema
┌────────────────────────┬────────────────────────┐
│ tables present         │ 2: ohlcv, symbol_meta  │
│ ohlcv partitions       │ 2: ohlcv_1d, ohlcv_1w  │
│ retention policies     │ none                   │
└────────────────────────┴────────────────────────┘
Schema is ready. Next: `ptkt migrate --apply`.
```

Lệnh này an toàn khi chạy lại nhiều lần: nó ⛔ không `DROP`, ⛔ không ghi đè dòng nào, và ⛔ không gắn retention policy (còn tháo ra nếu gặp).

⭐ **`ohlcv` được LIST partition theo `interval`**, nên nến ngày nằm vật lý ở `ohlcv_1d` và nến tuần ở `ohlcv_1w`, trong khi truy vấn vẫn viết trên một bảng `ohlcv` duy nhất.

❗**⛔ Không có DEFAULT partition, cố ý.** Ghi một `interval` ngoài `'1D'`/`'1W'` sẽ **fail ồn ào** với `no partition of relation "ohlcv" found for row`. Đó là điều mong muốn: một lỗi chính tả (`'1d'` viết thường) phải nổ, ⛔ không được âm thầm tạo ra một lớp nến thứ ba.

❗Nếu `init-db` gặp một bảng `ohlcv` **phẳng** có sẵn, nó **dừng kèm hướng dẫn** chứ ⛔ không để lại một DB nửa vời — PostgreSQL ⛔ không có `ALTER TABLE … PARTITION BY`. Đường xử lý ở [`docs/deployment.md`](docs/deployment.md) §3.

### 3c. ❗Retention policy 300 ngày

Đây là phần quan trọng nhất của mục này.

Project cũ của bạn gắn `add_retention_policy(..., INTERVAL '300 days')` lên **cả** bảng `ohlcv` và `signal` (✅ `materials/stock-screener/app/src/models/timescaledb/ohlcv.py:76` và `.../signal.py:62`). Comment trong biến thể QuestDB ghi rõ "tối ưu cho 300 ngày", nên đó là **cố ý**, không phải tai nạn.

Hệ quả: **300 ngày lịch ≈ 205 phiên** — thấp hơn ngưỡng 250 nến mà gate KT07 của hệ này đòi, và loại trừ hoàn toàn việc backtest nhiều năm. Nếu policy đó còn hoạt động, nó sẽ xoá lịch sử **nhanh bằng tốc độ bạn nạp vào**.

Vì vậy:

```bash
ptkt migrate                 # XEM 3 file SQL, chưa chạy gì cả
ptkt migrate --apply         # chạy thật
```

`ptkt migrate` **mặc định là dry-run**: nó in nguyên văn SQL rồi dừng. Những câu lệnh này sửa bảng có thể đang chứa lịch sử giá của bạn, nên xem trước là mặc định chứ không phải tuỳ chọn.

| Bước | Việc | Vì sao theo thứ tự này |
|---|---|---|
| `init_db()` (tự chạy) | Tạo `ohlcv` (partitioned) + `ohlcv_1d`/`ohlcv_1w`, `symbol_meta` | ⭐ Thứ **duy nhất** tạo được `ohlcv`. Ba file dưới ⛔ không tạo nó |
| `001_drop_retention.sql` | ⭐ **LEGACY-ONLY** — `remove_retention_policy` cho `ohlcv` + `signal` | ⭐ **Phải chạy trước hai file kia.** Trên DB sạch là no-op; chỉ có việc làm khi trỏ vào DB của project cũ |
| `002_add_market_interval.sql` | ⭐ **LEGACY-ONLY** — thêm cột `market`, `interval`; đổi PK thành `(market, symbol, interval, ts)` | Trên DB sạch là no-op: `init_db` đã tạo đúng PK ngay từ đầu. Chỉ cần cho DB cũ, nơi khoá `(symbol, ts)` ⛔ không giữ được đồng thời nến ngày và nến tuần |
| `003_new_tables.sql` | 9 bảng mới (`symbol_meta`, `qmv_bar`, `signal`, `recommendation`, `pushed_signal`, `bot_user`, `llm_call`, `run_log`, `orderflow_bar`) | Dựng trên schema đã đổi xong |

⭐ **`001` và `002` là migration cho DB của project cũ**, và từ 2026-12-15 chúng được đánh dấu **LEGACY-ONLY** ngay trong header của chính hai file đó. Trên một DB mới chúng ⛔ không có việc gì làm, và "không có việc gì làm" ⛔ không được là lỗi — nên cả hai được bọc bởi một kiểm tra `to_regclass` và trở thành no-op. ⛔ **Không xoá chúng**: chúng rẻ, đã có test, và là đường duy nhất gỡ retention policy 300 ngày nếu ai đó trỏ `DATABASE_URL` vào DB cũ. ❗Trước khi có hàng rào đó, `001` **lỗi ngay câu lệnh đầu tiên** trên mọi bản cài mới (`remove_retention_policy` nhận một `REGCLASS`, nên gọi tên một bảng không tồn tại là lỗi `42P01` bất kể `if_exists`), và `apply_migrations` dừng lại trước cả `002` và `003`.

⚠️ Nếu DB cũ của bạn **có chunk đã nén** thì `002` sẽ **dừng với một thông điệp hướng dẫn** chứ ⛔ không đổi PK: TimescaleDB ⛔ không cho thay khoá chính khi còn chunk nén. Giải nén trước rồi chạy lại:

```sql
SELECT decompress_chunk(c, true) FROM show_chunks('ohlcv') c;
```

⛔ **Không file nào `DROP TABLE`, `DELETE` hay `TRUNCATE`** — có test ghim lại điều đó (`tests/test_db.py`). `ptkt migrate --apply` còn tự **đếm số dòng `ohlcv` trước và sau**: nó báo lỗi nếu con số thay đổi, **và cũng báo lỗi nếu bảng biến mất**. ⛔ Nó không in "thành công" khi không đếm được — một phép kiểm không chạy được ⛔ không phải là một phép kiểm đã pass.

### 3d. Đo thiệt hại

```bash
ptkt db-status
```

```
No retention policy attached.

Stored history (vn, 1D)
┌────────────────────────────┬─────────────────────────┐
│ symbols                    │                   1,269 │
│ oldest bar                 │ 2022-01-13 00:00:00+07  │
│ newest bar                 │ 2026-12-08 00:00:00+07  │
│ total bars                 │               1,480,000 │
│ symbols with >= 250 bars   │                   1,150 │
└────────────────────────────┴─────────────────────────┘
```

❗**Nếu `oldest bar` chỉ cách hôm nay khoảng 300 ngày**, retention policy đã xoá lịch sử sâu của bạn từ trước. Không cứu lại được từ DB — phải backfill lại từ CafeF ([§5](#5-nạp-lịch-sử-backfill)).

---

## 4. Nạp dữ liệu hằng ngày

### Hiểu nguồn trước khi dùng

CafeF phát hành **một file zip cho mỗi phiên, chứa toàn bộ thị trường**:

```
https://cafef1.mediacdn.vn/data/ami_data/<YYYYMMDD>/CafeF.SolieuGD.<DDMMYYYY>.zip
```

🔬 Đo 2026-12-09, phiên 2026-12-08: 15.420 byte, 3 file CSV (`CafeF.HSX.*`, `CafeF.HNX.*`, `CafeF.UPCOM.*`), tổng **1.269 mã trong một request**.

Ba điều cần biết:

1. **Nguồn theo phiên, ⛔ không theo mã.** Nên `ingest` lặp theo **ngày**. Bạn ⛔ không cần đưa danh sách mã, và nạp một phiên là nạp cả thị trường.
2. **Giá tính bằng nghìn đồng.** `AAA` đóng cửa `6.14` nghĩa là **6.140 VND**. Hệ lưu **đúng đơn vị nguồn** (`PRICE_UNIT=KVND`) và chỉ nhân 1000 tại chỗ dùng, để con số trong DB luôn khớp con số CafeF công bố. Lệch 1000 lần sẽ bị `ptkt ingest` chặn ngay tại lúc nạp.
3. **404 nghĩa là "không có phiên", ⛔ không phải lỗi.** Cuối tuần và ngày lễ đều trả 404 (🔬 đã kiểm: 2026-12-05 là thứ Bảy → 404). Ngược lại 500 hay timeout **thì có** báo lỗi, vì "không biết" ⛔ không được ghi thành "không có giao dịch".

### Thử nguồn mà ⛔ không chạm DB

```bash
ptkt probe-source "2026-12-08,2026-12-05"
```

```
┌────────────┬────────────┬──────┬─────────────────────────────┬──────────────┐
│ Session    │ Present    │ Rows │ Exchanges                   │ Median close │
├────────────┼────────────┼──────┼─────────────────────────────┼──────────────┤
│ 2026-12-08 │ yes        │ 1269 │ HNX:181, HSX:791, UPCOM:297 │         7.20 │
│ 2026-12-05 │ no session │    0 │ (404)                       │            - │
└────────────┴────────────┴──────┴─────────────────────────────┴──────────────┘
```

Đây là lệnh nên dùng đầu tiên: nó ⛔ không cần `DATABASE_URL`, và phân biệt rõ "ngày nghỉ" (404) với "nguồn đang hỏng" (bất cứ thứ gì khác).

### Nạp

```bash
ptkt ingest vn                        # 2 phiên gần nhất (mặc định)
ptkt ingest vn --count 10             # 10 ngày làm việc gần nhất
ptkt ingest vn --date 2026-12-08      # đúng một phiên
```

Mặc định 2 phiên vì phiên hôm nay có thể chưa được công bố lúc bạn chạy.

⚠️ **Chưa đo được CafeF công bố zip lúc mấy giờ.** Khi đặt scheduler bạn cần biết con số này — cách đo: chạy `ptkt probe-source "<hôm-nay>"` lặp lại từ ~15:00 ICT cho tới khi nó trả `yes`.

---

## 5. Nạp lịch sử (backfill)

```bash
ptkt backfill vn                                  # từ CAFEF_BACKFILL_START tới hôm nay
ptkt backfill vn --start 2024-01-01               # một đoạn
```

**Backfill resume được.** Nó đọc từ DB xem những ngày nào đã có dữ liệu rồi bỏ qua, nên cứ `Ctrl-C` rồi chạy lại là tiếp tục. Cách này vẫn đúng cả khi lượt trước chết giữa lúc đang ghi, vì nó ⛔ không dựa vào file tiến độ nào.

Giữa hai request có nghỉ `CAFEF_REQUEST_DELAY_SEC` (mặc định 1 giây) — toàn bộ backfill là ~1.270 request lên một dịch vụ miễn phí của người khác.

⚠️ **Nên tăng delay cho lượt backfill đầu tiên.** 🔬 Ngày 2026-12-09, sau ~31 request liên tiếp thì host CafeF tạm thời không tới được (cả `curl` cũng timeout), rồi sau đó bình thường lại. ⚠️ **UNVERIFIED** là rate-limit hay sự cố mạng, nhưng với 1.270 request thì cẩn thận là rẻ:

```bash
CAFEF_REQUEST_DELAY_SEC=3 ptkt backfill vn
```

Nếu bị chặn giữa đường, backfill tự dừng sau 5 lần lỗi liên tiếp và nói rõ nó dừng ở ngày nào — ⛔ nó không chạy tiếp một cách vô nghĩa. Chạy lại là tiếp tục từ đó.

### ❗CafeF chỉ lùi tới 2022-01-13

🔬 Đo 2026-12-09 bằng dò nhị phân:

| Phiên | Kết quả |
|---|---|
| **2022-01-13** | 200, 1.108 mã ⇒ **phiên cũ nhất còn phục vụ** |
| 2022-01-12, -01-11, -01-10, -01-07, -01-06 | 404 |
| 2021-06-09, 2020-01-02, 2019-06-11, 2016-06-09, 2015-01-02, 2010-01-04 | 404 |

⇒ CafeF cho **~5 năm** (~1.270 phiên), ⛔ **không phải 15 năm**. Điều này có hai hệ quả khác nhau:

- Gate 250 nến của KT07: **thừa sức đáp ứng**.
- Backtest tham chiếu của `materials/kt06/bai7.md` chạy 808 mã trên **2010–2024**: ⛔ **không tái lập được** chỉ bằng CafeF. Và lưu ý kịch bản "chỉ vào lệnh ở vùng đáy" của bài 7 chỉ cho ~25–50 giao dịch **trong 15 năm**, nên 5 năm có thể quá mỏng để SQN có ý nghĩa thống kê.

Muốn sâu hơn thì phải lấy từ **FireAnt** trên máy Windows (xem [§6](#6-fireant-chỉ-trên-máy-windows)).

Nếu bạn đặt `--start` sớm hơn 2022-01-13, lệnh ⛔ không báo lỗi — nó cảnh báo và tự dịch mốc về 2022-01-13, thay vì tiêu hàng nghìn request vào 404 chắc chắn.

---

## 6. FireAnt — chỉ trên máy Windows

FireAnt đọc database của **app desktop** (`<FIREANT_DB_PATH>/Amibroker/EOD/<TICKER>.dat`), nên nó ⛔ không chạy được trên VPS. Nó là đường **backfill lịch sử chạy tay** từ máy Windows, trỏ `DATABASE_URL` vào VPS qua SSH tunnel:

```bash
ssh -L 5432:localhost:5432 <vps>
# rồi trên máy Windows, với DATABASE_URL=...@localhost:5432/...
ptkt ingest vn --source fireant
```

⛔ **Chưa hiện thực** (`--source fireant` hiện trả exit code 2 và nói rõ như vậy). Chỉ cần tới nó nếu bạn quyết định backtest cần sâu hơn 5 năm.

---

## 7. Cái gì đã chạy, cái gì chưa

| Lệnh | Trạng thái |
|---|---|
| `ptkt config` | ✅ chạy |
| `ptkt probe-source` | ✅ chạy |
| `ptkt init-db` | ✅ chạy |
| `ptkt migrate` / `--apply` | ✅ chạy |
| `ptkt db-status` | ✅ chạy |
| `ptkt ingest vn` | ✅ chạy (nguồn `cafef`) |
| `ptkt backfill vn` | ✅ chạy |
| `ptkt resample-weekly vn` | ⭐ **có thật** (2026-12-15), nhưng ⚠️ **chưa chạy lần nào** — cần DB |
| `ptkt ingest vn --source fireant` | ⛔ exit 2 |
| `ptkt ingest crypto` | ⛔ exit 2 — Phase 10 |
| `ptkt scan` | ⛔ exit 2 — Phase 2 (engine KT06) |
| `ptkt backtest` | ⛔ exit 2 — Phase 3 |
| `ptkt analyze` | ⛔ exit 2 — Phase 4 (engine KT07) |
| `ptkt recommend` | ⛔ exit 2 — Phase 5 |
| `ptkt push` / `bot` / `schedule` | ⛔ exit 2 — Phase 6 |
| `ptkt import-ref` | ⛔ exit 2 — Phase 9 (QMV, VNOrderFlow) |

⭐ Một lệnh chưa làm thì **báo lỗi (exit 2)** chứ ⛔ không trả về kết quả rỗng. Với một screener, kết quả rỗng đọc thành "hôm nay không có cơ hội" — một câu trả lời sai đang đội lốt câu trả lời đúng.

### ❗Điều chưa được xác minh

Phải nói thẳng: **toàn bộ đường ghi vào database chưa từng chạy thật một lần nào.** 🔬 **MEASURED** 2026-12-10, kiểm lại **2026-12-15** ⛔ **không đổi**: `.env` **tồn tại nhưng rỗng** (0 dòng ⇒ ⛔ không có `DATABASE_URL`), và `docker` ⛔ không có trên máy phát triển (`make` cũng ⛔ không có). Nên `init_db`, các hàm upsert, `resample-weekly` và **cả ba file migration** chưa chạm một server PostgreSQL nào.

Thay vào đó mọi câu lệnh SQL do SQLAlchemy sinh đã được **compile** bằng dialect `postgresql` — bắt được tên cột sai, `ON CONFLICT` sai cú pháp, construct dialect không nhận. ⛔ **Không** bắt được: cú pháp PL/pgSQL của các khối `DO $$` trong `001`/`002`, và ⭐ **`CREATE TABLE … PARTITION OF` có chạy đúng không** — ⛔ chưa một câu nào trong số đó chạm một server.

⚠️ Hai điều **chưa kiểm** mà cả quyết định schema 2026-12-15 dựa lên: (1) window function của `lookback` có dùng được index PK để quét lùi hay phải `Seq Scan`; (2) `create_hypertable` có thật sự từ chối một bảng đã declarative-partitioned hay ⛔ không. Lệnh đo cả hai: [`docs/server-sizing.md`](docs/server-sizing.md) §8.

❗**Và điều này đã che một lỗ hổng thật.** Vì đường ghi DB chưa chạy thật, ⛔ không ai phát hiện ra trong hai session đầu rằng ⛔ **không có cách nào dựng được một DB mới**: `init_db` ⛔ không có lệnh nào gọi tới. Quy trình mà mục [§0](#0-tóm-tắt-nhanh) này hướng dẫn **không chạy được** cho tới khi `ptkt init-db` được thêm vào (2026-12-10). ⇒ Bài học áp dụng cho cả phần còn lại của bảng này: "đã có test" ⛔ không giống "đã chạy".

⇒ **Lần đầu bạn chạy `ptkt init-db` là lần đầu đoạn code đó gặp một database thật.** Hãy chạy `ptkt migrate` (dry-run) trước để đọc SQL, và nếu DB đang chứa dữ liệu quý thì `pg_dump` trước đã.

### ❗Và toàn bộ `deploy/` cũng chưa từng chạy

🔬 **MEASURED** 2026-12-10 và **2026-12-15**: `command -v docker` → **rỗng**, `command -v make` → **rỗng**. ⇒ `deploy/Dockerfile` **chưa từng được build**, `deploy/docker-compose.yml` **chưa từng được `up`**, `postgres:17-alpine` **chưa từng được pull**, `.dockerignore` **chưa từng được Docker đọc**, systemd unit **chưa từng được install**, `deploy/backup.sh` **chưa từng chạy**, và ⛔ **không một `make` target nào từng chạy**. Mọi con số về RAM/đĩa của PostgreSQL trong [`docs/server-sizing.md`](docs/server-sizing.md) là **tính toán**, ⛔ không phải đo.

Cái **đã** kiểm được, và chỉ có thế:

| ✅ Đã kiểm | Bằng cách nào |
|---|---|
| Ba file migration `.sql` **được đóng gói** vào bản install | 🔬 `setuptools build_py`: **0 → 3** sau khi thêm `package-data` vào `pyproject.toml`. ❗Trước đó là **0**, nghĩa là `ptkt migrate` sẽ raise trong mọi image build bằng `pip install .` — lỗi vô hình trên máy này vì máy này dùng `pip install -e .` |
| `deploy/docker-compose.yml` parse được và thoả một bộ bất biến | `tests/test_deploy.py`, parse bằng PyYAML ⛔ không grep chuỗi |
| Dockerfile: `python:3.11-slim`, non-root, `ENTRYPOINT ["ptkt"]`, ⛔ không `COPY .env` | `tests/test_deploy.py` |
| `.dockerignore` loại `.env`, `materials/`, `.venv/`, `.git/`, `*.7z` | `tests/test_deploy.py` |
| ⭐ `max_connections` của server **lớn hơn** trần pool đọc từ `ptkt/data/db.py` | `tests/test_deploy.py::test_the_server_allows_more_connections_than_the_pools_can_open` — ghim cả hai nửa của một con số từng sai |
| `command:` của `db` ⛔ không còn tham số `timescaledb.*` | `tests/test_deploy.py::test_no_timescale_parameters_are_passed_to_postgres` — một tham số lạ làm PostgreSQL thuần **từ chối khởi động** |

⇒ Lượt 2026-12-10 chuyển cổng **G1** từ *"chưa có artifact để thử"* sang *"có artifact, chờ một máy có Docker"*. ⛔ **Nó không mở cổng**, và lượt 2026-12-15 cũng ⛔ không.

Danh sách đầy đủ các điểm chưa xác minh: session log mới nhất trong `memory/sessions/`, mục **Chưa xác minh / chưa làm**. Lộ trình mở từng điểm đó: [`docs/rollout-plan.md`](docs/rollout-plan.md), cổng **G1**. Thứ tự lệnh để mở: [`docs/deployment.md`](docs/deployment.md) §2.

---

## 8. QMV — dữ liệu dòng tiền

Project cũ của bạn đã reverse-engineer xong API của QMV, nên nó ⛔ không còn là chuyện nhập liệu tay:

```
POST https://fintech.qmvgroup.com/login                       (form: UserName, Password, btnLogin)
GET  https://fintech.qmvgroup.com/bbsym/GetChiSoTienVaoCoPhieu?id=<MÃ>&nDay=50
```

Cấu hình (⛔ tắt theo mặc định — hệ ⛔ không liên lạc với QMV cho tới khi bạn bật tường minh):

```conf
QMV_ENABLED=true
QMV_USERNAME=
QMV_PASSWORD=
```

⛔ **Client chưa được viết** (Phase 9). Hiện chỉ có config key.

⛔ **Một luật thiết kế về QMV:** response có `TargetPrice1`, `TargetPrice2`, `StopLoss` — đó là **giá mục tiêu do QMV phát ra**. Hệ này ⛔ **không phát ra price target** (xem [§9](#9-vì-sao-hệ-này-không-phát-ra-price-target)), nên ba trường đó chỉ nằm trong `qmv_bar.raw` để truy vết và ⛔ **không bao giờ** được nâng thành cột hay hiện trong tin nhắn. Có test ghim lại.

### ❗Việc cần bạn làm, về bảo mật

`materials/stock-screener/login_api.txt` chứa một **bản capture đăng nhập thật** (`UserName=`, `Password=`, `ASP.NET_SessionId`), và `.env.debug.7z` là archive của các file env. Cả hai đã bị `.gitignore` chặn khỏi git, nhưng **vẫn nằm trên đĩa**.

Mọi thứ hữu ích đã được rút ra (endpoint và schema đã ghi ở `memory/MEMORY.md`), nên ⛔ không cần giữ bản capture nữa. Đề xuất: **xoá hai file đó**, và **đổi mật khẩu QMV** vì nó đã nằm không được bảo vệ trên đĩa một thời gian.

---

## 9. Vì sao hệ này ⛔ không phát ra price target

Đây là ràng buộc của **chính phương pháp**, ⛔ không phải lựa chọn kỹ thuật — nên đừng "sửa" nó về sau:

| Nguồn | Nội dung |
|---|---|
| `materials/kt07/KT07-Phuong-phap-tong-hop.md:1643` | R:R là "la bàn, không phải cái lồng"; ⛔ không chốt lời cứng theo tỷ lệ R:R |
| `...:896` | Point & Figure đo mục tiêu giá: giảng viên cho rằng độ chính xác không cao, **không khuyến khích** |
| `materials/kt06/bai8.md:824` | Giá đạt target → **cảnh giác**, ⛔ KHÔNG tự động bán |
| `...kt07-chart-analyst/SKILL.md:52` | **KHÔNG đưa giá mục tiêu** |

Thay vào đó TP là **thang chốt lời từng phần**: vùng cảnh giác (VAH, HVN, nPOC chưa test) + luật thoát 1/3-1/3-1/3 + 7 tín hiệu chốt lời + 4 tín hiệu cắt ngay. Chi tiết kèm số dòng: `docs/methodology-mapping.md` §4.5.

Và mọi tin nhắn đều kết thúc bằng câu này, do **code nối vào** chứ ⛔ không tin LLM tự thêm:

> Đây là phân tích theo phương pháp để bạn tự kiểm chứng, không phải khuyến nghị đầu tư.

---

## 10. Cấu trúc thư mục

```
ptkt/
  config.py                    # đọc .env; ⛔ key bắt buộc KHÔNG có mặc định
  cli.py                       # mọi lệnh
  data/
    db.py                      # schema + partition, pool, upsert, migration runner
    ingest.py                  # orchestration: lặp theo ngày, resume, đếm kết quả
    resample.py                # D -> W (nhãn = phiên cuối của tuần)
    migrations/                # 001 + 002 LEGACY-ONLY -> 003 bảng mới
    sources/
      vn_cafef.py              # ⭐ nguồn chính
      _common.py               # quy ước timestamp, enumerate ngày
tests/                         # 🔬 224 test, ⛔ không cần DB và ⛔ không cần Docker
deploy/                        # ⚠️ chưa từng được build hay chạy
  Dockerfile                   # multi-stage, python:3.11-slim, non-root
  docker-compose.yml           # postgres:17-alpine + ptkt; bot/scheduler sau profiles
  docker-compose.override.yml.example   # mở 5432 ra 127.0.0.1 cho SSH tunnel
  backup.sh                    # pg_dump -Fc, giữ 7 bản
  systemd/                     # ptkt.service + ptkt-backup.{service,timer}
Makefile                       # make image / up / init / migrate / status / ingest / weekly
.dockerignore                  # ⭐ loại .env và materials/ khỏi build context
docs/
  methodology-mapping.md       # ⭐ hợp đồng giữa code và giáo trình
  rollout-plan.md              # ⭐ lộ trình tới khi bot sống trên VPS
  server-sizing.md             # mua server nào, cài gì, tune gì
  deployment.md                # runbook: chạy lệnh nào, fail thì làm gì
memory/
  MEMORY.md                    # ⭐ dữ kiện bền; đọc file này trước
  sessions/                    # log từng lượt làm việc, kèm mục "Chưa xác minh"
materials/                     # giáo trình KT06/KT07 + project cũ (⛔ không commit)
AGENTS.md                      # luật vận hành repo
```

Ba file nên đọc trước khi sửa bất cứ thứ gì:

- **`memory/MEMORY.md`** — những dữ kiện ⛔ không suy ra được từ code: vì sao chọn CafeF, bốn lỗi của project cũ ⛔ không được port theo, các điểm xung đột trong giáo trình đã chốt.
- **`docs/methodology-mapping.md`** — mọi luật nghiệp vụ đều trỏ về `file:dòng` trong `materials/`. Sửa một con số trong code mà ⛔ không sửa dòng tương ứng ở đó là đang đi lệch khỏi phương pháp mà không ghi lại.
- **`docs/rollout-plan.md`** — việc gì làm trước việc gì, và ba cổng chặn ⛔ không được vượt qua khi chưa xanh.

---

## 11. Gỡ lỗi

| Hiện tượng | Nguyên nhân |
|---|---|
| `Missing required setting(s) for database access: DATABASE_URL` | Chưa có `.env`, hoặc key để trống. `ptkt config` cho biết chính xác thiếu gì. Để trống ⛔ không được coi là giá trị rỗng — nó là "chưa đặt" |
| `A retention policy is still attached to: ohlcv` | `ptkt backfill` từ chối chạy khi chưa `ptkt migrate --apply`. Đúng như thiết kế — xem [§3c](#3c-❗retention-policy-300-ngày) |
| `probe-source` trả `no session` cho một ngày làm việc | Có thể là ngày lễ. Thử vài ngày liền kề; nếu cả tuần đều 404 thì nguồn có vấn đề |
| `probe-source`/`ingest` trả `error ... Connection ... timed out` | ⚠️ Host CafeF tạm thời không tới được. 🔬 Gặp thật 2026-12-09: sau ~31 request liên tiếp thì cả `ptkt` **và** `curl` đều timeout (`http_code 000`), dù cùng URL đó trước đó trả 200 nhiều lần. ⚠️ **UNVERIFIED** là rate-limit hay chỉ là sự cố mạng. ⇒ Nghỉ vài phút rồi thử lại; nếu backfill hay bị thế, **tăng `CAFEF_REQUEST_DELAY_SEC`** lên 2–3 giây. Lưu ý đây là lỗi **thật** (exit 1), ⛔ không bị ghi nhầm thành "không có phiên" |
| `ingest` cảnh báo `PRICE_UNIT=VND but the median close is 7.20` | `PRICE_UNIT` đặt sai. CafeF trả nghìn đồng ⇒ phải là `KVND`. Nếu không sửa, mọi ngưỡng thanh khoản và mọi khối lượng mua sẽ lệch 1000 lần |
| `Row count changed: N -> M` sau `migrate --apply` | ❗Nghiêm trọng. ⛔ Không migration nào được thêm hay xoá một nến giá. Dừng và điều tra |
| `no partition of relation "ohlcv" found for row` | ⭐ **Hành vi mong muốn**, ⛔ không phải lỗi cần vá: có code đang ghi một `interval` ngoài `'1D'`/`'1W'`. Sửa **code ghi**, ⛔ **đừng** thêm DEFAULT partition. [`docs/deployment.md`](docs/deployment.md) §3 |
| `ohlcv exists but is not partitioned` từ `ptkt init-db` | Có một bảng `ohlcv` phẳng từ bản cũ. ⭐ `init_db` cố ý **dừng** thay vì để lại DB nửa vời. Đường xử lý: [`docs/deployment.md`](docs/deployment.md) §3 |
| `FATAL: sorry, too many clients already` | Quá nhiều tiến trình `ptkt` cùng sống. 🔬 Mỗi tiến trình mở tối đa 5 kết nối (`POOL_SIZE=2` + `POOL_MAX_OVERFLOW=3`), server cho 25. ⛔ **Đừng** vá bằng cách nâng `max_connections`. [`docs/server-sizing.md`](docs/server-sizing.md) §5.1 |
| Tiếng Việt ra dấu hỏi trên console Windows | `ptkt/cli.py` đã gọi `_force_utf8_output()` khi import. Nếu vẫn lỗi, thử `chcp 65001` |
| `ruff check .` báo hàng trăm lỗi | Bạn đang lint cả `materials/`. `pyproject.toml` đã `extend-exclude`; dùng `ruff check .` từ thư mục gốc repo |

---

## 12. Bước tiếp theo

⭐ **Lộ trình đầy đủ tới khi bot sống trên VPS nằm ở [`docs/rollout-plan.md`](docs/rollout-plan.md)** — ba cổng chặn, Phase 2→10, và những gì cần **bạn** quyết. Hai tài liệu triển khai đi kèm: [`docs/server-sizing.md`](docs/server-sizing.md) (mua server nào, cài gì, tune gì) và [`docs/deployment.md`](docs/deployment.md) (chạy lệnh nào, fail thì làm gì). Mục này chỉ là bốn việc kế tiếp:

1. ❗**Xoá `login_api.txt` + `.env.debug.7z`, đổi mật khẩu QMV** ([§8](#❗việc-cần-bạn-làm-về-bảo-mật)).
2. ❗**Quyết định phạm vi backtest** sau khi biết CafeF chỉ cho ~5 năm ([§5](#❗cafef-chỉ-lùi-tới-2022-01-13)): nhận 5 năm và ghi rõ giới hạn, hay lấy lịch sử sâu từ FireAnt?
3. ⭐ **Mở cổng G1** trên một máy có Docker: `make image` → `make up` → `make smoke` → `make init` → kiểm partition → `make migrate-apply` → `make status` → `make ingest` → `make weekly`. Thứ tự đầy đủ kèm tiêu chí từng bước ở [`docs/deployment.md`](docs/deployment.md) §2; định cỡ VPS ở [`docs/server-sizing.md`](docs/server-sizing.md). Đây là lần đầu **cả** tầng ghi DB **và** toàn bộ `deploy/` được kiểm chứng thật. ⭐ Trong lượt đó hãy chạy luôn `EXPLAIN (ANALYZE, BUFFERS)` cho window function của `lookback` ([`docs/server-sizing.md`](docs/server-sizing.md) §8) — nó là tiền đề chưa kiểm của quyết định "đọc nông / lưu sâu".
4. **Phase 2 — engine KT06**: tự cài Ichimoku + ATR kèm **test bất biến no-look-ahead** (**cổng G2**), rồi đối chiếu đầu ra với project cũ trên cùng một ngày. Lý do phải tự viết thay vì port: `materials/stock-screener/app/src/ichimoku.py` so `chikou_span` với `close` **cùng dòng**, và nếu `pandas_ta` trả `ICS_26 = close.shift(-26)` thì mọi tín hiệu ở đó đang nhìn giá 26 phiên **trong tương lai**. Chi tiết: `memory/MEMORY.md`, section "bốn lỗi ⛔ không được port theo".

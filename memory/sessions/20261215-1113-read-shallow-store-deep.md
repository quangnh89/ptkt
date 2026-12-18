---
status: done
started: 2026-12-15 11:13
goal: Giới hạn đường đọc theo số nến, phân vùng `ohlcv` theo khung thời gian, và bỏ TimescaleDB khỏi đường mặc định
---

# Session: đọc nông / lưu sâu

## Mục tiêu

Người dùng hỏi: *"PostgreSQL liệu quá nặng không? Nếu dùng một engine SQL khác nhẹ hơn thì có nên hơn không vì thực tế tôi không có quá nhiều user (< 100 user)"*, rồi bổ sung hai nhận định:

1. *"dữ liệu OHLCV và dữ liệu tài chính nói chung chỉ cần lưu 200 nến là vừa (dựa vào công thức của ichimoku)"*
2. *"Nến ngày nến tháng cần có bảng riêng"*

## Trạng thái khi bắt đầu

Session log trước: [`20261210-1128-server-sizing-and-dockerization.md`](20261210-1128-server-sizing-and-dockerization.md) — `status: done`. 207 test, ruff sạch, `deploy/` đã có nhưng ⚠️ chưa từng chạy, cổng **G1 vẫn đóng**.

### Sáu kết luận từ việc kiểm code, 2026-12-15

| # | Kết luận | Loại |
|---|---|---|
| 1 | Số user ⛔ **không liên quan** tới định cỡ DB: người dùng Telegram ⛔ không kết nối tới database, chỉ `bot`/`scheduler`/CLI kết nối | bác bỏ tiền đề |
| 2 | SQLite/DuckDB/MySQL bị loại vì **kiến trúc**, ⛔ không vì dung lượng | bác bỏ tiền đề |
| 3 | "Lưu 200 nến" tái tạo đúng **lỗi #3 của project cũ** | bác bỏ tiền đề |
| 4 | ⭐ Nhưng ý đó **đúng ở đường đọc**, và ở đó nó lợi hơn cả phần retune | phát hiện mới |
| 5 | ❗`init_db` ⛔ không chạy được trên PostgreSQL thuần, dù phần còn lại thì được | phát hiện mới |
| 6 | ❗❗Pool kết nối ⛔ không được cấu hình — làm tôi phải **rút lại** một con số đã đề xuất | phát hiện mới |

### Bằng chứng cho #3

Phép tính Ichimoku của người dùng **đúng**: tenkan 9 / kijun 26 / senkou B 52, senkou vẽ lùi 26 phiên ⇒ chuỗi phụ thuộc dài nhất **78 nến**. Nhưng **lưu** khác **đọc**:

| Dữ kiện | Nguồn |
|---|---|
| `MIN_BARS_DAILY=250` là gate của **KT07**, ⛔ không rút theo công thức Ichimoku | `.env.example:96`, dùng ở `ptkt/cli.py:690-695` |
| ❗Retention 300 ngày của project cũ ≈ **205 phiên**, đã được ghi là "thấp hơn gate `MIN_BARS_DAILY=250` của chính hệ này" ⇒ **200 còn thấp hơn 205** | `memory/MEMORY.md:96` |
| Phase 3: 5 năm CafeF chỉ cho ~8–17 giao dịch cho kịch bản "vùng đáy". 200 nến ≈ **10 tháng** ⇒ backtest ⛔ không khả thi | `docs/rollout-plan.md:171` |
| KT07 `VALUE_AREA_ROWS=100` dựng profile qua nhiều tháng | `.env.example:82-83` |

### Bằng chứng cho #4

🔬 `query_ohlcv` ⛔ **không có giới hạn số nến**. `scan` đọc 1.270 phiên × 1.274 mã = **1,62 M dòng ⇒ frame 169,7 MB ⇒ đỉnh RSS 482,5 MB**. Giới hạn 250 nến: 318.500 dòng ⇒ frame ≈ **33 MB**.

| Nguồn tiết kiệm | Mức |
|---|---|
| Giới hạn đường đọc (ý của người dùng) | **~330 MB** phía ứng dụng |
| Hạ `shared_buffers` 1GB → 256MB | **~770 MB** phía database |

### Bằng chứng cho #5 và #6

- `ptkt/data/db.py:229-257` chạy **năm** câu lệnh Timescale **không điều kiện**; `:270-277` query `timescaledb_information.hypertables`. Nhưng `_retention_or_exit` (`ptkt/cli.py:238-245`), `001_drop_retention.sql:27` và `002_add_market_interval.sql:61` ✅ **đều đã** guard được việc thiếu extension ⇒ chỗ chặn duy nhất là `init_db`.
- `ptkt/data/db.py:106`: `create_engine(db_url, future=True)` ⇒ mặc định `QueuePool` = `pool_size=5, max_overflow=10` = **15 kết nối/tiến trình** × 3 = tới **45**. ⇒ Đề xuất hạ `max_connections` xuống 10 của tôi là **sai**.

### Năm quyết định của người dùng, 2026-12-15

| Chủ đề | Lựa chọn |
|---|---|
| DB của project cũ | **Không, bắt đầu sạch** |
| Phạm vi ban đầu | **Hạ tune + Timescale tuỳ chọn** |
| Lưu trữ | ⭐ **Giữ đủ 5 năm trên đĩa**, giới hạn ở đường đọc |
| Tách khung thời gian | ⭐ **LIST partition** |
| Khung thời gian | **1D + 1W** |

### ⭐ Thay schema lúc này là miễn phí

PostgreSQL ⛔ không cho `ALTER TABLE … PARTITION BY`. Nhưng 🔬 **G1 chưa từng mở** ⇒ ⛔ không có `ohlcv` nào tồn tại ở bất cứ đâu ⇒ `init_db` tạo nó partitioned ngay từ đầu, ⛔ không cần migration. Nếu G1 đã mở thì đây đã là một việc dump-and-reload.

## Kế hoạch

Kế hoạch đầy đủ: `C:\Users\quangnh14\.claude\plans\d-a-v-o-project-ang-majestic-thacker.md` (⚠️ ngoài repo).

| Phần | Việc |
|---|---|
| **B** | Pool kết nối tường minh: `pool_size=2, max_overflow=3, pool_pre_ping=True, pool_recycle=3600` |
| **C** | `ohlcv` phân vùng `LIST (interval)`, partition `ohlcv_1d` + `ohlcv_1w`, thêm cột `sessions`/`partial`, `upsert_ohlcv` cập nhật cả hai, lệnh mới `ptkt resample-weekly` |
| **D** | Bỏ hypertable/compression khỏi `init_db`; `InitReport.partitions`; hàng rào khi gặp `ohlcv` chưa partitioned; **giữ** `has_timescaledb` + `001`/`002` làm legacy |
| **A** | `query_ohlcv(lookback=N)` bằng `row_number()`; `scan` truyền `min_bars_daily`, `backtest`/`analyze` ⛔ không truyền |
| **E** | `postgres:17-alpine`; `shared_buffers=256MB`; bỏ `timescaledb.max_background_workers` |
| **F**, **G** | Test; tài liệu `server-sizing`/`rollout-plan`/`deployment`/`README`/`.env.example`/`MEMORY.md` |

Thứ tự: B → C1–C3 → D → C4 → A → E → F → G.

## Việc KHÔNG làm trong lượt này

- ⛔ Không gắn resample tự động vào `ingest` — ngữ nghĩa thuộc Phase 2. Lượt này chỉ có lệnh tường minh `resample-weekly`.
- ⛔ Không thêm nến tháng `1M`: ⚠️ 5 năm CafeF chỉ cho ~60 nến tháng/mã, **dưới** cả 52 chu kỳ senkou B ⇒ Ichimoku tháng ⛔ không dùng được với nguồn hiện tại.
- ⛔ Không thêm index `(market, interval, ts)` khi chưa `EXPLAIN`.
- ⛔ Không xoá `001`/`002`, ⛔ không gỡ `has_timescaledb`.
- ⛔ Không đổi engine sang SQLite/DuckDB/MySQL.
- ⛔ Không chạm Phase 2, ⛔ không gọi QMV, ⛔ không backfill thật.
- ⛔ Không xoá hai file credential trong `materials/` — quyết định của **người**.
- ⛔ Không commit, ⛔ không push, ⛔ không mở PR (`AGENTS.md` §6).

## Kết quả

Làm hết cả bảy phần theo đúng thứ tự đã định. ⛔ Không phần nào bị bỏ.

### Code

| File | Thay đổi |
|---|---|
| `ptkt/data/db.py` | ⭐ `ohlcv` nhận `postgresql_partition_by="LIST (interval)"` + hai cột `sessions` (`SmallInteger`) / `partial` (`Boolean`) · hằng `STORED_INTERVALS = ("1D", "1W")`, `OHLCV_RESAMPLE_COLUMNS` · `partition_name()` + `partition_statements()` · `get_engine` đặt pool tường minh (`POOL_SIZE=2`, `POOL_MAX_OVERFLOW=3`, `pool_pre_ping`, `pool_recycle=3600`) · `init_db` ⛔ bỏ cả **năm** câu lệnh Timescale, phát hai `PARTITION OF`, và **dừng** với `UnpartitionedOhlcv` nếu gặp một `ohlcv` phẳng · `InitReport.ohlcv_is_hypertable` → `partitions: list[str]` · `has_timescaledb_conn()` tách ra dùng chung · `upsert_ohlcv` đưa cột resample vào **cả** `VALUES` lẫn `DO UPDATE SET` · ⭐ `query_ohlcv(lookback=N)` bằng `row_number()` |
| `ptkt/cli.py` | `_print_init_report` in `ohlcv partitions` thay cho cờ hypertable · `init_db_command` bắt `UnpartitionedOhlcv` → exit 1 kèm hướng dẫn · ⭐ lệnh mới `ptkt resample-weekly` |
| `deploy/docker-compose.yml` | `postgres:17-alpine` · `shared_buffers=256MB`, `effective_cache_size=1GB`, `work_mem=8MB`, `maintenance_work_mem=128MB` · ⛔ gỡ `timescaledb.max_background_workers` · `max_connections=25` **giữ nguyên** kèm comment trỏ tới `POOL_SIZE` |
| `Makefile` | target `weekly` |
| `001`/`002` `.sql` | Header đánh dấu **LEGACY-ONLY as of 2026-12-15**, kèm lý do giữ lại thay vì xoá |

### Test: 207 → **224**

| File | Số | Thêm gì |
|---|---|---|
| `tests/test_db.py` | 40 | `PARTITION BY LIST (interval)` compile đúng · đúng một partition mỗi interval, ⛔ không DEFAULT · ⛔ không lưu nến tháng · `init_db` ⛔ không phát câu lệnh Timescale nào · `lookback` sinh `row_number()` và lọc `rn <= N` · ❗`lookback` đếm **nến** chứ ⛔ không đếm **ngày** · `lookback < 1` raise · tuần đã kết thúc ghi đè được `partial` · frame 1D vẫn ghi đủ 9 cột · pool nhỏ + pre-ping |
| `tests/test_deploy.py` | 34 | image là `postgres:17-alpine` · ⛔ không tham số `timescaledb.*` · ⭐ `max_connections` **lớn hơn** `3 × (POOL_SIZE + POOL_MAX_OVERFLOW)` đọc thẳng từ code |
| `tests/test_cli.py` | 23 | `resample-weekly` là lệnh thật · ⛔ không bị nối vào `ingest` |
| `tests/test_resample.py` | 14 | `to_weekly` ra frame mà `upsert_ohlcv` nhận được · mọi interval được resample đều có chỗ để lưu |

### Tài liệu

`docs/server-sizing.md` (§0.1–§0.3 trả lời thẳng câu hỏi bằng số, §1 hạ production xuống 4 GB, §2.1 đọc nông/lưu sâu, §5.0–§5.3 tune + pool + luật alpine + mất gì, §7–§8) · `docs/deployment.md` (§1 PostgreSQL thuần, §2 bước 4b/10/11, §3 bốn triệu chứng mới, §4 restore, §7) · `docs/rollout-plan.md` (G1 thêm 4 phép kiểm, Phase 2 nhận quyết định và **việc còn phải nối**, §7) · `README.md` · `.env.example` (vai thứ hai của `MIN_BARS_DAILY`) · `memory/MEMORY.md` (sửa **tại chỗ**: section quyết định 2026-12-15, ⛔ vì sao không đổi engine, lưu sâu/đọc nông, ⛔ không `1M`, luật alpine, schema miễn phí vì G1 chưa mở, bài học về pool; cộng ba lần sửa tại chỗ ở các section cũ).

### Kiểm chứng đã chạy

| # | Phép kiểm | Kết quả |
|---|---|---|
| 1 | `pytest tests/ -p no:cacheprovider` | ✅ **224 passed** (từ 207) |
| 2 | `ruff check .` | ✅ All checks passed |
| 3 | 🔬 Compile `query_ohlcv(lookback=250)` | ✅ `row_number() OVER (PARTITION BY ohlcv.market, ohlcv.symbol, ohlcv.interval ORDER BY ohlcv.ts DESC)` và `ranked.rn <= 250` |
| 4 | 🔬 `db.partition_statements()` | ✅ Đúng hai câu `CREATE TABLE IF NOT EXISTS ohlcv_1d/ohlcv_1w PARTITION OF ohlcv FOR VALUES IN (…)` |
| 5 | 🔬 `init_db` với engine giả | ✅ ⛔ Không câu nào chứa `timescaledb`/`create_hypertable`/`compress` |
| 6 | 🔬 `db.POOL_SIZE`, `POOL_MAX_OVERFLOW` | ✅ `2`, `3` ⇒ trần 3 tiến trình = **15 < 25** |
| 7 | 🔬 Compile `upsert_ohlcv` với frame có `partial` | ✅ `partial` ở **cả** `VALUES` lẫn `DO UPDATE SET` |
| 8 | `python -m ptkt.cli --version` | ✅ `ptkt 0.1.0` |
| 9 | `ptkt config` | ✅ ⛔ Không hồi quy; `Environment variables set (0)` — `.env` vẫn rỗng |
| 10 | `ptkt migrate` dry-run | ✅ exit 0, liệt kê đúng **3** file `.sql`, in header LEGACY-ONLY mới |
| 11 | `ptkt resample-weekly --help` | ✅ Lệnh tồn tại, docstring giải thích vì sao ⛔ không gắn vào `ingest` |
| 12 | `git diff --stat` | 16 file, **+1208 / −169**, 1 file mới chưa track (session log này) |

## Correction

❗**Một chỗ lệch so với kế hoạch đã duyệt, phát hiện lúc thực hiện.**

Kế hoạch (Phần A) viết: *"`ptkt/cli.py` lệnh `scan` truyền `lookback=cfg.gates.min_bars_daily`"*. ✅ REPO: `scan` vẫn là `_not_implemented` (**exit 2**, thuộc Phase 2) ⇒ ⛔ **không có call site nào để nối**. `lookback` đã tồn tại trong `query_ohlcv` và có 4 test ghim, nhưng ⛔ **chưa lệnh nào truyền nó**.

⇒ Hệ quả phải nói rõ, vì nó dễ bị đọc nhầm: con số *"đỉnh RSS ~150 MB"* trong `docs/server-sizing.md` §2.1 và §1 là **năng lực**, ⛔ **không phải hành vi hiện tại**. Hôm nay vẫn ⛔ không có đường chạy nào đọc giới hạn. Đã ghi điều này ở ba nơi: `rollout-plan.md` Phase 2, `deployment.md` §7, `.env.example`.

⚠️ **Một con số tôi tự rút lại, trước khi nó vào code** (đã ghi ở `MEMORY.md`): trong vòng hỏi đầu tiên tôi đề xuất hạ `max_connections` 25 → 10. Sau đó đọc `get_engine` và thấy pool ⛔ không được cấu hình ⇒ mặc định SQLAlchemy là 15/tiến trình, trần **45**. Hạ xuống 10 sẽ gây `FATAL: sorry, too many clients already`. ⇒ Giữ 25, đặt pool nhỏ ở phía ứng dụng, và ghim bằng một test đọc **cả hai** nửa.

⚠️ **Lần thứ ba tôi viết sai một test "không chứa chuỗi X".** `test_lookback_counts_bars_not_days` ban đầu viết `assert "interval" not in sql` — nhưng `interval` là **tên cột** trong schema này, nên nó luôn có mặt. Hai lần trước: test về đơn vị giá (prose nhắc chính từ bị cấm) và `test_base_image_is_slim_and_not_alpine` (comment của Dockerfile cố ý bàn về alpine). ⇒ ⭐ **Luật rút ra: một test khẳng định sự *vắng mặt* của một chuỗi thì phải khẳng định trên một cấu trúc hẹp, ⛔ không trên cả file.** Đã sửa thành: khẳng định SQL ⛔ không chứa các construct mà một phiên bản trừ-ngày sẽ cần (`current_date`, `now()`, `interval '`, `- make_interval`, `date_trunc`).

## Chưa xác minh / chưa làm

⚠️ Biết trước khi bắt đầu, và ⛔ **không đổi khi kết thúc**: `docker` và `make` ⛔ không có trên máy này (🔬 `command -v` → rỗng cả hai), `.env` **rỗng** (🔬 0 key). Cổng **G1 vẫn ĐÓNG**; lượt này ⛔ **không** mở nó.

| ⚠️ Chưa xác minh | Vì sao quan trọng | Đo thế nào |
|---|---|---|
| ⭐⭐ `CREATE TABLE … PARTITION OF` có chạy không | ⛔ **Chưa một câu nào chạm một server PostgreSQL** | G1, `deployment.md` §2 bước 4b |
| ⭐⭐ Window function của `lookback` dùng được index PK hay `Seq Scan` | Là **tiền đề** của cả quyết định "đọc nông"; nếu `Seq Scan` thì phải đổi sang `LATERAL` | `EXPLAIN (ANALYZE, BUFFERS)`, `server-sizing.md` §8 |
| ⚠️ `create_hypertable` có thật sự từ chối bảng đã declarative-partitioned | Là **tiền đề** của việc bỏ TimescaleDB. Kế hoạch ghi "gần như chắc chắn" — đó là ⚠️, ⛔ không phải 🔬 | `server-sizing.md` §8 |
| `postgres:17-alpine` khởi động được với `command:` hiện tại | Một tham số sai làm server **từ chối khởi động** | `make up` |
| Đỉnh RSS ~150 MB và frame ~33 MB | Là **ước tính tỉ lệ** từ 🔬 482,5 MB / 169,7 MB, ⛔ không phải đo | `docker stats` khi scan, có và ⛔ không có `lookback` |
| `shared_buffers=256MB` là đủ | Là **số học về shared memory**, ⛔ không phải quan sát | `pg_stat_bgwriter`, `pg_buffercache` |
| `resample-weekly` idempotent trên DB thật | `partial` ghi đè được đã ghim bằng SQL compile, nhưng ⛔ chưa chạy thật | G1, chạy hai lần liên tiếp |
| `pg_restore` dựng lại bảng cha + partition đúng thứ tự | Backup chưa từng được restore | `deployment.md` §4 |

⛔ **Chưa làm, cố ý** (nhắc lại từ mục "Việc KHÔNG làm"): resample tự động trong `ingest` · nến tháng `1M` · index `(market, interval, ts)` · xoá `001`/`002` · đổi engine · Phase 2.

## Follow-up đề xuất

1. ⭐⭐ **Mở cổng G1 trên một máy có Docker.** Thứ tự: `deployment.md` §2, giờ có 11 bước (thêm 4b kiểm partition, 10 `make weekly`, 11 kiểm cỡ partition). ⭐ Trong cùng lượt đó chạy luôn **ba phép đo** ở `server-sizing.md` §8 — nhất là `EXPLAIN` cho window function, vì nó là tiền đề chưa kiểm của quyết định chính trong lượt này.
2. **Phase 2 phải nối `lookback` vào `scan`** — xem mục Correction. Kèm một test ghim rằng con số đến từ `cfg.gates.min_bars_daily` chứ ⛔ không phải hằng số 250.
3. ⚠️ **Nếu `EXPLAIN` cho thấy `Seq Scan`**: đổi `query_ohlcv` sang `LATERAL` join theo từng mã, ⛔ **đừng** thêm index trước khi đo (`Việc KHÔNG làm`).
4. ❗**Vẫn treo từ 2026-12-09, cần người quyết:** xoá `materials/stock-screener/login_api.txt` + `.env.debug.7z`, **và đổi mật khẩu QMV**. `.gitignore` và `.dockerignore` chặn được đường đi, nhưng hai file vẫn nằm trên đĩa.
5. ⚠️ Sau khi G1 mở, mọi thay đổi hình dạng bảng đều **đắt** (PostgreSQL ⛔ không có `ALTER TABLE … PARTITION BY`). ⇒ Việc gì về schema còn phân vân thì quyết **trước** bước 1.

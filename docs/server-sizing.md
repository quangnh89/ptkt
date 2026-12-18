# Định cỡ server

> Mua server nào, cài gì lên nó, tune gì. **Số**, không phải quy trình.
>
> Quy trình triển khai: [`deployment.md`](deployment.md) · Lộ trình và các cổng chặn: [`rollout-plan.md`](rollout-plan.md) · Luật nghiệp vụ: [`methodology-mapping.md`](methodology-mapping.md) · Dữ kiện bền: [`../memory/MEMORY.md`](../memory/MEMORY.md)
>
> ⭐ **Tốn bao nhiêu tiền: §10.** §1–§9 nói mua **cấu hình** nào; §10 là bảng dự toán bằng **đồng**, kèm hạn dùng của bảng giá.
>
> Tag nguồn gốc theo `AGENTS.md` §4.1: 🔬 **MEASURED** = đo được trên máy thật · ⚠️ **UNVERIFIED** = suy ra hoặc con số phổ thông, **chưa** kiểm · ✅ **REPO** = đọc từ code trong repo này.

---

## 0. Phạm vi, và ⛔ cái gì ngoài phạm vi

Bốn quyết định của người dùng, **2026-12-10**, định ra toàn bộ phạm vi file này:

| Chủ đề | Lựa chọn | Hệ quả cho định cỡ |
|---|---|---|
| Vị trí DB | **Cùng VPS, trong Docker** | App và PostgreSQL **chia nhau** RAM ⇒ §5 phải tune, ⛔ không để mặc định |
| Vùng | **Việt Nam** (HN hoặc HCM) | Gần CDN CafeF; ⚠️ lợi ích cụ thể chưa đo (§8) |
| Thị trường | **Chỉ VN** | 1.274 mã, ⛔ không tính crypto |
| QMV | **Watchlist ~50 mã**, ⛔ không toàn thị trường | 🔬 262,6 MB thay vì 6,53 GB — chênh **25×** |

Năm quyết định tiếp theo, **2026-12-15**, trả lời câu hỏi "PostgreSQL có nặng quá không":

| Chủ đề | Lựa chọn | Hệ quả cho định cỡ |
|---|---|---|
| Engine | **Giữ PostgreSQL**, ⛔ không đổi sang SQLite/DuckDB | Lý do ở §0.1 — là **kiến trúc**, ⛔ không phải dung lượng |
| DB của project cũ | **Bắt đầu sạch** | ⛔ Không cần chỗ cho dump của project cũ |
| Tune | **Hạ**, TimescaleDB thành tuỳ chọn | §5 — tiết kiệm **~770 MB** resident |
| Lưu trữ | ⭐ **Giữ đủ 5 năm trên đĩa**, giới hạn ở **đường đọc** | §2 — đỉnh `scan` 482 MB → ~150 MB |
| Tách khung thời gian | **LIST partition** theo `interval` | `ohlcv_1d` và `ohlcv_1w` là hai bảng vật lý |
| Khung thời gian | **1D + 1W**, ⛔ không 1M | ⚠️ 5 năm CafeF chỉ cho ~60 nến tháng/mã, **dưới** 52 chu kỳ của senkou B |

⛔ **Ngoài phạm vi:** nhiều server · load balancer · managed database · Kubernetes · replica · CDN. Hệ này có **một** người dùng và **một** bot; thêm tầng hạ tầng là thêm chỗ để sai, ⛔ không thêm năng lực.

### 0.1 ⭐ Trả lời thẳng: PostgreSQL có nặng không, và < 100 user thì sao?

**Không nặng, và số user ⛔ không liên quan.** Sáu kết luận, kiểm bằng code ngày 2026-12-15:

| # | Kết luận | Bằng chứng |
|---|---|---|
| 1 | ⛔ **Số user không ảnh hưởng tới định cỡ DB** | Người dùng Telegram ⛔ không kết nối tới database. Chỉ `bot`, `scheduler` và CLI kết nối ⇒ 100 user hay 1 user thì số kết nối **không đổi** |
| 2 | ⛔ **SQLite/DuckDB/MySQL bị loại vì kiến trúc, ⛔ không vì dung lượng** | Bảng §0.2 |
| 3 | ❗**"Lưu 200 nến" tái tạo đúng lỗi #3 của project cũ** | §0.3 |
| 4 | ⭐ **Nhưng giới hạn ở đường *đọc* thì lợi hơn cả phần retune** | §2, bảng "đọc nông / lưu sâu" |
| 5 | ❗`init_db` từng ⛔ **không chạy được** trên PostgreSQL thuần | Đã sửa 2026-12-15; §5 |
| 6 | ❗**Pool kết nối ⛔ không được cấu hình** | Đã sửa 2026-12-15; §5.1 |

**Chi phí thật của PostgreSQL ở quy mô này:** sau khi hạ tune (§5), server thường trú **~500 MB** thay vì ~1,3 GB. Đó là giá của `timestamptz`, `numeric` chính xác, `jsonb`, nhiều tiến trình cùng ghi, và `pg_dump`. ⇒ ⭐ **4 GB đủ cho production**, ⛔ không cần 8 GB nữa (§1).

### 0.2 ⛔ Vì sao không đổi sang một engine nhẹ hơn

| Engine | Lý do chặn |
|---|---|
| **SQLite** | **Một writer tại một thời điểm** — mà Phase 6–8 có `bot` **và** `scheduler` là hai container cùng ghi. Thêm: ⛔ không có `timestamptz` (mà ❗lỗi đắt nhất của project cũ đúng là lệch múi giờ: nến ngày lưu lệch 7 giờ), ⛔ không có `numeric` chính xác (mà engine này tính **tiền**) |
| **DuckDB** | **Chỉ một tiến trình mở được ở chế độ ghi** — giới hạn **thiết kế**, ⛔ không phải tham số tune |
| **MySQL/MariaDB** | ⛔ Không nhẹ hơn đáng kể; `jsonb` và ngữ nghĩa timezone đều kém hơn |

✅ **REPO**: schema dùng `jsonb` (6 cột), `timestamptz` (11 cột), `numeric` (nhiều cột giá/tiền), và `ON CONFLICT … LEAST/GREATEST` ⇒ đổi engine là **viết lại tầng dữ liệu**, ⛔ không phải đổi một chuỗi kết nối.

### 0.3 ❗Ichimoku cần 78 nến, nhưng gate của hệ này là 250

Phép tính Ichimoku **đúng**: tenkan 9 / kijun 26 / senkou B 52, senkou vẽ lùi 26 phiên ⇒ chuỗi phụ thuộc dài nhất là **78 nến**; ~100 nến là đủ cho một đám mây hoàn chỉnh.

Nhưng **lưu** 200 nến khác **đọc** 200 nến, và lưu 200 là một lỗi đã biết:

| Dữ kiện | Nguồn |
|---|---|
| `MIN_BARS_DAILY=250` là gate của **KT07**, ⛔ không rút ra từ công thức Ichimoku | ✅ REPO `.env.example`, dùng thật trong `ptkt/cli.py` |
| ❗Retention 300 ngày của project cũ ≈ **205 phiên**, đã bị ghi là lỗi vì thấp hơn gate 250 ⇒ **200 còn thấp hơn 205** | `../memory/MEMORY.md` |
| Phase 3 backtest: 5 năm CafeF đã chỉ cho **~8–17 giao dịch** ở kịch bản "vùng đáy". 200 nến ≈ **10 tháng** ⇒ backtest ⛔ không khả thi | [`rollout-plan.md`](rollout-plan.md) |
| KT07 Volume Profile `VALUE_AREA_ROWS=100` dựng profile qua nhiều tháng; vùng tích luỹ Wyckoff kéo dài hàng quý | ✅ REPO `.env.example` |

⇒ ⭐ **Lưu sâu, đọc nông.** Lịch sử đầy đủ nằm trên đĩa (~300 MB, rẻ); `query_ohlcv(lookback=N)` giới hạn **phía đọc** (RAM, đắt).

---

## 1. ⭐ Mua gì — câu trả lời ngắn

| | **Cấu hình G1** <br>(hôm nay → Phase 5) | **Cấu hình production** <br>(Phase 6 → 8, bot sống) |
|---|---|---|
| Việc nó chạy | `init-db`, `migrate`, backfill 1.270 phiên, `scan` thủ công | thêm bot Telegram 24/7, scheduler, tầng LLM |
| **vCPU** | **2** | **2** (4 nếu muốn dư, ⛔ không cần) |
| **RAM** | **4 GB** | ⭐ **4 GB** (8 GB nếu muốn dư) |
| **Đĩa** | **40 GB** NVMe/SSD | **80 GB** NVMe/SSD |
| OS | Ubuntu Server **24.04 LTS** | giống |
| Băng thông | bất kỳ gói nào ≥ 1 TB/tháng | giống (🔬 backfill chỉ tốn **19,1 MB**) |
| IPv4 public | 1 (chỉ để SSH) | giống |
| ⭐ **Giá thật** | ⚠️ **321.000 đ/tháng** tại Nhân Hòa, gói NVMe C — ✅ WEB 2026-12-18, **§10** | giống |

⭐ **Thay đổi 2026-12-15: production hạ từ 8 GB xuống 4 GB.** Hai việc làm nên điều đó, cộng lại **~1,1 GB**:

| Nguồn tiết kiệm | Mức | Ở đâu |
|---|---|---|
| Giới hạn đường đọc `lookback=250` ⇒ frame 169,7 MB → **~33 MB** | **~330 MB** phía ứng dụng | ✅ REPO `query_ohlcv(lookback=…)` |
| Hạ `shared_buffers` 1GB → 256MB (và bỏ hypertable) | **~770 MB** phía database | ✅ REPO `deploy/docker-compose.yml` |

⚠️ ⛔ **Không nói quá**: trong bốn tham số được hạ ở §5, chỉ `shared_buffers` là **resident thật**. Con số trung thực là **~770 MB**, ⛔ không phải tổng cả bốn dòng.

⚠️ **Vẫn có thể nâng.** Mọi nhà cung cấp VPS đều cho nâng RAM/CPU mà ⛔ không mất dữ liệu; nâng **đĩa** thì thường khó hơn. ⇒ Nếu phải tiết kiệm, tiết kiệm ở RAM, ⛔ **đừng** tiết kiệm ở đĩa (lý do ở §4).

⚠️ **UNVERIFIED**: hai con số trên là **số học** (cỡ frame pandas đo được × tỉ lệ dòng, và shared memory), ⛔ **không** phải quan sát trên một VPS. Lệnh đo ở §8.

---

## 2. RAM — bảng cộng, quy từ số đo

🔬 **MEASURED** 2026-12-10 trên Windows 11 / Python 3.11.9, RSS qua `K32GetProcessMemoryInfo`:

| Tầng | RSS |
|---|---|
| Python 3.11 trần | 14,8 MB |
| + pandas + numpy | 63,7 MB |
| + sqlalchemy, requests, typer, rich | 86,6 MB |
| + `import ptkt.cli` | **88,6 MB** ⇐ ⭐ **sàn của mọi lệnh `ptkt`** |

🔬 Toàn thị trường **1.274 mã × 1.270 phiên = 1.617.980 bar**:

| Trạng thái | Số |
|---|---|
| Frame, `symbol` kiểu `object` (cái `query_ohlcv` sinh ra hôm nay) | `memory_usage(deep=True)` = **169,7 MB** |
| Cả ba cột market/symbol/interval kiểu `object` | **351,8 MB** |
| Cùng frame, `symbol` kiểu `category` | **77,2 MB** |
| Prices kiểu `float32` | 49,5 MB |
| RSS khi đang giữ frame | ~371–380 MB |
| RSS sau khi tính Ichimoku toàn thị trường | 433,1 MB, **đỉnh 482,5 MB** ⇐ ⭐ **đỉnh của `ptkt scan`** |

⭐ **Một dòng `astype("category")` tiết kiệm ~90 MB**, và làm cả ba cột text thì ~270 MB. ⛔ Chưa làm — đó là việc của Phase 2, ghi lại ở đây vì nó là đòn bẩy RAM lớn nhất của cả hệ và nó **miễn phí**.

### ⭐ 2.1 Đọc nông / lưu sâu — đòn bẩy RAM lớn thứ hai, và nó **đã** được cài

Các số trên là của một `query_ohlcv` **không giới hạn**: nó đọc cả 1.270 phiên × 1.274 mã.

| | ⛔ Không `lookback` (trước 2026-12-15) | ⭐ `lookback=250` |
|---|---|---|
| Số dòng | 1.274 × 1.270 = **1.617.980** | 1.274 × 250 = **318.500** |
| Frame `memory_usage(deep=True)` | 🔬 **169,7 MB** | ⚠️ **~33 MB** (tỉ lệ) |
| Đỉnh RSS của `scan` | 🔬 **482,5 MB** | ⚠️ **~150 MB** (tỉ lệ) |

Lịch sử trên đĩa ⛔ **không** bị cắt: vẫn đủ 5 năm, ~300 MB (§4). Chỉ đường đọc bị giới hạn.

❗**Cài bằng window function, ⛔ không bằng phép trừ ngày.** `query_ohlcv` dùng `row_number() OVER (PARTITION BY market, symbol, interval ORDER BY ts DESC)`. Lý do: "250 **phiên** trước" ⛔ **không** bằng "250 **ngày lịch** trước" — thị trường VN có Tết và nhiều kỳ nghỉ. Một phép trừ ngày sẽ lấy **thiếu** nến đúng ở những mã có lịch sử ngắt quãng, và nó ⛔ **không báo lỗi**. `tests/test_db.py::test_lookback_counts_bars_not_days` ghim điều này.

⚠️ **UNVERIFIED, phải `EXPLAIN`**: window function này có dùng được index PK `(market, symbol, interval, ts)` để quét lùi hay phải đọc cả partition. Lệnh đo ở §8; phương án dự phòng nếu thấy seq scan là `LATERAL` join theo từng mã.

### Bảng cộng, cấu hình **4 GB** cho production (sau 2026-12-15)

| Thành phần | Thường trú | Đỉnh | Nguồn |
|---|---|---|---|
| Ubuntu 24.04 minimal + sshd | 250 MB | 400 MB | ⚠️ UNVERIFIED |
| Docker daemon + containerd | 120 MB | 200 MB | ⚠️ UNVERIFIED |
| PostgreSQL 17, `shared_buffers=256MB` | ~500 MB | 700 MB | suy từ §5 |
| `ptkt bot` (long polling, rảnh) | 90 MB | 250 MB | 🔬 sàn 88,6 MB |
| `ptkt scan`, `lookback=250` | — | **~150 MB** | ⚠️ tỉ lệ từ 🔬 482,5 MB |
| `ptkt ingest` một phiên | 150 MB | 250 MB | 🔬 sàn + một phiên |
| **Đỉnh đồng thời xấu nhất** | | **≈ 2,0 GB** | tổng cột "Đỉnh" — cùng cách cộng như bảng 8 GB cũ (4,6 GB) |
| **Còn lại cho page cache của DB** | | **≈ 2,0 GB** | ⭐ đủ giữ **toàn bộ** `ohlcv` trong RAM |

Dòng cuối ⛔ không phải phần dư thừa — nó là thứ làm `scan` nhanh. PostgreSQL đọc từ page cache của OS; với `ohlcv` ≈ 360 MB (§4), 2,0 GB dư nghĩa là **mọi** truy vấn lịch sử chạy từ RAM. ⭐ Hạ `shared_buffers` ⛔ **không** làm mất cache — nó **chuyển** cache từ PostgreSQL sang kernel, nơi nó dùng chung được với các tiến trình khác.

### Bảng cộng, cấu hình **4 GB** ở G1 (⛔ chưa có bot)

OS 0,6 GB + PostgreSQL ~0,5 GB + `ingest` 0,25 GB = **1,35 GB**, còn ~2,6 GB page cache. **Dư rộng rãi.**

### ⚠️ Khi nào vẫn nên mua 8 GB

Ba trường hợp, ⛔ không trường hợp nào là "hôm nay":

| Trường hợp | Vì sao |
|---|---|
| Có lệnh ⛔ **không** truyền `lookback` chạy định kỳ | `backtest` và `analyze` cố ý đọc đủ lịch sử ⇒ quay lại đỉnh 482 MB |
| QMV mở rộng ra toàn thị trường | 🔬 6,53 GB thay vì 262,6 MB (§4) |
| ⚠️ Nếu `EXPLAIN` cho thấy window function đọc cả partition | Thì phía DB cần nhiều page cache hơn |

### ❗Hai lớp chặn OOM vẫn giữ nguyên

Dù biên đã rộng hơn nhiều, ⛔ **không** gỡ hai lớp chặn — vì các con số làm nên biên đó là ⚠️ UNVERIFIED:

| Lớp | Ở đâu |
|---|---|
| `mem_limit` trên mọi service `ptkt` (⛔ **không** trên `db`) | ✅ REPO `deploy/docker-compose.yml`, ghim bởi `tests/test_deploy.py` |
| Swap 2 GB + `vm.swappiness=10` làm lưới an toàn | §6 |

⭐ Vì sao ⛔ **không** đặt `mem_limit` cho `db`: giới hạn cgroup của PostgreSQL làm kernel giết **backend bên trong** cgroup đó, thay vì để server tự quản buffer. Giới hạn app và để DB tự do là đúng chiều.

---

## 3. CPU — ⛔ không phải ràng buộc, và đây là bằng chứng

🔬 **MEASURED** 2026-12-10: Ichimoku ba đường (tenkan 9 / kijun 26 / senkou B 52) trên **toàn bộ** 1,62 M bar, **một core**: **0,59 s**. Máy đo có 28 core logic nhưng phép đo chỉ dùng một.

| Việc | Thời gian ước tính trên 1 vCPU VPS | Ghi chú |
|---|---|---|
| Ichimoku toàn thị trường | **~1,5–2 s** | ⚠️ UNVERIFIED hệ số 2–3× chậm hơn core máy dev |
| Dựng frame toàn thị trường | 🔬 0,4 s | |
| Backfill 1.270 phiên | **42–85 phút** | 🔬 — nhưng **I/O-bound**: ngủ 1–3 s giữa các request, CPU gần như rảnh |
| `ingest` một phiên | vài giây | giải nén 3 CSV ~1.274 dòng |

⇒ **2 vCPU đủ, có dư.** Thêm core ⛔ không làm gì nhanh hơn một cách đáng kể, vì pandas trong hệ này chạy đơn luồng.

⚠️ **Ngoại lệ duy nhất — backtest Phase 3.** Nhiều kịch bản × toàn thị trường × nhiều năm là việc **CPU-bound** thật. Nó chạy trên **máy dev** (28 core), ⛔ **không** trên VPS. Nếu một ngày bắt buộc chạy trên VPS thì nâng tạm lên 8 vCPU trong vài giờ rồi hạ — rẻ hơn mua thường trực. Ghi ở đây để Phase 3 ⛔ không bất ngờ.

---

## 4. Đĩa — và vì sao đệm phải lớn

| Mục | Cỡ | Nguồn |
|---|---|---|
| `ohlcv_1d`, 1,62 M dòng (heap + PK index) | ~**300 MB** | ⚠️ UNVERIFIED — tính ~150 B/dòng + index, xem §8 |
| `ohlcv_1w`, ~324 k dòng | ~**60 MB** | suy ra; ⭐ giờ **có ghi thật** qua `ptkt resample-weekly` |
| `qmv_bar` jsonb, **50 mã** × 1.270 phiên | ~**265 MB** trước TOAST | 🔬 **4,2 KB/dòng** |
| `signal`, `recommendation`, `run_log`, `llm_call` | ngân sách 500 MB | ⚠️ UNVERIFIED |
| WAL (`max_wal_size`) | 1–2 GB | §5 |
| Docker images (db + ptkt) | ~1,0 GB | §7 |
| `pg_dump` giữ 7 bản | ~1,5 GB | suy ra |
| OS + log + journald | ~5 GB | |
| **Tổng dùng thật** | **≈ 10–12 GB** | |

🔬 Nhắc lại con số làm nên quyết định "watchlist 50 mã": QMV toàn thị trường là **6,53 GB**, tức **~25× bảng `ohlcv`**. Một mã = 5,3 MB; 50 mã = 262,6 MB. Phạm vi watchlist giữ `qmv_bar` nhỏ hơn `ohlcv`.

### ❗Ba lý do đệm 40/80 GB, ⛔ không phải phòng hờ suông

1. ⭐⭐ **Mọi migration đổi primary key cần chỗ trống tạm bằng cỡ bảng.**
   ✅ REPO `ptkt/data/migrations/002_add_market_interval.sql` đổi primary key; `ALTER TABLE` kiểu đó cần một bản sao tạm. ⭐ Từ 2026-12-15, `002` là **legacy-only** (DB sạch được `init_db` tạo đúng ngay từ đầu), nhưng luật về chỗ trống thì vẫn đúng cho mọi migration **sau này**.
   ⇒ **Luật: trống ≥ 3× cỡ bảng trước khi chạy bất kỳ migration nào.**
   ⚠️ Nếu trỏ vào một DB **cũ** có hypertable nén, `002` dừng và yêu cầu `SELECT decompress_chunk(c, true) FROM show_chunks('ohlcv') c;` trước — giải nén làm dữ liệu phình ra, nên luật 3× càng cần.

2. **`pg_dump` bắt buộc trước mỗi migration** trên DB có dữ liệu thật (`rollout-plan.md` §5.2). Lần `migrate --apply` đầu tiên cũng là lần đầu code đó gặp một server thật.

3. ⚠️ **⛔ Không còn nén cột.** Từ 2026-12-15 đường mặc định là PostgreSQL thuần (§5) ⇒ mất nén cột của TimescaleDB. Ở 300 MB thì ⛔ không đáng kể — nhưng nó có nghĩa là cỡ đĩa **không** co lại theo thời gian. ⛔ Đừng tính cỡ đĩa theo một tỉ lệ nén không còn tồn tại.

---

## 5. Tune PostgreSQL — vì app và DB chia nhau RAM

⚠️ **UNVERIFIED**: ⛔ chưa có server nào để đo. Đây là **giá trị khởi điểm** theo quy ước PostgreSQL; §8 nói cách đo lại sau G1.

⭐ **Image là `postgres:17-alpine`, ⛔ không phải TimescaleDB.** Lý do: `ohlcv` được declarative LIST partition theo `interval`, và ⚠️ `create_hypertable` gần như chắc chắn ⛔ không nhận một bảng đã partitioned. ⇒ Chọn LIST partition **là** chọn PostgreSQL thuần (§5.2).

### 5.0 Bảng tune (giá trị 2026-12-15)

| Tham số | ⛔ Cũ (8 GB, Timescale) | ⭐ **Mới (4 GB)** | Vì sao |
|---|---|---|---|
| `shared_buffers` | `1GB` | **`256MB`** | ⭐ Tiết kiệm **768 MB**, **resident thật**. Page cache của OS làm phần còn lại (§2) |
| `effective_cache_size` | `2GB` | **`1GB`** | ⭐ chỉ là **gợi ý cho planner**, ⛔ không cấp phát thật |
| `work_mem` | `16MB` | **`8MB`** | ❗per-sort-node × connection ⇒ tiết kiệm **worst-case**, ⛔ không phải resident |
| `maintenance_work_mem` | `256MB` | **`128MB`** | dùng bởi `CREATE INDEX`, `VACUUM` |
| `max_connections` | `25` | **`25`** ⛔ giữ nguyên | ❗Xem §5.1 — hạ xuống 10 là **sai** |
| `max_wal_size` | `1GB` | `1GB` | backfill ghi theo lô lớn |
| `wal_compression` | `on` | `on` | |
| `max_worker_processes` | `4` | `4` | |
| `max_parallel_workers` | `2` | `2` | ⛔ không để parallel scan ăn hết 2 vCPU |
| `timescaledb.max_background_workers` | `4` | ⛔ **bỏ hẳn** | ❗Tham số này ⛔ **không tồn tại** trên PostgreSQL thuần ⇒ server **từ chối khởi động**. `tests/test_deploy.py::test_no_timescale_parameters_are_passed_to_postgres` ghim |
| `timezone` | `UTC` | `UTC` | ⭐ **bắt buộc** — xem §6 |

✅ REPO: các giá trị này đang nằm trong `command:` của service `db` ở `deploy/docker-compose.yml`.

⭐ **Vì sao đặt qua `command:` chứ ⛔ không mount `postgresql.conf`:** giá trị **nhìn thấy được trong một file được commit**, nên một code review đọc được chúng; và ⛔ không có file nào để sai quyền sở hữu.

### 5.1 ❗`max_connections` — con số tôi đã **rút lại**

Đề xuất ban đầu là hạ `max_connections` 25 → 10. ❗**Sai, và sẽ gây sự cố production.**

🔬 `ptkt/data/db.py` trước 2026-12-15 gọi `create_engine(db_url, future=True)` — ⛔ **không** cấu hình pool. Mặc định `QueuePool` của SQLAlchemy là `pool_size=5, max_overflow=10` = **15 kết nối mỗi tiến trình**. Ba tiến trình (`bot`, `scheduler`, CLI) ⇒ trần **45** > 25 > 10. Hạ xuống 10 sẽ cho `FATAL: sorry, too many clients already`.

⭐ **Cách đúng: đặt pool tường minh và nhỏ ở *phía ứng dụng*, rồi giữ `max_connections` ở mức rộng hơn trần đó.**

| | Giá trị | Ở đâu |
|---|---|---|
| `pool_size` | **2** | ✅ REPO `ptkt/data/db.py`, hằng `POOL_SIZE` |
| `max_overflow` | **3** | ✅ REPO, hằng `POOL_MAX_OVERFLOW` |
| Trần mỗi tiến trình | 5 | |
| Trần 3 tiến trình | **15** | ⭐ **< 25** ⇒ còn biên cho `psql` thủ công và `pg_dump` |
| `pool_pre_ping` | **`True`** | ❗Bắt buộc với bot 24/7: kết nối nằm im qua đêm bị cắt, truy vấn **đầu tiên** sau đó fail |
| `pool_recycle` | **3600 s** | Chủ động thay kết nối trước khi hạ tầng cắt nó |

✅ `tests/test_deploy.py::test_the_server_allows_more_connections_than_the_pools_can_open` đọc `POOL_SIZE`/`POOL_MAX_OVERFLOW` từ code **và** `max_connections` từ compose, rồi khẳng định `3 × (POOL_SIZE + POOL_MAX_OVERFLOW) < max_connections`. ⇒ Sửa một trong hai nơi mà quên nơi kia thì test fail, ⛔ không phải production fail.

### 5.2 ⭐ alpine — luật áp cho PostgreSQL **ngược** với luật áp cho Python

❗Rất dễ áp nhầm, nên ghi rõ ở đây:

| Image | alpine? | Vì sao |
|---|---|---|
| **PostgreSQL** (`postgres:17-alpine`) | ✅ **OK** | PostgreSQL là C, build từ nguồn cho musl, ⛔ không có vấn đề wheel |
| **Python** (`python:3.11-slim`) | ⛔ **KHÔNG** | pandas/numpy ⛔ **không có wheel musl** ⇒ pip phải build từ nguồn: image phình to, build hàng chục phút, và dễ hỏng |

⇒ `deploy/Dockerfile` dùng `-slim`; `deploy/docker-compose.yml` dùng `-alpine`. ⛔ **Đừng** "thống nhất" hai cái này.

### 5.3 ⚠️ Mất gì khi bỏ TimescaleDB

| Mất | Đánh giá |
|---|---|
| Nén cột (`compress_after`) | Ở 300 MB thì ⛔ không đáng kể (§4) |
| `time_bucket`, `first()`, `last()`, `locf` | 🔬 `grep` toàn bộ `ptkt/` ngày 2026-12-15: ⛔ **không có chỗ nào dùng**. Resample tuần làm bằng pandas (`ptkt/data/resample.py`) |
| Chunk tự động theo thời gian | Thay bằng LIST partition theo `interval` — ⛔ **không** cùng trục, nhưng ở quy mô này phân vùng theo thời gian ⛔ không mua được gì |

⭐ **Giữ lại, cố ý**: `has_timescaledb()`, `_retention_or_exit`, và hai file `001`/`002` (đã đổi nhãn **legacy-only**). Chúng rẻ, đã có test, và bảo vệ trường hợp ai đó trỏ `DATABASE_URL` vào một DB cũ có retention policy 300 ngày.

### Hai thứ ⛔ không được tune

| Thứ | Vì sao |
|---|---|
| ⛔ **Retention policy** | ❗Project cũ gắn `add_retention_policy(..., '300 days')` lên **cả** `ohlcv` và `signal`. 300 ngày lịch ≈ **205 bar**, dưới `MIN_BARS_DAILY=250` của chính hệ này ⇒ dữ liệu bị xoá trước khi đủ để tính. `migrate --apply` **gỡ** policy đó và `ptkt db-status` kiểm lại. |
| ⛔ **`fsync=off`** | Nó làm backfill nhanh hơn và làm mất dữ liệu khi VPS reboot bất thường. Backfill chạy **một lần**, 42–85 phút; ⛔ không đáng. |

---

## 6. Cài gì lên host (Ubuntu Server 24.04 LTS)

⚠️ **UNVERIFIED**: toàn bộ mục này chưa chạy lần nào. Lệnh cụ thể ở [`deployment.md`](deployment.md).

| Việc | Ghi chú |
|---|---|
| **Docker Engine + plugin `compose`** từ **apt repo chính thức của Docker** | ⛔ **Không** dùng `docker.io`/`docker-compose` của distro: cần **Compose v2** cho `depends_on.condition` và `profiles`; bản v1 Python ⛔ không có hai thứ đó |
| **`ufw`: chỉ mở 22** | ⭐⭐ **5432 ⛔ KHÔNG BAO GIỜ ra Internet** |
| ❗**Docker tự ghi iptables và đi vòng qua ufw** | ⇒ một port đã `publish` thì ufw ⛔ **không** chặn được. Đây là lý do `deploy/docker-compose.yml` ⛔ không có `ports:` cho `db` chút nào, và `tests/test_deploy.py` ghim điều đó |
| SSH: chỉ key, `PasswordAuthentication no` | + `fail2ban` |
| `unattended-upgrades` | chỉ security update |
| **Swap 2 GB**, `vm.swappiness=10` | ⭐ lưới an toàn chống OOM (§2), ⛔ **không** phải để dùng thường xuyên — swap làm PostgreSQL chậm thảm |
| ⚠️ `vm.overcommit_memory=2` và tắt THP | Khuyến nghị của PostgreSQL. ⚠️ UNVERIFIED tương tác với Docker trên 24.04 ⇒ đặt **sau** khi hệ chạy ổn, và đo lại, ⛔ không đặt mù từ đầu |
| **Giờ host: UTC** | ⭐ Mọi mốc phiên đi qua `LOCAL_TZ`; ⛔ không bao giờ dựa vào giờ host |
| Giới hạn `journald` (`SystemMaxUse=1G`) | log Docker đã bị giới hạn ở compose; đây là nửa còn lại |
| Thêm user vận hành vào group `docker` | ⚠️ Ghi rõ: **`docker` group ≈ root** — ai vào được group này thì mount được `/` vào một container |
| ⛔ **Không** cài Python, pandas, PostgreSQL, pgAdmin lên host | Tất cả trong container. Host chỉ có Docker, ssh, ufw, fail2ban |

### ⛔ Không cài pgAdmin

Project cũ có một service `pgadmin` mở port 5050 (`materials/kt06/screener/db/docker-compose.yml`). Nó là một web UI có đăng nhập, nằm cạnh database, trên một máy có IP public. `psql` qua SSH tunnel làm được mọi việc mà ⛔ không thêm một bề mặt tấn công.

---

## 7. Cỡ image

| Image | Cỡ | Nguồn |
|---|---|---|
| ⭐ **`postgres:17-alpine`** (hiện dùng) | ~**100 MB** | ⚠️ UNVERIFIED — ⛔ không pull được ở đây |
| ⛔ `timescale/timescaledb:2.24.0-pg17` (đã bỏ) | ~400 MB | ⚠️ UNVERIFIED |
| `ptkt` runtime | ~**280 MB** | ⚠️ UNVERIFIED — tính: `python:3.11-slim` ~130 MB + site-packages ~150 MB |

⭐ Đổi image database tiết kiệm thêm ~**300 MB đĩa** (⛔ không phải RAM) — một hệ quả phụ, ⛔ không phải lý do đổi. Lý do thật là §5.2.

🔬 **MEASURED** 2026-12-10, `.venv/Lib/site-packages` = **189 MB**; lớn nhất: pandas 45 · **ccxt 39** · numpy 21 + numpy.libs 13 · sqlalchemy 12 · pip 9 · pygments 7 · cryptography 7.

⭐ **`ccxt` đã bị bỏ khỏi dependency lõi** (✅ REPO `pyproject.toml`, extra `crypto`): 🔬 ⛔ không file nào trong `ptkt/` hay `tests/` import nó, và crypto là **Phase 10**. Giữ nó nghĩa là mỗi image mang thêm **39 MB** cho code chưa tồn tại. `tqdm` cũng bị bỏ (⛔ không ai import; `rich` đã có progress). `tests/test_packaging.py` ghim cả hai quyết định.

🔬 **Build context**: **275 MB** nếu ⛔ không có `.dockerignore` (`.venv` 207, `materials` 36, `.git` 32) so với ~3 MB source thật. Nhưng ⭐ **lý do chính của `.dockerignore` là bảo mật, ⛔ không phải cỡ** — xem §9.

---

## 8. ⚠️ Những con số **chưa đo được**, kèm lệnh đo

⛔ Đừng tin các con số ⚠️ UNVERIFIED ở trên hơn mức chúng đáng. Đây là cách biến chúng thành 🔬 MEASURED, **sau khi G1 mở**:

| Chưa biết | Lệnh đo | Ảnh hưởng tới |
|---|---|---|
| ⭐⭐ **Window function `lookback` có dùng được index PK không** | `EXPLAIN (ANALYZE, BUFFERS) SELECT … row_number() OVER (PARTITION BY market, symbol, interval ORDER BY ts DESC) …` — tìm `Index Scan Backward`. ❗Nếu thấy `Seq Scan` thì đổi sang `LATERAL` join theo từng mã | §1, §2.1 |
| ⭐ **Cỡ từng partition** | `SELECT relname, pg_size_pretty(pg_total_relation_size(oid)) FROM pg_class WHERE relname IN ('ohlcv_1d','ohlcv_1w');` | §4 |
| ⚠️ **`create_hypertable` có thật sự từ chối bảng đã partitioned không** | Trên một DB bỏ đi: `CREATE TABLE t (…) PARTITION BY LIST (interval); SELECT create_hypertable('t','ts');` — ghi lại lỗi. Đây là tiền đề của cả quyết định §5.2, và nó **chưa được kiểm** | §5.2, §5.3 |
| Cỡ thật `ohlcv_1d` trên đĩa | `SELECT pg_size_pretty(pg_total_relation_size('ohlcv_1d'));` | §4 |
| TOAST nén `qmv_bar.raw` được bao nhiêu | `SELECT pg_total_relation_size('qmv_bar');` sau 50 mã | §4 |
| ⭐ RSS thật của `ptkt scan` **có và không có** `lookback` | `docker stats --no-stream` khi đang scan — chạy **cả hai** để kiểm con số 482 MB → 150 MB | §1, §2.1 |
| Cỡ image thật | `docker images ptkt:local` và `docker image inspect` | §7 |
| `shared_buffers` có đúng không | `SELECT * FROM pg_stat_bgwriter;` + `pg_buffercache` | §5 |
| ⚠️ VPS Việt Nam có nhanh/khác gì với CDN CafeF | `ptkt probe-source <ngày>` trên VPS, so thời gian với máy dev | §1 |
| ⚠️ Rate-limit của CafeF | 🔬 2026-12-09: sau ~31 request liên tiếp host **tạm không tới được** (cả `ptkt` **và** `curl` timeout, `http_code 000`), rồi bình thường lại. ⚠️ Là rate-limit hay sự cố mạng thì **chưa biết** ⇒ lượt backfill đầu đặt `CAFEF_REQUEST_DELAY_SEC=3` | §3 |
| ⭐⭐ **CafeF công bố zip của phiên lúc mấy giờ** | `ptkt probe-source` lặp từ ~15:00 ICT cho tới khi trả `yes`, **3 phiên**, lấy mốc muộn nhất + biên an toàn | Toàn bộ scheduler |

❗Dòng cuối là lý do `deploy/systemd/` ⛔ **không có** timer cho `ingest`. Một giờ đoán cho ra một job "chạy thành công mà ⛔ không tải được gì" — tệ hơn là ⛔ không có job. `rollout-plan.md` §5.1.

---

## 9. ⛔ Ba thứ tuyệt đối không làm

| | ⛔ Không | Vì sao |
|---|---|---|
| 1 | **Không publish 5432** | Docker đi vòng qua ufw (§6). `deploy/docker-compose.yml` ⛔ không có `ports:` cho `db`; cần tunnel thì copy `docker-compose.override.yml.example`, nó bind **`127.0.0.1`** |
| 2 | **Không build image mà ⛔ không có `.dockerignore`** | ⭐⭐ `.gitignore` ⛔ **không** áp dụng cho build context của Docker. ❗`materials/stock-screener/login_api.txt` chứa **capture đăng nhập thật** (`UserName=`, `Password=`, `ASP.NET_SessionId`) và `.env.debug.7z` là archive các file env. Git từ chối chúng **chỉ vì** `.gitignore`; `docker build` ⛔ không đọc file đó. ⇒ Credential đi thẳng vào một layer của image, và một image dễ bị push lên registry hơn repo này |
| 3 | **Không bake secret vào image** | `.env` đến lúc **chạy** qua `env_file`, chmod 600 trên VPS. ✅ REPO `tests/test_deploy.py` ghim rằng Dockerfile ⛔ không `COPY` `.env` |

⚠️ **Việc đang treo, cần người quyết** (⛔ agent không tự làm): xoá `materials/stock-screener/login_api.txt` và `materials/stock-screener/.env.debug.7z` khỏi đĩa, **và đổi mật khẩu QMV**. `.dockerignore` và `.gitignore` chặn được đường đi, nhưng hai file vẫn nằm đó.

---

## 10. Chi phí thật — dự toán tại một nhà cung cấp cụ thể

> ⚠️⚠️ **Giá đọc ngày 2026-12-18.** Bảng giá là dữ kiện **mau hỏng nhất** trong cả repo này.
> ⛔ **Đừng tin các con số dưới đây sau 2027-06-18** — mở lại URL ở §10.1 và đọc giá hiện hành.
> §1–§9 trả lời "mua **cấu hình** nào"; mục này trả lời "tốn **bao nhiêu tiền**".

### 10.1 Nguồn giá

✅ **WEB** 2026-12-18 — bốn trang đã thật sự được mở:

| Nguồn | URL | Dùng để |
|---|---|---|
| Nhân Hòa — **NVMe** Cloud VPS | [nhanhoa.com/may-chu/vps-nvme.html](https://nhanhoa.com/may-chu/vps-nvme.html) | ⭐ dòng được chọn |
| Nhân Hòa — **SSD** Cloud VPS | [nhanhoa.com/may-chu/may-chu-ao-vps.html](https://nhanhoa.com/may-chu/may-chu-ao-vps.html) | ❗dòng phải tránh (§10.2) |
| Hetzner — Cost-Optimized | [hetzner.com/cloud/cost-optimized](https://www.hetzner.com/cloud/cost-optimized/) | mốc giá quốc tế |
| VPSTTT — bảng giá | [vpsttt.com/bang-gia-dich-vu](https://vpsttt.com/bang-gia-dich-vu/) | mặt bằng giá VN |

⚠️ **Tỷ giá là giả định, ⛔ không phải dữ kiện:** 1 USD ≈ **26.500 đ**, 1 EUR ≈ **28.000 đ**. 🔬 ⛔ Tôi **không** tra tỷ giá ngày 2026-12-18 ⇒ mọi con số quy đổi dưới đây mang tag ⚠️ **UNVERIFIED**. Con số USD/EUR mới là con số gốc.

### 10.2 ❗Cái bẫy: Nhân Hòa có **hai** dòng VPS, và dòng đắt hơn thì yếu hơn

| Dòng | Gói | Cấu hình | Giá/tháng |
|---|---|---|---|
| SSD Cloud VPS | D | 4 core / **3 GB** / 60 GB **SSD** | **549.000 đ** |
| ⭐ **NVMe** Cloud VPS | **C** | 3 core / **4 GB** / 55 GB **NVMe** | **321.000 đ** |

⇒ Dòng SSD đòi **thêm 228.000 đ/tháng** (**2,74 triệu đ/năm**) để đưa **ít RAM hơn** và đĩa **chậm hơn**.

❗Trang `may-chu-ao-vps.html` là trang tìm thấy trước khi tìm ra trang NVMe, và nó ⛔ **không** nói rằng có một dòng rẻ hơn. ⇒ ⭐ **Luật: luôn đối chiếu *cả hai* dòng trước khi đặt.**

### 10.3 ⭐ Gói được chọn: **NVMe Cloud VPS C**

| Yêu cầu của §1 | NVMe C | |
|---|---|---|
| ≥ 2 vCPU | 3 core | ✅ dư — §3: CPU ⛔ không phải ràng buộc |
| **4 GB RAM** | **4 GB ở mức cơ sở** | ✅ khớp đúng, ⛔ **không** phụ thuộc khuyến mãi |
| ≥ 40 GB | 55 GB NVMe | ✅ dư — §4: dùng thật ~10–12 GB |
| Việt Nam | ✅ WEB: FPT / CMC / Viettel, TIER 3 | ✅ — quyết định 2026-12-10 |

❗**⛔ Đừng chọn gói B ("Phổ biến", 225.000 đ):** nó chỉ có **2,5 GB** ở mức cơ sở — **dưới** sàn 4 GB của chính §1. ⚠️ Phần RAM tặng thêm (+0,5 GB cho A/B, +1 GB cho C–F) **chỉ có khi cam kết từ 12 tháng** ⇒ ⛔ **đừng tính nó vào năng lực**; coi nó là tiền thưởng, ⛔ không phải cấu hình.

### 10.4 Bảng dự toán — hạ tầng

| Khoản | Đơn giá | /tháng | /năm | Nguồn |
|---|---|---|---|---|
| VPS NVMe Cloud C | 321.000 đ/tháng | 321.000 | 3.852.000 | ✅ WEB |
| ⚠️ VAT 10% — trang ⛔ **không nói** đã gồm chưa | | 32.100 | 385.200 | ⚠️ UNVERIFIED |
| Backup off-site — `rsync` bản dump về máy dev | tự làm | **0** | **0** | §10.6 |
| Domain + chứng chỉ TLS | ⛔ **không cần** | **0** | **0** | §10.6 |
| Telegram Bot API | miễn phí | 0 | 0 | ✅ REPO Phase 6 |
| Nguồn dữ liệu CafeF | miễn phí, ⛔ không đăng nhập | 0 | 0 | ✅ REPO `vn_cafef.py` |
| **Cộng hạ tầng** | | **353.100 đ** | **4.237.200 đ** | |

### 10.5 ❗Bảng dự toán — Claude API, khoản **ngang tiền server**

⚠️ **UNVERIFIED** — đơn giá lấy từ bảng cached trong skill `claude-api` (cached 2026-11-03), ⛔ trang pricing **chưa được mở**: `claude-opus-5-5` = **$4,00**/MTok vào · **$20,00**/MTok ra · cache đọc **$0,20**/MTok.

⚠️ Giả định tải: **20 lượt/ngày** (push + DM), mỗi lượt ~3.000 token system (ổn định, cache được) + ~800 token thẻ JSON + ~600 token đầu ra ⇒ ~600 lượt/tháng. ⛔ Chưa có lượt nào chạy thật — Phase 7.

| Thành phần mỗi lượt | Token | Đơn giá | $/lượt |
|---|---|---|---|
| System prompt, đọc từ cache | 3.000 | $0,20/MTok | 0,00060 |
| Đầu vào mới (thẻ JSON + câu hỏi) | 800 | $4,00/MTok | 0,00320 |
| Đầu ra | 600 | $20,00/MTok | **0,01200** |
| **Cộng** | | | **$0,0158** |

| Kịch bản | Điều kiện | $/tháng | ⚠️ đ/tháng | ⚠️ đ/năm |
|---|---|---|---|---|
| ⭐ **Cache `ttl: "1h"`** | phải đặt **tường minh** | $9,5 | ~252.000 | ~3.020.000 |
| ⚠️ **Cache ⛔ không trúng** | cache mặc định **5 phút** | $16,3 | ~432.000 | ~5.180.000 |

⭐⭐ **Hai kết luận, cả hai là quyết định *kỹ thuật* chứ ⛔ không phải quyết định mua sắm:**

1. ❗**Cache mặc định 5 phút gần như ⛔ không bao giờ trúng ở tần suất này.** 20 lượt/ngày nghĩa là trung bình **72 phút** giữa hai lượt. ⇒ Đặt `cache_control: {"type": "ephemeral", "ttl": "1h"}` tiết kiệm ⚠️ **~180.000 đ/tháng** — **nhiều hơn** chênh lệch giữa hai gói VPS. ⭐ Kiểm bằng `usage.cache_read_input_tokens`: bằng 0 qua nhiều lượt nghĩa là cache ⛔ không hoạt động.
2. **Token đầu ra chiếm 76% chi phí mỗi lượt** ($0,0120 / $0,0158). ⇒ Đòn bẩy là **độ dài bản tin**, ⛔ **không** phải độ dài system prompt. Rút ngắn system prompt là tối ưu nhầm chỗ.

⚠️ Nếu một ngày đổi sang model rẻ hơn (`claude-haiku-5-5`: $0,10/$0,50 per MTok) thì khoản này xuống dưới ⚠️ ~20.000 đ/tháng. ⛔ **Không** khuyến nghị đổi — ✅ REPO `memory/MEMORY.md` chốt `claude-opus-5-5`, và đổi model là quyết định của **người**. Ghi ở đây chỉ để biết biên độ.

### 10.6 Vì sao ba dòng trong §10.4 bằng 0

| Khoản | Vì sao 0 đ |
|---|---|
| **Domain + TLS** | ✅ REPO: bot Telegram dùng **long polling** — kết nối đi **ra ngoài**. ⛔ Không webhook, ⛔ không HTTPS vào, ⛔ không domain. Đây cũng chính là lý do ⛔ **không bao giờ** phải publish một port nào (§9) |
| **Backup off-site** | ✅ REPO `deploy/backup.sh` ghi `pg_dump -Fc` vào `./backups`, giữ 7 bản ≈ 1,5 GB — vừa trong 55 GB. ❗Nhưng bản backup **nằm cùng đĩa với dữ liệu gốc thì ⛔ không phải backup**. ⇒ `rsync` về máy dev Windows: **0 đ**, và là off-site thật |
| **Telegram + CafeF** | Cả hai miễn phí và ⛔ không cần đăng nhập |

### 10.7 ⭐ Cách rẻ hơn cho Phase 2–5

Phase 2–5 ⛔ **chưa có bot** — chỉ có lệnh CLI chạy rồi thoát. §2 tính ngân sách G1 chỉ **1,35 GB**:

| Giai đoạn | Gói | đ/tháng |
|---|---|---|
| G1 → Phase 5 | NVMe **B** (2 core / 2,5 GB / 40 GB) | 225.000 |
| Phase 6 → 8 (bot sống 24/7) | nâng lên NVMe **C** | 321.000 |

⇒ Tiết kiệm **96.000 đ/tháng** suốt Phase 2–5.

⚠️ **Hai điều kiện, cả hai chưa xác minh:** 2,5 GB **dưới** sàn 4 GB của §1 (chạy được ở G1 nhưng ⛔ không còn biên); và trang ⛔ **không nói** có nâng gói **tại chỗ** mà ⛔ không mất dữ liệu hay không. ⇒ ⛔ **Chỉ** chọn đường này nếu hỏi xác nhận được câu hỏi #4 ở §10.9.

### 10.8 Giá này đắt hay rẻ — và phần đắt đang mua cái gì

| Nhà cung cấp | Cấu hình | ⚠️ đ/tháng |
|---|---|---|
| ⭐ Nhân Hòa NVMe C | 3 core / 4 GB / 55 GB NVMe | 321.000 |
| ❗Nhân Hòa SSD D | 4 core / 3 GB / 60 GB SSD | 549.000 |
| VPSTTT (mặt bằng VN) | 4 vCPU / 4 GB / 40 GB NVMe | ~308.000 |
| Hetzner CX23 (Đức / Phần Lan / **Singapore**) | 2 vCPU / 4 GB / 40 GB NVMe | ~168.000 (€5,99) |

⇒ **Nhân Hòa ngang mặt bằng VN**, và ⚠️ **đắt gần gấp đôi** so với quốc tế.

❗**Phải nói thẳng:** quyết định "đặt ở Việt Nam" (§0, 2026-12-10) dựa trên lý do *"gần CDN CafeF"* — mà §8 ghi rõ lợi ích đó ⚠️ **chưa bao giờ được đo**. 🔬 Tải trọng thật là **một file 19,1 MB mỗi ngày**; độ trễ gần như ⛔ không có vai trò. ⇒ Phần đắt gấp đôi đang mua **ba thứ khác**:

| Mua được gì | Đánh giá |
|---|---|
| Thanh toán VND, hoá đơn VAT, hỗ trợ tiếng Việt | ✅ thật, và ⛔ không đo được bằng số |
| ⭐⭐ Rủi ro CafeF chặn hoặc giới hạn **IP nước ngoài** | ⚠️ **chưa đo** — nhưng 🔬 2026-12-09 đã gặp host tạm không tới được sau ~31 request **ngay từ IP trong nước** (§8). Từ IP nước ngoài có thể tệ hơn. ⇒ Đây là lý do **mạnh nhất** để ở VN |
| Độ trễ tới CDN CafeF | ⛔ gần như vô nghĩa với 1 file/ngày |

### 10.9 ⭐⭐ Đề xuất: biến quyết định thuê thành một **phép đo**

✅ WEB: Nhân Hòa cam kết **hoàn tiền trong 30 ngày**. Đó đúng là công cụ để đóng mọi dấu ⚠️ ở trên mà ⛔ không đặt cược vào con số nào chưa đo:

| # | Bước | Vì sao |
|---|---|---|
| 1 | Thuê **NVMe C**, trả **theo tháng** | ⛔ **Đừng** cam kết 12 tháng chỉ để lấy 1 GB tặng thêm — xem §10.3 |
| 2 | Tuần đầu: mở **cổng G1** ([`deployment.md`](deployment.md) §2, 11 bước) | Đây là lần đầu `deploy/` gặp một máy thật |
| 3 | Chạy **ba phép đo** ở §8, nhất là `EXPLAIN (ANALYZE, BUFFERS)` | Tiền đề chưa kiểm của quyết định "đọc nông" (§2.1) |
| 4 | Đo **steal time** của vCPU dùng chung: `vmstat 1`, cột `st` | ⚠️ Chưa ai biết — §3 giả định 1 core VPS chậm hơn core dev 2–3× |
| 5 | Lặp `ptkt probe-source` từ IP Nhân Hòa | Đóng dấu ⚠️ lớn nhất ở §10.8 |
| 6 | Số đẹp → cam kết 12 tháng. Số xấu → **đòi hoàn tiền trong 30 ngày** | |

⇒ ⭐ Trình tự này đặt **cam kết tiền** **sau** **phép đo**, đúng nguyên tắc vận hành của cả repo.

### 10.10 ⚠️ Phải hỏi nhà cung cấp **trước khi** đặt

Trang web ⛔ **không** trả lời sáu câu này:

| # | Câu hỏi | Vì sao nó chặn |
|---|---|---|
| 1 | ⭐ Dòng NVMe có template **Ubuntu Server 24.04 LTS** không? | §6 yêu cầu **cứng**. ✅ WEB: trang SSD liệt kê Ubuntu 18.04–26.04; trang NVMe ⛔ **không** nhắc Ubuntu |
| 2 | 321.000 đ **đã gồm VAT** chưa? | Chênh **385.200 đ/năm** (§10.4) |
| 3 | Có phí khởi tạo không? Tối thiểu bao nhiêu tháng? | Trang ⛔ không nói cả hai |
| 4 | Nâng RAM/CPU **tại chỗ**, ⛔ không mất dữ liệu, được không? | Quyết định cả phương án §10.7 |
| 5 | Băng thông dòng NVMe là bao nhiêu? | ✅ WEB: trang SSD ghi "unlimited", trang NVMe ⛔ **không ghi** |
| 6 | "Daily backup" đã gồm trong giá, hay là dịch vụ **Cloud Backup** tính riêng? | Nếu riêng thì §10.4 thiếu một dòng |

### 10.11 Tổng dự toán

| | /tháng | /năm |
|---|---|---|
| Hạ tầng (§10.4) | 353.100 đ | 4.237.200 đ |
| Claude API, cache 1h (§10.5) | ⚠️ ~252.000 đ | ⚠️ ~3.020.000 đ |
| ⭐ **Tổng cơ sở** | **~605.000 đ** | **~7.257.000 đ** |
| ⚠️ *Tổng thận trọng — cache ⛔ chưa tối ưu* | *~785.000 đ* | *~9.420.000 đ* |
| ⭐ *Tổng giai đoạn đầu — gói B, ⛔ chưa có bot (§10.7)* | *~247.500 đ* | *~2.970.000 đ* |

⚠️ **Hai khoản ⛔ chưa tính, vì ⛔ không biết:**

| Khoản | Trạng thái |
|---|---|
| Thuê bao **QMV** (Phase 9) | ⚠️ Người dùng **đã có tài khoản** (✅ REPO: có capture đăng nhập trong `materials/`), nhưng ⛔ không rõ gói trả phí hay miễn phí |
| **VNOrderFlow** (Phase 9) | ⚠️ Chưa khảo sát |

---

## 11. Lịch sử của file này

| Ngày | Thay đổi |
|---|---|
| 2026-12-10 | Tạo file. Thay thế bảng "Hạ tầng" ở `rollout-plan.md` §5.2, vốn chỉ nói "image nào, DB nào" mà ⛔ không trả lời "mua gì". Mọi số 🔬 MEASURED đo trong cùng ngày trên Windows 11 / Python 3.11.9; ⚠️ mọi số về PostgreSQL và Docker là **tính toán**, vì ⛔ không có docker và ⛔ không có DB nào trên máy phát triển |
| 2026-12-18 | Thêm **§10 "Chi phí thật"** (đẩy "Lịch sử" từ §10 thành §11; ⛔ §0–§9 giữ nguyên số vì nhiều file trỏ vào chúng, và §7 tự trỏ tới §9). Trước đó §1 mang tên "Mua gì" mà ⛔ **không có một con số đồng nào**. ❗Phát hiện khi khảo giá: Nhân Hòa có **hai** dòng VPS, và dòng SSD đắt hơn **2,74 triệu đ/năm** mà cấu hình **yếu hơn** dòng NVMe (§10.2). ⭐ Khoản **Claude API ngang tiền server** (§10.5), và cache mặc định 5 phút ⛔ **không trúng** ở tần suất ~20 lượt/ngày. ⚠️ ⛔ Chưa thuê gì, ⛔ chưa thanh toán gì — §10.9 đề xuất đặt cam kết tiền **sau** phép đo, dùng cửa sổ hoàn tiền 30 ngày |
| 2026-12-15 | Trả lời câu hỏi "PostgreSQL có nặng không" (§0.1–§0.3). **Production hạ 8 GB → 4 GB** (§1). Thêm §2.1 "đọc nông / lưu sâu". Hạ tune và đổi sang `postgres:17-alpine` (§5.0), thêm §5.1 pool kết nối, §5.2 luật alpine, §5.3 mất gì khi bỏ Timescale. §8 thêm ba phép đo, trong đó phép đo `EXPLAIN` cho window function là **quan trọng nhất**. ⚠️ ⛔ Không phép đo nào mới được chạy: `docker` và `make` vẫn ⛔ không có trên máy này ⇒ ⛔ **chưa một câu `PARTITION OF` nào chạm một server PostgreSQL** |

# Định cỡ server

> Mua server nào, cài gì lên nó, tune gì. **Số**, không phải quy trình.
>
> Quy trình triển khai: [`deployment.md`](deployment.md) · Lộ trình và các cổng chặn: [`rollout-plan.md`](rollout-plan.md) · Luật nghiệp vụ: [`methodology-mapping.md`](methodology-mapping.md) · Dữ kiện bền: [`../memory/MEMORY.md`](../memory/MEMORY.md)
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

⛔ **Ngoài phạm vi:** nhiều server · load balancer · managed database · Kubernetes · replica · CDN. Hệ này có **một** người dùng và **một** bot; thêm tầng hạ tầng là thêm chỗ để sai, ⛔ không thêm năng lực.

---

## 1. ⭐ Mua gì — câu trả lời ngắn

| | **Cấu hình G1** <br>(hôm nay → Phase 5) | **Cấu hình production** <br>(Phase 6 → 8, bot sống) |
|---|---|---|
| Việc nó chạy | `init-db`, `migrate`, backfill 1.270 phiên, `scan` thủ công | thêm bot Telegram 24/7, scheduler, tầng LLM |
| **vCPU** | **2** | **2** (4 nếu muốn dư, ⛔ không cần) |
| **RAM** | **4 GB** | **8 GB** |
| **Đĩa** | **40 GB** NVMe/SSD | **80 GB** NVMe/SSD |
| OS | Ubuntu Server **24.04 LTS** | giống |
| Băng thông | bất kỳ gói nào ≥ 1 TB/tháng | giống (🔬 backfill chỉ tốn **19,1 MB**) |
| IPv4 public | 1 (chỉ để SSH) | giống |

⭐ **Vì sao RAM nhảy 4 → 8 GB:** ⛔ **không** phải vì engine nặng hơn. Ở G1 chỉ có **một** lệnh CLI chạy rồi thoát. Ở Phase 6 có **ba** tiến trình cùng sống: bot (thường trú), scheduler (thường trú, định kỳ bung ra bằng `scan`), và PostgreSQL. §2 là bảng cộng.

⚠️ **Có thể bắt đầu bằng 4 GB rồi nâng.** Mọi nhà cung cấp VPS đều cho nâng RAM/CPU mà ⛔ không mất dữ liệu; nâng **đĩa** thì thường khó hơn. ⇒ Nếu phải tiết kiệm, tiết kiệm ở RAM, ⛔ **đừng** tiết kiệm ở đĩa (lý do ở §4).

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

### Bảng cộng, cấu hình **8 GB**

| Thành phần | Thường trú | Đỉnh | Nguồn |
|---|---|---|---|
| Ubuntu 24.04 minimal + sshd | 250 MB | 400 MB | ⚠️ UNVERIFIED |
| Docker daemon + containerd | 120 MB | 200 MB | ⚠️ UNVERIFIED |
| TimescaleDB, `shared_buffers=2GB` | 2,4 GB | 3,0 GB | suy từ §5 |
| `ptkt bot` (long polling, rảnh) | 90 MB | 250 MB | 🔬 sàn 88,6 MB |
| `ptkt scan` toàn thị trường | — | **500 MB** | 🔬 đỉnh 482,5 MB |
| `ptkt ingest` một phiên | 150 MB | 250 MB | 🔬 sàn + một phiên |
| **Đỉnh đồng thời xấu nhất** | | **≈ 4,6 GB** | |
| **Còn lại cho page cache của DB** | | **≈ 3,0 GB** | ⭐ đủ giữ **toàn bộ** `ohlcv` trong RAM |

Dòng cuối ⛔ không phải phần dư thừa — nó là thứ làm `scan` nhanh. PostgreSQL đọc từ page cache của OS; với `ohlcv` ≈ 300 MB (§4), 3 GB dư nghĩa là **mọi** truy vấn lịch sử chạy từ RAM.

### Bảng cộng, cấu hình **4 GB** (G1, ⛔ chưa có bot)

OS 0,6 GB + PostgreSQL `shared_buffers=1GB` ≈ 1,4 GB + `ingest` 0,25 GB = **2,25 GB**, còn ~1,7 GB page cache. **Đủ**, kể cả cho một `scan` thủ công (0,5 GB).

### ❗4 GB chạy được production nhưng **sát**

Nếu `scan` (500 MB) trùng đúng lúc bot và PostgreSQL ở đỉnh: 0,6 + 1,8 + 0,25 + 0,5 = **3,15 GB** trên 4 GB. Còn ~850 MB. Một truy vấn `work_mem` xấu là đủ để OOM killer chạy — và **OOM killer có thể chọn PostgreSQL**, vì nó là tiến trình to nhất.

⇒ Hai lớp chặn, cả hai đã có trong artifact:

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
| `ohlcv` 1D, 1,62 M dòng (heap + PK index) | ~**300 MB** | ⚠️ UNVERIFIED — tính ~150 B/dòng + index, xem §8 |
| `ohlcv` 1W, ~324 k dòng (nếu ghi) | ~60 MB | suy ra |
| `qmv_bar` jsonb, **50 mã** × 1.270 phiên | ~**265 MB** trước TOAST | 🔬 **4,2 KB/dòng** |
| `signal`, `recommendation`, `run_log`, `llm_call` | ngân sách 500 MB | ⚠️ UNVERIFIED |
| WAL (`max_wal_size`) | 1–2 GB | §5 |
| Docker images (db + ptkt) | ~1,0 GB | §7 |
| `pg_dump` giữ 7 bản | ~1,5 GB | suy ra |
| OS + log + journald | ~5 GB | |
| **Tổng dùng thật** | **≈ 10–12 GB** | |

🔬 Nhắc lại con số làm nên quyết định "watchlist 50 mã": QMV toàn thị trường là **6,53 GB**, tức **~25× bảng `ohlcv`**. Một mã = 5,3 MB; 50 mã = 262,6 MB. Phạm vi watchlist giữ `qmv_bar` nhỏ hơn `ohlcv`.

### ❗Ba lý do đệm 40/80 GB, ⛔ không phải phòng hờ suông

1. ⭐⭐ **Migration `002` cần chỗ trống tạm bằng cỡ dữ liệu giải nén.**
   ✅ REPO `ptkt/data/migrations/002_add_market_interval.sql` đổi primary key. Nếu hypertable đã có chunk nén, nó **dừng** và yêu cầu:
   ```sql
   SELECT decompress_chunk(c, true) FROM show_chunks('ohlcv') c;
   ```
   Giải nén xong thì dữ liệu phình ra, rồi `ALTER TABLE` cần thêm bản sao tạm.
   ⇒ **Luật: trống ≥ 3× cỡ hypertable trước khi chạy bất kỳ migration nào.**

2. **`pg_dump` bắt buộc trước mỗi migration** trên DB có dữ liệu thật (`rollout-plan.md` §5.2). Lần `migrate --apply` đầu tiên cũng là lần đầu code đó gặp một server thật.

3. ⚠️ **`compress_after => 365 days`** (✅ REPO `ptkt/data/db.py`) ⇒ dữ liệu của **năm đầu chưa được nén**. ⛔ Đừng tính cỡ đĩa theo tỉ lệ nén mà bạn chưa đo.

---

## 5. Tune PostgreSQL — vì app và DB chia nhau RAM

⚠️ **UNVERIFIED**: ⛔ chưa có server nào để đo. Đây là **giá trị khởi điểm** theo quy ước PostgreSQL; §8 nói cách đo lại sau G1.

| Tham số | 4 GB | 8 GB | Vì sao |
|---|---|---|---|
| `shared_buffers` | `1GB` | `2GB` | 25 % RAM — quy ước PostgreSQL |
| `effective_cache_size` | `2GB` | `5GB` | ⭐ chỉ là **gợi ý cho planner**, ⛔ không cấp phát thật |
| `work_mem` | `16MB` | `32MB` | ❗nhân với **số node sort × số connection** ⇒ để thấp |
| `maintenance_work_mem` | `256MB` | `512MB` | dùng bởi `CREATE INDEX`, `decompress_chunk` |
| `max_connections` | `25` | `25` | ⛔ không có web app; mặc định 100 là lãng phí |
| `max_wal_size` | `1GB` | `2GB` | backfill ghi theo lô lớn |
| `wal_compression` | `on` | `on` | |
| `max_worker_processes` | `4` | `6` | |
| `max_parallel_workers` | `2` | `2` | ⛔ không để parallel scan ăn hết 2 vCPU |
| `timescaledb.max_background_workers` | `4` | `8` | mặc định **16** là quá nhiều cho 2 vCPU |
| `timezone` | `UTC` | `UTC` | ⭐ **bắt buộc** — xem §6 |

✅ REPO: giá trị **4 GB** đang nằm trong `command:` của service `db` ở `deploy/docker-compose.yml`. Nâng lên 8 GB thì sửa đúng các dòng đó (file có comment liệt kê giá trị 8 GB).

⭐ **Vì sao đặt qua `command:` chứ ⛔ không mount `postgresql.conf`:** giá trị **nhìn thấy được trong một file được commit**, nên một code review đọc được chúng; và ⛔ không có file nào để sai quyền sở hữu.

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
| `timescale/timescaledb:2.24.0-pg17` | ~400 MB | ⚠️ UNVERIFIED — ⛔ không pull được ở đây |
| `ptkt` runtime | ~**280 MB** | ⚠️ UNVERIFIED — tính: `python:3.11-slim` ~130 MB + site-packages ~150 MB |

🔬 **MEASURED** 2026-12-10, `.venv/Lib/site-packages` = **189 MB**; lớn nhất: pandas 45 · **ccxt 39** · numpy 21 + numpy.libs 13 · sqlalchemy 12 · pip 9 · pygments 7 · cryptography 7.

⭐ **`ccxt` đã bị bỏ khỏi dependency lõi** (✅ REPO `pyproject.toml`, extra `crypto`): 🔬 ⛔ không file nào trong `ptkt/` hay `tests/` import nó, và crypto là **Phase 10**. Giữ nó nghĩa là mỗi image mang thêm **39 MB** cho code chưa tồn tại. `tqdm` cũng bị bỏ (⛔ không ai import; `rich` đã có progress). `tests/test_packaging.py` ghim cả hai quyết định.

🔬 **Build context**: **275 MB** nếu ⛔ không có `.dockerignore` (`.venv` 207, `materials` 36, `.git` 32) so với ~3 MB source thật. Nhưng ⭐ **lý do chính của `.dockerignore` là bảo mật, ⛔ không phải cỡ** — xem §9.

---

## 8. ⚠️ Những con số **chưa đo được**, kèm lệnh đo

⛔ Đừng tin các con số ⚠️ UNVERIFIED ở trên hơn mức chúng đáng. Đây là cách biến chúng thành 🔬 MEASURED, **sau khi G1 mở**:

| Chưa biết | Lệnh đo | Ảnh hưởng tới |
|---|---|---|
| Cỡ thật `ohlcv` trên đĩa | `SELECT * FROM hypertable_detailed_size('ohlcv');` | §4 |
| Tỉ lệ nén TimescaleDB | `SELECT * FROM hypertable_compression_stats('ohlcv');` | §4 |
| TOAST nén `qmv_bar.raw` được bao nhiêu | `SELECT pg_total_relation_size('qmv_bar');` sau 50 mã | §4 |
| RSS thật của `ptkt scan` trên Linux | `docker stats --no-stream` khi đang scan | §2 |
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

## 10. Lịch sử của file này

| Ngày | Thay đổi |
|---|---|
| 2026-12-10 | Tạo file. Thay thế bảng "Hạ tầng" ở `rollout-plan.md` §5.2, vốn chỉ nói "image nào, DB nào" mà ⛔ không trả lời "mua gì". Mọi số 🔬 MEASURED đo trong cùng ngày trên Windows 11 / Python 3.11.9; ⚠️ mọi số về PostgreSQL và Docker là **tính toán**, vì ⛔ không có docker và ⛔ không có DB nào trên máy phát triển |

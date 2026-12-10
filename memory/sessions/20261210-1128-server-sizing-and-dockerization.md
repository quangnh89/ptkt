---
status: done
started: 2026-12-10 11:28
goal: Viết tài liệu định cỡ server và bộ artifact Docker chạy được, đồng thời sửa lỗi đóng gói làm `ptkt migrate` vỡ trong container
---

# Session: định cỡ server + Docker hoá

## Mục tiêu

Người dùng đọc `docs/rollout-plan.md` (viết ở lượt trước, cùng ngày) và chỉ ra hai lỗ hổng:

1. ⛔ **Không có tài liệu định cỡ server** — §5.2 nói "image nào, DB nào" nhưng ⛔ không nói **mua gì**: mấy vCPU, mấy GB RAM, mấy GB đĩa, cài gì lên host.
2. ⛔ **Thiếu phần Docker hoá** — `README.md:104` tự nhận "Chưa có `deploy/docker-compose.yml` (đó là Phase 8). Tạm thời dùng file này", tức một snippet dán trong README; ⛔ không có Dockerfile, ⛔ không có `.dockerignore`.

⇒ Hôm nay ⛔ **không có cách nào chạy `ptkt` ở đâu khác ngoài `.venv` của máy này.**

## Trạng thái khi bắt đầu

Session log trước: [`20261210-1027-review-fixes-and-rollout-plan.md`](20261210-1027-review-fixes-and-rollout-plan.md) — `status: done`, 22 phát hiện review đã sửa, test 115 → **168**, `docs/rollout-plan.md` được tạo.

Trên đĩa khi bắt đầu lượt này:

| Thứ | Trạng thái |
|---|---|
| `ptkt/` — config, CafeF, db, ingest, resample, cli | ✅ chạy được, 168 test pass |
| `docs/` | 2 file: `methodology-mapping.md`, `rollout-plan.md` |
| `deploy/` | ⛔ **không tồn tại** |
| `Dockerfile`, `.dockerignore`, `Makefile` | ⛔ **không tồn tại** |
| `.env` | tồn tại nhưng **rỗng** (🔬 0 dòng) ⇒ ⛔ không có `DATABASE_URL` |
| `docker` trên máy này | ⛔ **không có** (🔬 `command -v docker` → rỗng) |
| Cổng **G1** (tầng ghi DB chạy thật) | ⛔ **ĐÓNG** |

### Bốn quyết định của người dùng, 2026-12-10

| Chủ đề | Lựa chọn |
|---|---|
| Mức Docker | **Artifact chạy được + tài liệu** (⛔ không phải tài liệu suông) |
| Vị trí DB | **Cùng VPS, trong Docker** — một server duy nhất |
| Vùng VPS | **Việt Nam** — gần CDN của CafeF |
| Phạm vi định cỡ | **VN + watchlist QMV (~50 mã)** |

### Số đo làm nền, 🔬 MEASURED 2026-12-10 (Windows 11, Python 3.11.9)

| Phép đo | Kết quả |
|---|---|
| RSS Python trần → +pandas/numpy → +sqlalchemy/requests/typer/rich → +`ptkt.cli` | 14,8 → 63,7 → 86,6 → **88,6 MB** |
| Frame toàn thị trường 1.274 mã × 1.270 phiên = 1.617.980 bar, `symbol` kiểu `object` | **169,7 MB** |
| Cùng frame, `symbol` kiểu `category` | **77,2 MB** ⇒ một `astype` tiết kiệm ~90 MB |
| RSS sau khi tính Ichimoku toàn thị trường | **433,1 MB**, đỉnh **482,5 MB** |
| Ichimoku 3 đường toàn thị trường, 1 core | **0,59 s** (máy đo 28 core logic) |
| 1 record QMV 150 field, JSON compact | **3.771 B** ⇒ ≈ **4,2 KB/dòng** |
| QMV 50 mã × 1.270 phiên / 1.274 mã × 1.270 phiên | **262,6 MB** / **6,53 GB** |
| `.venv/Lib/site-packages` | **189 MB**; pandas 45, **ccxt 39**, numpy 21+13, sqlalchemy 12 |
| Build context ⛔ không có `.dockerignore` | **275 MB** (`.venv` 207, `materials` 36, `.git` 32) |
| Backfill 1.270 request | 42,3 / 63,5 / 84,7 min @ delay 1/2/3 s; tải về **19,1 MB** |

### ❗Một lỗi đóng gói thật, đã xác nhận trước khi sửa

🔬 **MEASURED** 2026-12-10, `setuptools build_py` trên repo nguyên trạng:

```
so file .sql duoc dong goi: 0
tong so file: 11
file khong phai .py: (khong co)
```

⇒ `db.migration_sql()` đọc file qua `importlib.resources.files("ptkt.data.migrations")`, nhưng `pyproject.toml` ⛔ không khai `package-data` ⇒ trong image build bằng `pip install .` (⛔ không `-e`), **`ptkt migrate` raise vì ⛔ không tìm thấy file SQL**. Lỗi vô hình trên máy dev vì máy dev dùng `pip install -e .`.

## Kế hoạch

Kế hoạch đầy đủ: `C:\Users\quangnh14\.claude\plans\d-a-v-o-project-ang-majestic-thacker.md` (⚠️ ngoài repo ⇒ ⛔ không survive một bản clone; vì thế các quyết định đáng giữ được chép vào đây và vào `docs/`).

| Phần | Việc |
|---|---|
| **A** | `docs/server-sizing.md` — hai cấu hình (G1 4 GB / production 8 GB), bảng RAM quy từ số đo, CPU, đĩa, tune PostgreSQL, cài gì lên host Ubuntu 24.04, cỡ image, và những con số ⚠️ chưa đo kèm **lệnh đo** |
| **B** | `.dockerignore` · `deploy/Dockerfile` (multi-stage, `python:3.11-slim`, non-root) · `deploy/docker-compose.yml` (db + ptkt, `condition: service_healthy`, `profiles` cho bot/scheduler, ⛔ không publish 5432) · override example · systemd unit + backup timer · `deploy/backup.sh` · `Makefile` |
| **C** | Sửa `pyproject.toml`: thêm `package-data` cho `*.sql`; chuyển `ccxt` sang extra `crypto`, bỏ `tqdm` (⛔ không file nào import hai thứ này) |
| **D** | `tests/test_packaging.py` + `tests/test_deploy.py` — vì ⛔ không build được image, test trên văn bản artifact là lớp bảo vệ duy nhất. Thêm `pyyaml` vào extra `dev` để **parse** compose thật chứ ⛔ không grep chuỗi |
| **E** | Nối lại tài liệu ⛔ không nhân bản: `rollout-plan` §5 thành con trỏ · `README.md` §3b xoá snippet tạm · `docs/deployment.md` là runbook · cập nhật `memory/MEMORY.md` tại chỗ |

## Việc KHÔNG làm trong lượt này

- ⛔ Không chạm Phase 2: ⛔ không Ichimoku, ⛔ không ATR, ⛔ không tín hiệu nào.
- ⛔ Không implement `bot` hay `scheduler` — compose chỉ **để chỗ** sau `profiles`.
- ⛔ Không viết systemd timer cho `ingest`: giờ chạy phụ thuộc phép đo "CafeF công bố zip lúc mấy giờ", mà phép đo đó ⛔ chưa làm (`docs/rollout-plan.md` §5.1). ⛔ **Không đoán một giờ.**
- ⛔ Không gọi QMV, ⛔ không backfill thật 1.270 phiên.
- ⛔ Không tối ưu `astype("category")` cho `query_ohlcv` — việc của Phase 2; lượt này chỉ **ghi lại** con số.
- ⛔ Không xoá `materials/stock-screener/login_api.txt` và `.env.debug.7z` — quyết định của **người**.
- ⛔ Không commit, ⛔ không push, ⛔ không mở PR (`AGENTS.md` §6).

## Kết quả

### Phép kiểm đã chạy

| # | Phép kiểm | Kết quả |
|---|---|---|
| 1 | `.venv/Scripts/python.exe -m pytest tests/ -p no:cacheprovider` | ✅ **207 passed** in 1,68 s (bắt đầu lượt: 168) |
| 2 | `.venv/Scripts/python.exe -m ruff check .` | ✅ All checks passed! |
| 3 | ⭐ `setuptools build_py` **trước** khi sửa | 🔬 **0** file `.sql` / 11 file tổng · `file khong phai .py: (khong co)` |
| 3b | ⭐ `setuptools build_py` **sau** khi sửa | 🔬 **3** file `.sql`: `001_drop_retention.sql`, `002_add_market_interval.sql`, `003_new_tables.sql` · 14 file tổng |
| 4 | `pyproject.toml` sau khi dọn | core = pandas, numpy, SQLAlchemy, psycopg[binary], python-dotenv, requests, typer, rich · `crypto = ["ccxt>=4.4"]` · `dev` thêm `PyYAML>=6.0` · `package-data = {"ptkt.data.migrations": ["*.sql"]}` |
| 5 | `python -m ptkt.cli --version` · `ptkt migrate` (dry-run) | ✅ `ptkt 0.1.0` · exit **0**, in cả ba file SQL ⇒ ⛔ không hồi quy sau khi đổi `pyproject.toml` |
| 6 | `grep` snippet compose tạm trong `README.md` | ✅ **0** — đã xoá hẳn (`timescale_data`, `thay-doi-mat-khau-nay`) |
| 7 | `git diff --stat` | 6 file sửa, **+233 / −56**; **8** đường dẫn mới untracked |

### ❗Lỗi thật đã tìm và sửa: file `.sql` ⛔ không được đóng gói

🔬 **0 → 3**. Chi tiết và lý do nó vô hình: đã promote sang `memory/MEMORY.md`, section "❗File migration `.sql` từng KHÔNG được đóng gói". Tóm lại: `pyproject.toml` thiếu `package-data`, nên `ptkt migrate` sẽ **raise** trong mọi image build bằng `pip install .`; máy dev dùng `pip install -e .` nên ⛔ không bao giờ thấy.

⭐ **Một lớp lỗi riêng đáng ghi nhớ: thứ chỉ sai ở bản install không-editable.** ⛔ Không test nào chạy trên máy dev bắt được nó, bất kể viết bao nhiêu test. Nên bản sửa có **hai** lớp ghim, cố ý ở hai nơi khác nhau:
- `tests/test_packaging.py` ghim khai báo trong `pyproject.toml`.
- `deploy/Dockerfile` tự kiểm **lúc build**, so số file trong source tree với số file trong bản install — ⛔ không hardcode con số 3, nên thêm `004_*.sql` thì vẫn đúng.

### File đã tạo

| File | Nội dung |
|---|---|
| `docs/server-sizing.md` | 10 section: phạm vi · ⭐ mua gì (2 vCPU / 4 GB / 40 GB cho G1; 8 GB / 80 GB cho production) · bảng cộng RAM · CPU ⛔ không phải ràng buộc · đĩa + luật "trống ≥ 3× hypertable" · tune PostgreSQL cho 4 và 8 GB · cài gì lên host · cỡ image · ⚠️ con số chưa đo **kèm lệnh đo** · ⛔ ba thứ tuyệt đối không làm |
| `docs/deployment.md` | Runbook 8 section: ⚠️ §0 nói thẳng chưa có dòng nào từng chạy · chuẩn bị VPS (lệnh cụ thể) · ⭐ 9 bước mở G1 kèm tiêu chí từng bước · gỡ lỗi · backup + ⭐ diễn tập restore · systemd · nâng cấp · ⛔ cái gì chưa triển khai được và vì sao |
| `.dockerignore` | ⭐ Lý do số một là **bảo mật**, ⛔ không phải cỡ |
| `deploy/Dockerfile` | Multi-stage, `python:3.11-slim`, non-root uid 10001, cài `tzdata`, `ENTRYPOINT ["ptkt"]`, + bước tự kiểm `.sql` |
| `deploy/docker-compose.yml` | `db` + `ptkt` (+ `bot`/`scheduler` sau `profiles: ["prod"]`) |
| `deploy/docker-compose.override.yml.example` | Mở 5432 ra **`127.0.0.1`** cho SSH tunnel từ máy Windows |
| `deploy/backup.sh` | `pg_dump -Fc`, giữ 7 bản, ghi `.part` trước rồi `mv` |
| `deploy/systemd/` | `ptkt.service` + `ptkt-backup.service`/`.timer`. ⛔ **Không** có timer `ingest` |
| `Makefile` | `image · up · down · ps · logs · smoke · init · migrate · migrate-apply · status · ingest · probe · shell · backup · test · lint` |
| `tests/test_packaging.py` | 7 test |
| `tests/test_deploy.py` | 32 test |

### Quyết định đáng giữ

1. **Mỗi dòng của compose sửa một lỗi *thật* của project cũ**, ⛔ không phải "best practice" chung:

| Thiết kế | Lỗi nó sửa |
|---|---|
| `depends_on: {db: {condition: service_healthy}}` | `materials/stock-screener/docker-compose.yml` dùng `depends_on: - db` dạng list — ⛔ **không** đợi DB sẵn sàng; hai service khác trong file đó ⛔ không có `depends_on` nào |
| Named volume `ptkt_pgdata` | Project cũ bind `./timescaledb/timescaledb_data` ⇒ lệ thuộc UID host; comment `# chown -R 5050:5050` trong `materials/kt06/screener/db/docker-compose.yml` là vết tích |
| `healthcheck` đọc `$POSTGRES_USER`/`$POSTGRES_DB` từ env | Project cũ hardcode `--username=stockadmin --dbname=stockdata` ⇒ đổi giá trị là unhealthy mãi mãi |
| `logging.max-size: 10m` mọi service | Project cũ ⛔ không giới hạn ⇒ log Docker phình tới hết đĩa, và đĩa đầy thì PostgreSQL dừng |
| Multi-stage + non-root | `materials/stock-screener/docker/Dockerfile.screener` 5 dòng, một stage, pip và chương trình chạy dưới **root** |

2. ⭐⭐ **`.gitignore` ⛔ KHÔNG áp dụng cho build context của Docker.** Đây là phát hiện quan trọng nhất về mặt bảo mật trong lượt này. `materials/stock-screener/login_api.txt` (capture đăng nhập thật) và `.env.debug.7z` bị git từ chối **chỉ vì** `.gitignore`; `docker build` ⛔ không đọc file đó ⇒ credential đi thẳng vào một layer của image, và một image dễ bị push lên registry hơn repo này. ⇒ `.dockerignore` là một luật bảo mật, ⛔ không phải tối ưu cỡ.

3. **`mem_limit` trên app nhưng ⛔ KHÔNG trên `db`.** Giới hạn cgroup của PostgreSQL làm kernel giết backend **bên trong** cgroup đó thay vì để server tự quản buffer. Trên 4 GB, một `scan` không giới hạn (🔬 đỉnh 482,5 MB) có thể làm OOM killer chọn **PostgreSQL** vì nó là tiến trình to nhất.

4. **⛔ Không có timer `ingest`, cố ý** — và `tests/test_deploy.py::test_there_is_no_ingest_timer` ghim sự **vắng mặt** đó kèm lý do, để lượt sau ⛔ không đọc nó thành sơ suất. Giờ chạy phụ thuộc phép đo "CafeF công bố zip lúc mấy giờ" (chưa làm); một giờ đoán cho ra job "thành công mà ⛔ không tải gì", tệ hơn ⛔ không có job.

5. **`bot`/`scheduler` khai sẵn sau `profiles: ["prod"]`** thay vì ⛔ không khai. Hai lệnh đó exit 2 hôm nay; có profile nghĩa là `docker compose up -d` ⛔ không khởi động chúng, nhưng hình dạng deploy đọc được ngay. Trung thực hơn là viết sẵn rồi để container crash-loop trên VPS.

6. **`ccxt` và `tqdm` ra khỏi dependency lõi.** `ccxt` → extra `crypto` (Phase 10), `tqdm` bỏ hẳn. ⚠️ `psycopg` **vẫn ở lõi** dù ⛔ không ai import: SQLAlchemy nạp nó từ URL.

7. **`PyYAML` vào extra `dev` để *parse* compose chứ ⛔ không grep chuỗi.** File đó ⛔ không chạy được trên máy này; nếu cũng ⛔ không parse được thì nó ⛔ **không có phép kiểm nào**.

## Correction

1. ❗**Tôi lặp lại đúng sai lầm Correction #2 của lượt trước.** `test_base_image_is_slim_and_not_alpine` assert `"alpine" not in dockerfile` — và fail, vì comment của chính Dockerfile **cố ý nói về** alpine để giải thích vì sao ⛔ không dùng nó. ⇒ Sửa thành assert trên các dòng `FROM`, vốn là chỗ **duy nhất** quyết định base image, và ghi lý do vào docstring của test. ⭐ Bài học, lần thứ hai: **assert sự *vắng mặt* của một chuỗi trong văn bản là phép kiểm giòn** — nó fail trên tài liệu của chính quyết định nó bảo vệ.

2. ⚠️ **`pip wheel` ⛔ không chạy được** trong `.venv` này: `invalid command 'bdist_wheel'` (package `wheel` chưa cài), và bỏ `--no-build-isolation` thì phải tải qua mạng — lệnh đó **bị từ chối**. ⇒ Chuyển sang `setuptools build_py`, thuần offline và trả lời đúng câu hỏi "cái gì được đóng gói". Kế hoạch ghi `pip wheel`; cách làm thật là `build_py`.

3. ❗**Makefile của tôi nói quá, và tôi đã sửa.** Header ban đầu viết "`make test` và `make lint` là hai target duy nhất có output quan sát được". 🔬 Nhưng `command -v make` → **rỗng**: `make` cũng ⛔ không có trên máy này. ⇒ **Chưa một target nào trong file đó từng chạy.** Sửa header cho đúng: cái đã kiểm là *các lệnh mà recipe bọc lại* (chạy trực tiếp), cộng việc mọi dòng recipe bắt đầu bằng tab. Thêm `test_every_makefile_recipe_line_starts_with_a_tab` vì đó là lỗi duy nhất mà editor gây ra âm thầm, và `make` ⛔ không có ở đây để bắt nó.

4. **Con số test trong tài liệu ban đầu sai.** Tôi viết "206 test" và "13 bất biến"/"20 phép kiểm" ở 6 chỗ trước khi thêm test Makefile. 🔬 Số thật: **207 test**, `tests/test_deploy.py` thu được **32**, `tests/test_packaging.py` **7**. Đã sửa cả 6 chỗ và `grep` lại để chắc ⛔ không còn sót.

5. Kế hoạch ghi `docs/server-sizing.md` có 10 mục đánh số A1–A8; file thật dùng §0–§10 để khớp kiểu đánh số của `docs/rollout-plan.md`. Các tham chiếu chéo trong `deploy/` và `README.md` đã trỏ đúng số mục của file thật.

6. ❗**Dữ kiện `.gitignore:38` trong `MEMORY.md` lại sai — lần thứ hai, và lần này do chính tôi.** Tôi thêm 7 dòng vào `.gitignore` nên 🔬 `git check-ignore -v` giờ trả dòng **45**. ⇒ Sửa tại chỗ, nhưng ⛔ **không** thay bằng con số mới: dữ kiện giờ nêu **nội dung luật** (`/materials/stock-screener`) cộng lệnh để tự kiểm, và một cảnh báo ⛔ đừng ghi số dòng của `.gitignore` nữa. ⭐ Bài học: **số dòng của một file hay bị sửa thì ⛔ không phải một dữ kiện bền** — nó là thứ tự nó mục rữa.

## Chưa xác minh / chưa làm

⭐ **Mục quan trọng nhất của log này.**

### ⛔ Chưa chạy một lần nào

🔬 **MEASURED** 2026-12-10: `command -v docker` → **rỗng**; `command -v make` → **rỗng**; số key trong `.env` → **0**.

| Thứ | Trạng thái |
|---|---|
| `deploy/Dockerfile` | ⛔ **chưa từng được build** |
| `deploy/docker-compose.yml` | ⛔ **chưa từng được `up`** |
| `.dockerignore` | ⛔ **chưa từng được Docker đọc** |
| `deploy/backup.sh` | ⛔ **chưa từng chạy** |
| `deploy/systemd/*` | ⛔ **chưa từng được install** |
| `Makefile` | ⛔ **chưa một target nào chạy**, kể cả `make test` |
| Bước tự kiểm `.sql` trong Dockerfile | ⛔ chưa chạy (nó nằm trong một stage build) — ⚠️ cú pháp `find`/`test` của nó chưa được shell nào thực thi |

### ⚠️ Mọi con số về PostgreSQL và Docker là **tính toán**, ⛔ không phải đo

`docs/server-sizing.md` §5 (tune), §4 (cỡ `ohlcv` trên đĩa), §7 (cỡ image), và các dòng RAM của OS/Docker daemon ở §2 đều ⚠️ **UNVERIFIED**. §8 của file đó liệt kê **chín** con số như vậy **kèm lệnh đo** từng cái.

### ⚠️ Những điều cụ thể ⛔ chưa kiểm được

1. ⚠️ `python:3.11-slim` có sẵn `tzdata` hay không — ⛔ không pull được image. Dockerfile cài vô điều kiện, đúng ở cả hai trường hợp, nhưng ⚠️ **chưa chứng minh được `ZoneInfo("Asia/Ho_Chi_Minh")` chạy trong container**.
2. ⚠️ `--only-binary=pandas,numpy,psycopg,psycopg-binary` có đúng cú pháp pip và có wheel cho `linux/amd64` hay không.
3. ⚠️ `pg_restore` một hypertable TimescaleDB 2.24 có cần `timescaledb_pre_restore()`/`post_restore()` hay không ⇒ **diễn tập restore là việc bắt buộc của Phase 8**, ⛔ không để dành.
4. ⚠️ `docker compose run` có tự bật profile `cli` hay không — `Makefile` truyền `--profile cli` tường minh để ⛔ không phụ thuộc điều đó.
5. ⚠️ Mức tiết kiệm của **cả cây phụ thuộc** khi bỏ `ccxt`: 🔬 chỉ đo được **39 MB** của chính nó, chưa đo phần dependency riêng (cryptography, aiohttp…). Đo bằng `pip install --dry-run --report -`.
6. ⚠️ VPS Việt Nam có thật sự nhanh/khác gì với CDN CafeF.
7. ⭐⭐ **CafeF công bố zip của phiên lúc mấy giờ** — vẫn chưa đo, và vẫn là thứ chặn toàn bộ scheduler.

### ⛔ Việc cố ý không làm, ⛔ không phải sơ suất

- ⛔ Không implement `bot`/`scheduler`; chúng chỉ là chỗ trống sau `profiles`.
- ⛔ Không viết timer `ingest` (lý do ở trên; đã ghim bằng test).
- ⛔ Không tối ưu `astype("category")` cho `query_ohlcv` — việc của Phase 2. 🔬 Con số (~90 MB cho một cột, ~270 MB cho ba) đã ghi vào `docs/server-sizing.md` §2 và `memory/MEMORY.md`.
- ⛔ Không chạm Phase 2, ⛔ không gọi QMV, ⛔ không backfill thật.
- ⛔ Không xoá hai file credential trong `materials/` — quyết định của **người**.
- ⛔ Không commit (`AGENTS.md` §6).

⇒ ⭐ **Cổng G1 vẫn ĐÓNG.** Lượt này chuyển nó từ *"chưa có artifact để thử"* sang *"có artifact, chờ một máy có Docker và một `.env` đã điền"*. ⛔ **Nó không mở cổng, và ⛔ không được ghi như thể đã mở.**

## Follow-up đề xuất

| # | Việc | Ai làm |
|---|---|---|
| 1 | ❗**Xoá `materials/stock-screener/login_api.txt` + `.env.debug.7z`, và đổi mật khẩu QMV.** Vẫn treo từ 2026-12-09. Giờ có thêm một lý do: `.dockerignore` chặn được đường đi vào image, nhưng hai file vẫn nằm trên đĩa | **người dùng** |
| 2 | ⭐ **Mở G1**: thuê VPS theo `docs/server-sizing.md` §1, điền `.env` (4 key, phải khớp nhau), rồi chạy `docs/deployment.md` §2 theo đúng thứ tự. Ghi lại output và **sửa tài liệu ở chỗ nào lệch** — ⛔ đừng sửa cho khớp tài liệu | **người dùng** + agent |
| 3 | Sau khi G1 xanh: chạy chín lệnh đo ở `docs/server-sizing.md` §8, biến ⚠️ UNVERIFIED thành 🔬 MEASURED, và **xoá dòng ⚠️ UNVERIFIED trong từng artifact đã chạy** (`tests/test_deploy.py::test_the_artifacts_say_they_have_never_been_run` sẽ fail ⇒ đó là lúc sửa nó, một việc có ý thức) | agent |
| 4 | Đo giờ CafeF công bố zip: `ptkt probe-source` lặp từ ~15:00 ICT, **3 phiên**. Đây là thứ chặn scheduler, ⛔ không phải việc nhỏ | agent, cần 3 ngày |
| 5 | Diễn tập restore (`docs/deployment.md` §4) **trước** khi có dữ liệu đáng mất | agent |
| 6 | Phase 2 — engine KT06 + **cổng G2** (test bất biến no-look-ahead) | agent |

### Gợi ý commit message (⭐ `AGENTS.md` §6: agent ⛔ không bao giờ commit)

```
ptkt: định cỡ server, Docker hoá, sửa đóng gói file migration
```

Nếu muốn tách thành hai commit:

```
ptkt: đóng gói file migration .sql và dọn dependency lõi
ptkt: artifact Docker và hai tài liệu triển khai
```

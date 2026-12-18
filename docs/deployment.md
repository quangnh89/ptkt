# Triển khai — runbook

> Chạy lệnh nào, theo thứ tự nào, và fail thì làm gì. **Quy trình**, không phải số.
>
> Số (mua gì, RAM/CPU/đĩa, tune gì): [`server-sizing.md`](server-sizing.md) · Lộ trình và các cổng chặn: [`rollout-plan.md`](rollout-plan.md) · Dùng CLI hằng ngày: [`../README.md`](../README.md)

---

## 0. ⚠️ Đọc trước: **chưa có dòng nào trong file này từng chạy**

🔬 **MEASURED** 2026-12-10 trên máy phát triển:

| Phép kiểm | Kết quả |
|---|---|
| `command -v docker` | ⛔ **rỗng** — ⛔ không có docker |
| `command -v make` | ⛔ **rỗng** — ⛔ không có make ⇒ ⛔ **không `make` target nào từng chạy** |
| số key trong `.env` | **0** — file tồn tại nhưng **rỗng** ⇒ ⛔ không có `DATABASE_URL` |

⚠️ Vẫn đúng y nguyên ngày **2026-12-15**, sau lượt sửa schema: ⇒ ⛔ **chưa một câu `CREATE TABLE … PARTITION OF` nào chạm một server PostgreSQL**, và `postgres:17-alpine` **chưa từng được pull**.

⇒ `deploy/Dockerfile` **chưa từng được build**. `deploy/docker-compose.yml` **chưa từng được `up`**. `.dockerignore` **chưa từng được Docker đọc**. Systemd unit **chưa từng được install**. `deploy/backup.sh` **chưa từng chạy**.

⇒ ⭐ **Chạy đúng §2 bên dưới *chính là* cổng G1** (`rollout-plan.md` §2). Hãy coi lần chạy đầu là **một phép kiểm**, ⛔ không phải thủ tục: ghi lại output, và chỗ nào lệch với file này thì **sửa file này**, ⛔ đừng sửa cho khớp.

Cái **đã** được kiểm trong lượt 2026-12-10, và chỉ có thế:

| ✅ Đã kiểm | Bằng cách nào |
|---|---|
| Ba file `.sql` **được đóng gói** vào bản install | 🔬 `setuptools build_py`: **0 → 3** file sau khi thêm `package-data` |
| `deploy/docker-compose.yml` **parse được** và thoả một bộ bất biến | `tests/test_deploy.py` (PyYAML, ⛔ không grep chuỗi) |
| Dockerfile dùng `python:3.11-slim`, non-root, `ENTRYPOINT ["ptkt"]`, ⛔ không `COPY .env` | `tests/test_deploy.py` |
| `.dockerignore` loại `.env`, `materials/`, `.venv/`, `.git/`, `*.7z` | `tests/test_deploy.py` |
| **224** test pass, ruff sạch | 🔬 2026-12-15, chạy **thẳng** `.venv/Scripts/python.exe -m pytest` và `-m ruff`, ⛔ **không** qua `make` (⛔ không có make) |
| `max_connections` của server **lớn hơn** trần pool đọc từ code | `tests/test_deploy.py::test_the_server_allows_more_connections_than_the_pools_can_open` |
| `command:` của `db` ⛔ không còn tham số `timescaledb.*` | `tests/test_deploy.py::test_no_timescale_parameters_are_passed_to_postgres` |

---

## 1. Chuẩn bị VPS

Cấu hình và lý do: [`server-sizing.md`](server-sizing.md) §1 và §6. Tóm lại: Ubuntu Server **24.04 LTS**, **2 vCPU / 4 GB / 40 GB** để mở G1, vùng **Việt Nam**.

⭐ **2026-12-15:** database là **PostgreSQL thuần** (`postgres:17-alpine`), ⛔ **không** còn TimescaleDB. ⛔ Không phải cài gì thêm trên host: image chứa đủ. Lý do ở [`server-sizing.md`](server-sizing.md) §5.2–§5.3. ⭐ Cấu hình **4 GB cũng đủ cho production** rồi, ⛔ không cần 8 GB.

### 1.1 Host

```bash
# Docker từ apt repo CHÍNH THỨC của Docker.
# ⛔ Không dùng `docker.io` của distro: cần Compose v2 cho depends_on.condition
# và profiles, mà bản v1 Python không có.
sudo apt-get update
sudo apt-get install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] \
  https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" \
  | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin

# ⭐ Phải thấy "Docker Compose version v2.x". Thấy 1.x thì DỪNG.
docker compose version

sudo apt-get install -y ufw fail2ban unattended-upgrades git make
```

```bash
# ⭐⭐ Tường lửa: chỉ 22.
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 22/tcp
sudo ufw enable

# ❗Nhắc lại, vì nó phản trực giác: Docker tự ghi iptables và ĐI VÒNG qua ufw.
# Nên `ufw` ở trên KHÔNG bảo vệ một port đã được `publish` trong compose.
# Đó là lý do deploy/docker-compose.yml ⛔ không có `ports:` cho `db` chút nào.
```

```bash
# Swap làm lưới an toàn chống OOM (server-sizing.md §2), ⛔ không để dùng thường xuyên.
sudo fallocate -l 2G /swapfile && sudo chmod 600 /swapfile
sudo mkswap /swapfile && sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
echo 'vm.swappiness=10' | sudo tee /etc/sysctl.d/99-ptkt.conf
sudo sysctl --system

# Giờ host UTC. Lịch thị trường đi qua LOCAL_TZ, ⛔ không qua giờ host.
sudo timedatectl set-timezone UTC

# Giới hạn journald, nửa còn lại của việc chặn log tràn đĩa.
sudo sed -i 's/^#\?SystemMaxUse=.*/SystemMaxUse=1G/' /etc/systemd/journald.conf
sudo systemctl restart systemd-journald
```

```bash
# User vận hành. ⚠️ Group `docker` ≈ root: ai ở trong đó cũng mount được / vào container.
sudo useradd --create-home --shell /bin/bash ptkt
sudo usermod -aG docker ptkt
```

### 1.2 Lấy code và tạo `.env`

```bash
sudo mkdir -p /opt/ptkt && sudo chown ptkt:ptkt /opt/ptkt
sudo -iu ptkt
git clone <repo> /opt/ptkt && cd /opt/ptkt

cp .env.example .env
chmod 600 .env        # ⭐ bắt buộc
$EDITOR .env
```

❗**Bốn key phải điền, và chúng phải khớp nhau:**

| Key | Ghi chú |
|---|---|
`POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | Chỉ container `db` đọc. ⚠️ **Chỉ có tác dụng ở lần initdb đầu tiên** |
`DATABASE_URL` | Chỉ `ptkt` đọc. ⭐⭐ Host phải là **`db`** (tên service), ⛔ **không** phải `localhost` |

⇒ Dạng đúng: `postgresql+psycopg://<POSTGRES_USER>:<POSTGRES_PASSWORD>@db:5432/<POSTGRES_DB>`

⭐ Đây là **cái bẫy số một** khi deploy: hai nguồn khác nhau cho cùng một sự thật. Lệch nhau thì `ptkt` kết nối được tới server nhưng sai user hoặc sai database, và thông điệp lỗi ⛔ không nói rõ điều đó. Mô tả đầy đủ ở `.env.example`.

⛔ **Không** in `.env` ra terminal dùng chung, ⛔ không paste nó vào đâu. `AGENTS.md` §5: nêu **tên** key, ⛔ không nêu giá trị.

---

## 2. ⭐ Mở cổng G1 — chạy đúng thứ tự này

Mỗi bước có một tiêu chí **đo được**. ⛔ **Đừng sang bước sau khi bước trước chưa đạt.**

| # | Lệnh | Đạt khi |
|---|---|---|
| 1 | `make image` | Build xong, **và** in dòng `migration files: 3 in the source tree, 3 in the installed package` |
| 2 | `make up` | In ` healthy.` sau một chuỗi dấu chấm |
| 3 | `make smoke` | Ba bước đều xong; bước 3 liệt kê **ba** file `.sql` |
| 4 | `make init` | In danh sách bảng đã tạo, dòng `ohlcv partitions` liệt kê **đúng hai** partition `ohlcv_1d` và `ohlcv_1w`, **⛔ không có retention policy** |
| 4b | ⭐ Kiểm partition bằng SQL (bên dưới) | Đúng hai partition, ⛔ **không** có DEFAULT partition |
| 5 | `make migrate` | Dry-run: in bước init-db và cả ba file SQL, ⛔ không chạm DB |
| 6 | `make migrate-apply` | "All migrations applied." **và** số dòng trước/sau khớp |
| 7 | `make status` | Số dòng, **⛔ không có policy nào đang xoá dữ liệu** |
| 8 | `make ingest` | Nạp ~1.274 mã của phiên gần nhất |
| 9 | `make status` lần nữa | Số dòng **tăng** đúng bằng số vừa nạp |
| 10 | ⭐ `make weekly` | Dựng `interval='1W'` từ `1D` đã lưu; in bảng số nến tuần mỗi mã |
| 11 | Kiểm cỡ partition (bên dưới) | `ohlcv_1w` ⛔ **không rỗng** sau bước 10 |

### Bước 4b và 11 — kiểm phân vùng

```sql
-- Bước 4b: đúng hai partition, ⛔ KHÔNG có DEFAULT.
SELECT c.relname, pg_get_expr(c.relpartbound, c.oid) AS bound
FROM pg_class c
JOIN pg_inherits i ON i.inhrelid = c.oid
WHERE i.inhparent = 'ohlcv'::regclass
ORDER BY c.relname;
-- Mong đợi đúng hai dòng:
--   ohlcv_1d | FOR VALUES IN ('1D')
--   ohlcv_1w | FOR VALUES IN ('1W')

-- Bước 11: cả hai partition đều có dữ liệu.
SELECT relname, pg_size_pretty(pg_total_relation_size(oid))
FROM pg_class WHERE relname IN ('ohlcv_1d', 'ohlcv_1w');
```

⭐ **⛔ Không có DEFAULT partition là cố ý.** Thiếu nó thì một `interval` lạ (ví dụ `'1d'` viết thường) làm INSERT **fail ồn ào** với `no partition of relation "ohlcv" found for row`, thay vì âm thầm tạo ra một lớp nến thứ ba. Nếu bước 4b thấy một dòng `DEFAULT` thì ai đó đã thêm tay ⇒ **gỡ nó**.

❗`make weekly` (bước 10) phải chạy **lại** sau mỗi `make ingest` hoặc `backfill` thì dữ liệu 1W mới theo kịp. ⛔ **Cố ý không** gắn tự động vào `ingest`: việc đó cần quyết định "nạp một phiên thì đọc lại bao nhiêu ngày để dựng tuần hiện hành", và đó là ngữ nghĩa thuộc Phase 2 (`rollout-plan.md`).

### Vì sao bước 1 và 3 quan trọng hơn vẻ ngoài

Cả hai kiểm **cùng một** lỗi, từ hai phía. `ptkt/data/db.py` đọc file migration qua `importlib.resources.files("ptkt.data.migrations")`. Ba file `.sql` đó là **toàn bộ** file không-`.py` trong package, và setuptools chỉ đóng gói `*.py` nếu `pyproject.toml` ⛔ không nói khác.

🔬 **MEASURED** 2026-12-10 trên cây code **trước** khi sửa: `build_py` đóng gói **0 file `.sql`** trên tổng 11 file. ⇒ `ptkt migrate` **raise** trong bất kỳ image nào build bằng `pip install .`. Lỗi này vô hình trên máy dev vì máy dev dùng `pip install -e .`, nơi file được đọc thẳng từ source tree.

⇒ Bước 1 kiểm lúc **build** (so số file trong source tree với số file trong bản install). Bước 3 kiểm lúc **chạy**. ⛔ Đừng bỏ bước nào.

### Sau bước 9: backfill lịch sử

```bash
# 🔬 42–85 phút cho 1.270 phiên, chỉ tải về 19,1 MB.
# ⚠️ Đặt CAFEF_REQUEST_DELAY_SEC=3 cho lượt ĐẦU: 2026-12-09 đo được sau ~31
# request liên tiếp host cafef1.mediacdn.vn tạm không tới được (cả ptkt và curl
# đều timeout). Là rate-limit hay sự cố mạng thì ⚠️ chưa biết.
docker compose -f deploy/docker-compose.yml --profile cli run --rm ptkt backfill vn
```

❗CafeF chỉ lùi tới **2022-01-13** (`EARLIEST_SESSION`), tức ~5 năm, ⛔ không phải 15 năm. Hệ quả cho backtest: `rollout-plan.md` Phase 3.

---

## 3. Gỡ lỗi

### `make up` treo ở dấu chấm, ⛔ không bao giờ `healthy`

```bash
docker compose -f deploy/docker-compose.yml logs db | tail -40
```

| Thông điệp | Nghĩa | Làm gì |
|---|---|---|
| `Database is uninitialized and superuser password is not specified` | `POSTGRES_PASSWORD` rỗng | Điền nó vào `.env`. ⭐ Đây là **hành vi mong muốn**, ⛔ không phải lỗi cần vá |
| `required variable POSTGRES_USER is missing a value` | compose dừng trước cả khi tạo container | Ba key `POSTGRES_*` chưa có trong `.env` |
| `database files are incompatible with server` | Volume được tạo bởi một major version khác | ⛔ **Không** xoá volume nếu trong đó có dữ liệu thật. Dùng lại đúng tag cũ, `pg_dump`, rồi mới nâng |
| `could not resize shared memory segment` | `/dev/shm` quá nhỏ | Đã đặt `shm_size: 256mb`; nếu vẫn gặp thì tăng |

### `ptkt` ⛔ không kết nối được dù `db` đã `healthy`

Gần như chắc chắn là **lệch `DATABASE_URL` ↔ `POSTGRES_*`** (§1.2). Kiểm mà ⛔ không in secret:

```bash
# `ptkt config` in TÊN key và cái gì còn thiếu, ⛔ không in giá trị.
docker compose -f deploy/docker-compose.yml --profile cli run --rm ptkt config

# Host phải là `db`, ⛔ không phải localhost:
docker compose -f deploy/docker-compose.yml --profile cli run --rm \
  --entrypoint sh ptkt -c 'echo "${DATABASE_URL}" | sed "s/:[^:@]*@/:***@/"'
```

### ❗`FATAL: sorry, too many clients already`

Server đã hết `max_connections` (25). ⛔ **Đừng** vá bằng cách nâng `max_connections` — đó là vá triệu chứng. Trần thật nằm ở **phía ứng dụng**:

```bash
# Ai đang giữ kết nối:
docker compose -f deploy/docker-compose.yml exec db \
  psql -U <user> -d <db> -c \
  "SELECT application_name, state, count(*) FROM pg_stat_activity GROUP BY 1,2 ORDER BY 3 DESC;"
```

| Nguyên nhân | Làm gì |
|---|---|
| Có hơn 3 tiến trình `ptkt` cùng sống | 🔬 `POOL_SIZE=2` + `POOL_MAX_OVERFLOW=3` = **5/tiến trình**; 25 chỉ đủ cho **5** tiến trình kèm biên cho `psql`/`pg_dump`. Giảm số tiến trình, hoặc hạ pool ở `ptkt/data/db.py` |
| Nhiều kết nối `idle in transaction` | Một transaction bị bỏ dở trong code ⇒ **lỗi thật**, ⛔ không phải vấn đề định cỡ |
| Ai đó đã sửa `POOL_SIZE` mà quên compose | `tests/test_deploy.py::test_the_server_allows_more_connections_than_the_pools_can_open` lẽ ra đã chặn. Chạy `make test` |

⚠️ Lịch sử: trước 2026-12-15 `get_engine` ⛔ không cấu hình pool ⇒ mặc định SQLAlchemy là **15/tiến trình**, trần 3 tiến trình = **45 > 25**. Nếu gặp lỗi này trên một bản cũ thì đó là nguyên nhân. [`server-sizing.md`](server-sizing.md) §5.1.

### ❗`no partition of relation "ohlcv" found for row`

⭐ Đây là **hành vi mong muốn**, ⛔ không phải lỗi cần vá bằng DEFAULT partition. Nghĩa: có code đang ghi một `interval` ⛔ không nằm trong `STORED_INTERVALS` (`'1D'`, `'1W'`).

```sql
-- Giá trị nào đang bị từ chối: xem log của container ptkt, hoặc kiểm chính tả.
SELECT unnest(ARRAY['1D','1W']) AS stored;
```

| Nguyên nhân | Làm gì |
|---|---|
| Viết thường `'1d'` thay vì `'1D'` | ⭐ Sửa **code ghi**, ⛔ không thêm partition |
| Thêm khung thời gian mới (ví dụ `'1M'`) | Thêm vào `STORED_INTERVALS` ở `ptkt/data/db.py` rồi chạy lại `make init` — `init_db` dùng `CREATE TABLE IF NOT EXISTS … PARTITION OF` nên chạy lại là an toàn. ⚠️ Nhưng đọc trước: `1M` bị loại có lý do ([`server-sizing.md`](server-sizing.md) §0) |
| ⛔ Thêm DEFAULT partition | **Đừng.** Nó biến một lỗi chính tả ồn ào thành một lớp dữ liệu âm thầm sai |

### `make init` dừng với "ohlcv exists but is not partitioned"

Có một bảng `ohlcv` **phẳng** từ trước (DB của một bản cũ). ⭐ `init_db` **cố ý dừng** thay vì để lại một DB nửa vời. ❗PostgreSQL ⛔ **không có** `ALTER TABLE … PARTITION BY` ⇒ ⛔ không thể chuyển tại chỗ.

| Tình huống | Đường đi |
|---|---|
| Bảng rỗng / dữ liệu bỏ được | `DROP TABLE ohlcv;` rồi `make init` lại |
| Có dữ liệu thật cần giữ | `make backup` → đổi tên `ohlcv` sang `ohlcv_old` → `make init` → `INSERT INTO ohlcv SELECT … FROM ohlcv_old` → kiểm số dòng → `DROP TABLE ohlcv_old` |

⚠️ Đường thứ hai **chưa từng chạy**. 🔬 G1 chưa mở ⇒ ⛔ không có `ohlcv` nào tồn tại ở bất cứ đâu, nên hôm nay tình huống này ⛔ không thể xảy ra.

### `make migrate-apply` dừng vì có chunk đã nén

⚠️ Chỉ xảy ra khi trỏ vào một **DB cũ** có hypertable TimescaleDB. DB sạch tạo bởi `make init` từ 2026-12-15 ⛔ không có chunk nào.

```sql
SELECT decompress_chunk(c, true) FROM show_chunks('ohlcv') c;
```

⭐ `pg_dump` **trước** (§4), và kiểm còn ≥ 3× cỡ bảng chỗ trống (`server-sizing.md` §4).

### Cần `psql` vào database

```bash
docker compose -f deploy/docker-compose.yml exec db \
  psql -U "$(sed -n 's/^POSTGRES_USER=//p' .env)" -d "$(sed -n 's/^POSTGRES_DB=//p' .env)"
```

### Cần kết nối từ máy Windows (backfill FireAnt)

FireAnt đọc file `.DAT` của app desktop nên **chỉ chạy trên Windows**; ⛔ nó không bao giờ nằm trong scheduler trên VPS.

```bash
# Trên VPS: mở 5432 ra LOOPBACK, ⛔ không ra 0.0.0.0.
cp deploy/docker-compose.override.yml.example deploy/docker-compose.override.yml
docker compose -f deploy/docker-compose.yml up -d db
```

```bash
# Trên máy Windows:
ssh -N -L 5432:127.0.0.1:5432 ptkt@<vps>
# rồi trỏ DATABASE_URL của máy đó vào 127.0.0.1:5432
```

⭐ Xong việc thì xoá file override và `up -d` lại, để ⛔ không để port mở lâu hơn mức cần.

### Đổi mật khẩu database **sau khi** volume đã có dữ liệu

⚠️ Sửa `POSTGRES_PASSWORD` trong `.env` lúc này ⛔ **không** đổi gì cả — ba key `POSTGRES_*` chỉ có tác dụng ở lần initdb. Phải đổi trong database, rồi mới sửa cả `.env`:

```sql
ALTER ROLE <user> WITH PASSWORD '<mật-khẩu-mới>';
```

---

## 4. Backup và restore

```bash
make backup        # pg_dump -Fc vào ./backups, giữ 7 bản
```

❗**Luật: `make backup` trước **mỗi** `make migrate-apply`** trên database có dữ liệu thật. Lần `migrate --apply` đầu tiên cũng là lần đầu code đó gặp một server thật, và migration `002` viết lại primary key.

```bash
# Hẹn giờ hằng ngày (02:40 UTC = 09:40 ICT):
sudo cp deploy/systemd/ptkt-backup.service deploy/systemd/ptkt-backup.timer /etc/systemd/system/
sudo $EDITOR /etc/systemd/system/ptkt-backup.service   # sửa WorkingDirectory và User
sudo systemctl daemon-reload
sudo systemctl enable --now ptkt-backup.timer
sudo systemctl start ptkt-backup.service               # ⭐ chạy tay MỘT lần trước khi tin nó
systemctl list-timers ptkt-backup.timer
```

### ⭐ Diễn tập restore — ⛔ một bản dump chưa từng restore thì ⛔ không phải backup

```bash
# Restore vào một database MỚI, ⛔ không ghi lên database đang chạy.
docker compose -f deploy/docker-compose.yml exec -T db \
  createdb -U <user> ptkt_restore_test
docker compose -f deploy/docker-compose.yml exec -T db \
  pg_restore -U <user> -d ptkt_restore_test < backups/ptkt-<ngày>.dump
# So số dòng với bản gốc, rồi:
docker compose -f deploy/docker-compose.yml exec -T db \
  dropdb -U <user> ptkt_restore_test
```

⭐ **2026-12-15 — việc này đã *dễ hơn*.** Với PostgreSQL thuần, `pg_dump -Fc` / `pg_restore` xử lý bảng partitioned bằng đường chuẩn, ⛔ không cần `timescaledb_pre_restore()` / `timescaledb_post_restore()` như hypertable của TimescaleDB (⚠️ mà hành vi ở bản 2.24 thì vốn **UNVERIFIED**). ⇒ Bỏ TimescaleDB gỡ đi một rủi ro restore chưa kiểm.

⚠️ **UNVERIFIED, và vẫn phải diễn tập**: `pg_restore` dựng lại bảng cha và các partition theo đúng thứ tự hay ⛔ không, và `ohlcv_1d`/`ohlcv_1w` có về đúng chỗ hay ⛔ không — chưa ai kiểm **ở đây**. ⇒ **Diễn tập restore là việc bắt buộc trong Phase 8**, ⛔ không phải việc để dành; và sau khi restore phải chạy lại **bước 4b** của §2.

---

## 5. Khởi động cùng máy

```bash
sudo cp deploy/systemd/ptkt.service /etc/systemd/system/
sudo $EDITOR /etc/systemd/system/ptkt.service    # sửa WorkingDirectory và User
sudo systemctl daemon-reload
sudo systemctl enable --now ptkt.service
systemctl status ptkt.service
```

⭐ `restart: unless-stopped` trong compose đã lo việc container sống lại khi daemon restart. Unit này lo nửa còn lại: thứ tự sau `docker.service` lúc boot, và cho `systemctl status ptkt` một câu trả lời duy nhất cho "stack này có đang được mong đợi chạy không".

---

## 6. Nâng cấp

```bash
cd /opt/ptkt
make backup                      # ⭐ luôn luôn, trước
git pull
make image
make migrate                     # dry-run: đọc xem nó sẽ làm gì
make migrate-apply               # chỉ khi dry-run đúng như mong đợi
make down && make up
make status                      # đối chiếu số dòng với trước khi nâng
make weekly                      # ⭐ nếu bản mới đổi logic resample
```

⚠️ **Nâng major version của PostgreSQL ⛔ không nằm trong `make`.** Đổi tag image trong `deploy/docker-compose.yml` mà volume đã có dữ liệu thì container từ chối khởi động (`database files are incompatible`). Đường đi là `pg_dump` ở version cũ → volume mới → `pg_restore`. ⚠️ Chưa từng làm ở đây.

⚠️ **Nếu bản mới thêm một khung thời gian vào `STORED_INTERVALS`**: chạy lại `make init` sau `make image`. Nó chỉ phát `CREATE TABLE IF NOT EXISTS … PARTITION OF` cho các interval còn thiếu ⇒ an toàn khi chạy lại, nhưng ⛔ **không** tự nhận ra một interval bị **gỡ** khỏi danh sách — partition cũ ở lại cùng dữ liệu của nó, và phải xử lý tay.

---

## 7. ⛔ Cái gì **chưa** triển khai được, và vì sao

| Thứ | Trạng thái | Chặn bởi |
|---|---|---|
| `bot`, `scheduler` trong compose | Khai sẵn, nằm sau `profiles: ["prod"]` ⇒ `make up` ⛔ không khởi động chúng | `ptkt bot` và `ptkt schedule` **exit 2** hôm nay. Phase 6 và 8 |
| Timer `ingest` | ⛔ **Không tồn tại**, cố ý | ⚠️ Chưa đo được CafeF công bố zip lúc mấy giờ. ⭐ Một giờ đoán cho ra một job "thành công mà ⛔ không tải gì" — tệ hơn ⛔ không có job. `rollout-plan.md` §5.1 |
| Healthcheck của `bot` | ⚠️ **Placeholder** (`ptkt --version`) | `ptkt bot` ⛔ chưa có bề mặt liveness. ❗Một bot chết lặng lẽ là failure mode đáng lo nhất ⇒ Phase 6 phải thay nó bằng phép kiểm **fail thật** khi long polling đã dừng |
| Cảnh báo khi một phiên **phải có** mà trả 404 | ⛔ Chưa có | Phase 8. `rollout-plan.md` §5.3 |
| Diễn tập restore | ⛔ Chưa làm lần nào | §4 |
| `vm.overcommit_memory=2`, tắt THP | ⛔ Chưa đặt | ⚠️ Tương tác với Docker trên 24.04 chưa kiểm ⇒ đặt sau khi hệ chạy ổn, và đo lại |
| ⭐ `lookback` trong lệnh `scan` | ⛔ **Chưa nối vào đâu** | `query_ohlcv(lookback=…)` ✅ đã có và có test, nhưng `ptkt scan` vẫn **exit 2** (Phase 2) ⇒ ⛔ không có call site để nối. Con số "đỉnh RSS ~150 MB" ở [`server-sizing.md`](server-sizing.md) §2.1 vì thế là **năng lực**, ⛔ chưa phải hành vi |
| ⭐ Timer cho `make weekly` | ⛔ **Không tồn tại**, cố ý | Cùng lý do với timer `ingest`: chưa biết CafeF công bố zip lúc mấy giờ ⇒ ⛔ không có mốc để đặt lịch sau nó. Hiện chạy tay sau mỗi `ingest` (§2 bước 10) |

---

## 8. Lịch sử của file này

| Ngày | Thay đổi |
|---|---|
| 2026-12-10 | Tạo file, cùng lượt với `deploy/` và `docs/server-sizing.md`. Thay thế snippet compose "tạm thời" từng nằm trong `README.md` §3b. ⚠️ Mọi bước trong file ⛔ **chưa chạy lần nào**: ⛔ không có docker trên máy phát triển và `.env` rỗng. Cái đã kiểm được liệt kê ở §0 |
| 2026-12-15 | Database thành **PostgreSQL thuần** (§1). §2 thêm bước **4b** (kiểm partition), **10** (`make weekly`) và **11**; bước 4 và 7 ⛔ không còn nhắc hypertable. §3 thêm bốn triệu chứng: `too many clients`, `no partition … found for row`, `ohlcv exists but is not partitioned`, và ghi chú rằng lỗi chunk nén giờ chỉ xảy ra với DB cũ. §4 ghi rằng restore đã **bớt** rủi ro nhưng vẫn phải diễn tập. §7 thêm hai dòng chưa làm được. ⚠️ Vẫn ⛔ **chưa chạy lần nào** — xem §0 |

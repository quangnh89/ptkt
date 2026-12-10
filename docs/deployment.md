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
| số key trong `.env` | **0** — file tồn tại nhưng **rỗng** ⇒ ⛔ không có `DATABASE_URL` |

⇒ `deploy/Dockerfile` **chưa từng được build**. `deploy/docker-compose.yml` **chưa từng được `up`**. `.dockerignore` **chưa từng được Docker đọc**. Systemd unit **chưa từng được install**. `deploy/backup.sh` **chưa từng chạy**.

⇒ ⭐ **Chạy đúng §2 bên dưới *chính là* cổng G1** (`rollout-plan.md` §2). Hãy coi lần chạy đầu là **một phép kiểm**, ⛔ không phải thủ tục: ghi lại output, và chỗ nào lệch với file này thì **sửa file này**, ⛔ đừng sửa cho khớp.

Cái **đã** được kiểm trong lượt 2026-12-10, và chỉ có thế:

| ✅ Đã kiểm | Bằng cách nào |
|---|---|
| Ba file `.sql` **được đóng gói** vào bản install | 🔬 `setuptools build_py`: **0 → 3** file sau khi thêm `package-data` |
| `deploy/docker-compose.yml` **parse được** và thoả một bộ bất biến | `tests/test_deploy.py` (PyYAML, ⛔ không grep chuỗi) |
| Dockerfile dùng `python:3.11-slim`, non-root, `ENTRYPOINT ["ptkt"]`, ⛔ không `COPY .env` | `tests/test_deploy.py` |
| `.dockerignore` loại `.env`, `materials/`, `.venv/`, `.git/`, `*.7z` | `tests/test_deploy.py` |
| 207 test pass, ruff sạch | `make test`, `make lint` |

---

## 1. Chuẩn bị VPS

Cấu hình và lý do: [`server-sizing.md`](server-sizing.md) §1 và §6. Tóm lại: Ubuntu Server **24.04 LTS**, **2 vCPU / 4 GB / 40 GB** để mở G1, vùng **Việt Nam**.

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
| 4 | `make init` | In danh sách bảng đã tạo, `ohlcv` là hypertable, **⛔ không có retention policy** |
| 5 | `make migrate` | Dry-run: in bước init-db và cả ba file SQL, ⛔ không chạm DB |
| 6 | `make migrate-apply` | "All migrations applied." **và** số dòng trước/sau khớp |
| 7 | `make status` | Số dòng, trạng thái hypertable, **⛔ không có policy nào đang xoá dữ liệu** |
| 8 | `make ingest` | Nạp ~1.274 mã của phiên gần nhất |
| 9 | `make status` lần nữa | Số dòng **tăng** đúng bằng số vừa nạp |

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

### `make migrate-apply` dừng vì có chunk đã nén

```sql
SELECT decompress_chunk(c, true) FROM show_chunks('ohlcv') c;
```

⭐ `pg_dump` **trước** (§4), và kiểm còn ≥ 3× cỡ hypertable chỗ trống (`server-sizing.md` §4).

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

⚠️ `pg_restore` của một hypertable TimescaleDB có bước riêng (`timescaledb_pre_restore()` / `timescaledb_post_restore()`). ⚠️ **UNVERIFIED** ở phiên bản 2.24 — ⇒ **diễn tập restore là việc bắt buộc trong Phase 8**, ⛔ không phải việc để dành.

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
```

⚠️ **Nâng major version của PostgreSQL hoặc TimescaleDB ⛔ không nằm trong `make`.** Đổi tag image trong `deploy/docker-compose.yml` mà volume đã có dữ liệu thì container từ chối khởi động (`database files are incompatible`). Đường đi là `pg_dump` ở version cũ → volume mới → `pg_restore`. ⚠️ Chưa từng làm ở đây.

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

---

## 8. Lịch sử của file này

| Ngày | Thay đổi |
|---|---|
| 2026-12-10 | Tạo file, cùng lượt với `deploy/` và `docs/server-sizing.md`. Thay thế snippet compose "tạm thời" từng nằm trong `README.md` §3b. ⚠️ Mọi bước trong file ⛔ **chưa chạy lần nào**: ⛔ không có docker trên máy phát triển và `.env` rỗng. Cái đã kiểm được liệt kê ở §0 |

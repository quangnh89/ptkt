---
status: done
started: 2026-12-09 16:15
goal: Dựng tầng dữ liệu của `ptkt` trên nguồn CafeF, sau khi khảo sát project cũ đã dỡ được blocker `vnstock`.
---

# Session: tầng dữ liệu CafeF + migration bỏ retention

## Mục tiêu

Hiện thực **Phase 0b + Phase 1** của kế hoạch đã được duyệt: bảo vệ hai file chứa credential, viết migration bỏ retention policy, rồi dựng tầng `ptkt/data/` lấy OHLCV chứng khoán VN từ **CafeF** (zip toàn thị trường theo từng phiên) thay cho `vnstock`.

## Trạng thái khi bắt đầu

Session trước: [20261207-1500-system-design-bootstrap.md](20261207-1500-system-design-bootstrap.md) (`status: done`) — Phase 0 đã xong.

Đang có trên đĩa:

| Thứ | Trạng thái |
|---|---|
| `pyproject.toml`, `.env.example` (44 key), `ptkt/config.py` (533 dòng), `ptkt/cli.py` (263 dòng) | ✅ ruff sạch, 46/46 test pass |
| `docs/methodology-mapping.md` (418 dòng) | Hợp đồng giữa code và giáo trình |
| `materials/stock-screener/` | Project cũ của user, **untracked**, đã khảo sát xong 2026-12-09 |
| `ptkt/data/`, `ptkt/indicators/`, … | ⛔ Chưa tồn tại |

Khảo sát project cũ (2026-12-09) đã đổi kế hoạch ở bốn chỗ, ghi đầy đủ ở §1.1 của plan file:

1. 🔬 **MEASURED** CafeF phát hành zip toàn thị trường theo phiên, không cần đăng nhập ⇒ blocker `vnstock` được dỡ, `vnstock` bị loại hẳn.
2. 🔬 **MEASURED** CafeF trả giá bằng **nghìn đồng** ⇒ xung đột đơn vị giá được đóng lại; ngưỡng `10_000_000` của prototype đúng bằng 10 tỷ VND.
3. ❗`add_retention_policy(..., '300 days')` trên **cả** `ohlcv` và `signal` của project cũ ⇒ phải bỏ trước khi backfill.
4. ❗`login_api.txt` của project cũ chứa capture đăng nhập thật, và cây đó đang untracked.

## Kế hoạch

**Phase 0b — bí mật (làm trước tiên)**

1. Thêm vào `.gitignore` của `ptkt`: `materials/stock-screener/login_api.txt`, `materials/stock-screener/.env.debug.7z`. ⛔ Không xoá file — xoá là quyết định của người.
2. Xác minh bằng `git status --porcelain` rằng hai file đó không còn xuất hiện.

**Phase 1 — tầng dữ liệu**

3. `ptkt/config.py`: thêm `CafefConfig` và `QmvConfig`; công bố key mới ở `.env.example`.
4. `ptkt/data/db.py`: metadata + bảng `ohlcv` khoá `(market, symbol, interval, ts)`, `symbol_meta`; `init_db()` tạo hypertable **không** retention policy.
5. `ptkt/data/migrations/001_drop_retention.sql`, `002_add_market_interval.sql`, `003_new_tables.sql`.
6. `ptkt/data/sources/vn_cafef.py`: tải + giải nén zip một phiên, lấy **sàn từ tên file**, `ts` = 00:00:00+07:00, giá giữ nguyên đơn vị nghìn đồng và ghi `PRICE_UNIT`.
7. `ptkt/data/resample.py`: D → W theo tuần ISO, nhãn tuần = phiên cuối.
8. `ptkt/cli.py`: hiện thực `ingest vn` và `backfill vn` (resume được, rate-limit, coi 404 cuối tuần là bình thường).
9. Test: fixture zip tự dựng, kiểm tra đơn vị giá, tz, resample, và bỏ qua 404.

## Việc KHÔNG làm trong lượt này

- ⛔ Không cài Ichimoku/ATR và ⛔ không có tín hiệu nào — đó là Phase 2.
- ⛔ Không chạy migration lên DB thật: repo ⛔ chưa có `.env`, nên ⛔ chưa biết `DATABASE_URL`. Viết file SQL và code, để người chạy.
- ⛔ Không gọi API QMV lần nào trong lượt này (cần credential của user). Chỉ chuẩn bị config key.
- ⛔ Không backfill thật 15 năm (~3.900 request). Chỉ kiểm bằng vài phiên.
- ⛔ Không xoá `login_api.txt` / `.env.debug.7z`, ⛔ không commit.

## Kết quả

### File đã thay đổi

| File | Việc |
|---|---|
| `.gitignore` | +10 dòng: loại `materials/stock-screener/login_api.txt` và `.env.debug.7z` |
| `ptkt/config.py` | Thêm `CafefConfig`, `QmvConfig`; `VnSourceConfig` đổi `cafef`/`fireant` (bỏ `vnstock`, bỏ `VNSTOCK_SOURCE`); `PRICE_UNIT` mặc định `KVND`; `ImportConfig` bỏ `qmv_dir` |
| `.env.example` | 2 section mới (CafeF 4 key, QMV 6 key); bỏ `VNSTOCK_SOURCE`, `QMV_IMPORT_DIR` |
| `ptkt/data/db.py` | **mới**, 300 dòng: schema `ohlcv` khoá `(market,symbol,interval,ts)`, `symbol_meta`, `init_db` (⛔ không retention), `upsert_ohlcv`, `upsert_symbol_meta`, `query_ohlcv`, `repair_zero_prices`, `history_span`, `retention_policies` |
| `ptkt/data/migrations/001_drop_retention.sql` | **mới**: bỏ retention của `ohlcv` + `signal`, kèm query kiểm chứng cho người đọc |
| `ptkt/data/migrations/002_add_market_interval.sql` | **mới**: thêm cột + đổi PK, ⛔ không `DROP TABLE` |
| `ptkt/data/migrations/003_new_tables.sql` | **mới**: 9 bảng (`symbol_meta`, `qmv_bar`, `orderflow_bar`, `signal`, `recommendation`, `pushed_signal`, `bot_user`, `llm_call`, `run_log`) |
| `ptkt/data/sources/_common.py` | **mới**: `local_today`, `daily_bar_ts`, `parse_datenum`, `session_days`, `finalize` |
| `ptkt/data/sources/vn_cafef.py` | **mới**, 230 dòng: `session_url`, `exchange_from_filename`, `parse_archive`, `fetch_session`, `check_price_unit`, `EARLIEST_SESSION` |
| `ptkt/data/resample.py` | **mới**: `to_weekly`, nhãn = **phiên cuối** của tuần, cờ `partial` |
| `ptkt/data/ingest.py` | **mới**, 220 dòng: `ingest_cafef_days`, `backfill_range`, `stored_days`, `IngestReport` |
| `ptkt/cli.py` | `ingest` hiện thực thật; thêm `backfill`, `probe-source`, `migrate`, `db-status`; `logging.basicConfig`; `_parse_day` dùng `date.fromisoformat` |
| `README.md` | **mới**, 12 mục: hướng dẫn dùng từ đầu (môi trường → DB → migration → nạp dữ liệu → gỡ lỗi), kèm mục "cái gì chưa chạy" và "điều chưa được xác minh" |
| `pyproject.toml` | `extend-exclude = ["materials"]` cho ruff |
| `tests/test_cafef.py`, `test_resample.py`, `test_db.py`, `test_ingest.py` | **mới**, 65 test |
| `tests/test_config.py` | Sửa `ALL_KEYS`; đảo test `VN_DEFAULT_SOURCE`; thêm 5 test (CafeF default, QMV off, QMV thiếu credential, QMV_PASSWORD không rò) |
| `memory/MEMORY.md` | Sửa **tại chỗ** 2 section (nguồn OHLCV, đơn vị giá); thêm 2 section (4 lỗi project cũ, QMV API) |

### Lệnh đã chạy và kết quả

| Lệnh | Kết quả |
|---|---|
| `git check-ignore -v materials/stock-screener/{login_api.txt,.env.debug.7z}` | ✅ cả hai khớp `.gitignore:24` và `:25` |
| `git status --porcelain -u all -- materials/stock-screener/` | ✅ hai file không còn xuất hiện |
| `pytest tests/ -q` | ✅ **111 passed** in 1.55s (Phase 0 có 46 → thêm 65) |
| `ruff check .` | ✅ All checks passed |
| `ptkt --version` · `ptkt config` | ✅ `ptkt 0.1.0`; bảng hiện `VN source=cafef`, `price unit=KVND (x1000)`, `CafeF delay 1.0s backfill from 2022-01-13`, `QMV disabled` |
| `ptkt {ingest vn, backfill vn, db-status}` không có `.env` | ✅ exit **1** + câu "Missing required setting(s) for database access: DATABASE_URL", ⛔ không traceback |
| `ptkt ingest crypto` · `ptkt ingest vn --source fireant` | ✅ exit **2** + "Nothing was read and nothing was written" |
| `ptkt probe-source` × 5 lượt, 31 phiên | 🔬 xem mục dưới |

### 🔬 Số đo CafeF (2026-12-09)

Đo bằng `ptkt probe-source`, ⛔ không chạm vào DB.

| Phiên | Kết quả |
|---|---|
| 2026-12-08 | 200 · **1.269 mã** (HSX 791, HNX 181, UPCOM 297) · median close **7,20** |
| 2026-11-09 / 2026-09-09 / 2026-06-09 | 200 · 1.176 / 1.144 / 1.103 mã |
| 2025-12-09 / 2024-12-09 / 2023-12-11 / 2022-06-09 | 200 · 1.220 / 1.081 / 1.199 / 1.105 mã |
| 2026-12-05 (thứ Bảy) | **404** → "không có phiên", đúng như thiết kế |
| **2022-01-13** | 200 · 1.108 mã ⇒ **phiên cũ nhất còn phục vụ** |
| 2022-01-12, -01-11, -01-10, -01-07, -01-06 | **404** |
| 2021-12-09, 2021-09-09, 2021-06-09, 2020-06-09, 2020-01-02, 2019-06-11, 2018-06-11, 2016-06-09, 2015-01-02, 2010-01-04 | **404** |

❗**Phát hiện làm đổi phạm vi Phase 3:** CafeF chỉ cho **~5 năm** (~1.270 phiên), ⛔ **không phải 15 năm**. Backtest tham chiếu `bai7.md` chạy 808 mã trên 2010–2024 ⇒ **không tái lập được** chỉ bằng CafeF. Gate 250 nến của KT07 thì thừa sức đáp ứng.

### Quyết định đáng giữ

- **Giá lưu đúng đơn vị nguồn** (KVND), ⛔ không quy đổi tại ingest. Lý do: quy đổi khiến mọi dòng đã lưu phụ thuộc một giá trị config có thể đổi về sau, và nếu đặt sai thì toàn bộ lịch sử bị scale sai âm thầm. Nhân `price_to_vnd` tại chỗ dùng.
- **Nhãn nến tuần = phiên cuối cùng nó chứa**, ⛔ không phải thứ Hai. Nếu gắn thứ Hai thì nến ngày 2026-12-07 đến thứ Năm đã chứa giá thứ Tư — look-ahead mà **số dòng không hề thay đổi**, nên chỉ test mới phát hiện được.
- **Resume đọc từ DB** (`stored_days`), ⛔ không dùng file tiến độ. Vẫn đúng khi lượt trước chết giữa lúc ghi.
- **404 ≠ lỗi.** Một lần backfill đi qua ~780 cuối tuần; coi 404 là lỗi thì sẽ báo hàng nghìn lỗi giả và chạm ngưỡng `stop_after_failures` ngay lập tức. Ngược lại 500/timeout **có** raise, vì "không biết" ⛔ không được ghi thành "không có giao dịch".
- `backfill` **từ chối chạy** khi còn retention policy, và **tự dịch** `--start` về `EARLIEST_SESSION` kèm cảnh báo thay vì tiêu hàng nghìn request vào 404 chắc chắn.
- `extend-exclude = ["materials"]` cho ruff: 🔬 283 trong 285 lỗi nằm ở code project cũ, làm chìm tín hiệu thật.

### Bổ sung sau khi user yêu cầu viết README (cùng session)

Viết README làm lộ ra **một lỗ hổng thật trong Phase 1**: tôi đã ship 3 file SQL migration nhưng ⛔ **không có cách nào áp dụng chúng**. README lẽ ra phải ghi "tự dán SQL vào psql", mà kế hoạch Phase 1 lại tính migration là deliverable. ⇒ Đã thêm:

- `ptkt/data/db.py`: `count_rows`, `MigrationResult`, `apply_migrations` (chạy từng file ở chế độ **AUTOCOMMIT** để `BEGIN`/`COMMIT` trong chính file điều khiển transaction của nó; dừng ngay khi một file lỗi, ⛔ không chạy 003 trên một schema đổi nửa vời).
- `ptkt migrate`: **dry-run là mặc định** — in nguyên văn SQL rồi dừng, phải `--apply` mới chạy thật. Lý do: các câu lệnh này sửa bảng có thể đang chứa lịch sử giá của user. Khi `--apply`, nó **đếm số dòng `ohlcv` trước/sau** và exit 1 nếu con số thay đổi (⛔ không migration nào được thêm/xoá một nến giá).
- 4 test mới: thứ tự chạy, AUTOCOMMIT, dừng khi lỗi, `count_rows` trả `None` cho bảng chưa tồn tại. ⇒ **115 test**.

🔬 **MEASURED 2026-12-09, hiện tượng đáng ghi về CafeF:** sau khoảng **31 request** liên tiếp trong session này (5 lượt `probe-source`), host `cafef1.mediacdn.vn` **tạm thời không tới được** — cả `ptkt probe-source` **và** `curl --max-time 20` đều timeout (`http_code 000`), dù cùng URL đó đã trả 200 nhiều lần trước đó trong cùng session. ⚠️ **UNVERIFIED** là rate-limit hay sự cố mạng. Hệ quả thực tế: backfill là ~1.270 request, nên README khuyên đặt `CAFEF_REQUEST_DELAY_SEC=3` cho lượt đầu. ⭐ Điểm tốt: lỗi này được báo **đúng là lỗi** (exit 1), ⛔ không bị ghi nhầm thành "không có phiên" — đúng như thiết kế phân biệt 404 với 500/timeout.

## Correction

1. ❗**Mốc `CAFEF_BACKFILL_START=2010-01-01` tôi đặt lúc đầu là sai.** Viết theo kế hoạch ("backfill 15 năm ≈ 3.900 request") mà chưa đo. Đo xong mới biết CafeF chỉ lùi tới 2022-01-13 ⇒ mốc 2010 sẽ tạo ~3.100 request vào 404 chắc chắn. Đã sửa mặc định thành `2022-01-13`, thêm `EARLIEST_SESSION` + test ghim, và `backfill` tự dịch mốc kèm cảnh báo. **Đây đúng là lỗi mà `AGENTS.md` §3.2 cảnh báo: copy một con số từ tài liệu mà không xác minh.**
2. **Hai test đầu tiên tôi viết cho migration là test rỗng nghĩa.** `test_no_migration_adds_a_retention_policy` và `test_migrations_never_drop_a_table` khớp cả phần **comment** của file SQL (file 001 có chữ `add_retention_policy` trong phần giải thích; file 002 có câu "no DROP TABLE"), nên chúng fail vì lý do sai. Đã thêm `statements()` lọc comment `--`, và thêm `test_comment_stripper_actually_strips` để hai test kia ⛔ không pass một cách rỗng nghĩa.
3. **Kế hoạch ghi `vnstock` "không còn cài được → Phase 1 bị chặn"; thực tế blocker được dỡ theo hướng khác** — không phải giải quyết `vnstock` mà là không cần tới nó. Đã sửa section tương ứng của `MEMORY.md` **tại chỗ** (§3.2), ⛔ không thêm section thứ hai.
4. **Kế hoạch 2026-12-07 ghi "đơn vị giá" là một trong ba điểm xung đột của giáo trình. Nó không phải xung đột.** 🔬 CafeF trả nghìn đồng ⇒ `10_000_000` đúng bằng 10 tỷ. Prototype đúng. Đã đóng mục này trong `MEMORY.md`.
5. `.dt.weekday` sinh `Pandas4Warning` (deprecated) → đổi sang `.dt.day_of_week`.
6. `datetime.strptime(...).date()` bị ruff `DTZ007`. Đổi sang `date.fromisoformat()` — đúng hơn về bản chất, vì một ngày lịch ⛔ không có giờ và ⛔ không có múi giờ.

## Chưa xác minh / chưa làm

⭐ Mục quan trọng nhất của log này.

1. ❗**Toàn bộ đường ghi vào DB CHƯA được chạy thật một lần nào.** 🔬 **MEASURED**: repo ⛔ không có `.env` (nên ⛔ không có `DATABASE_URL`), và `docker` ⛔ không có trên máy này (`command not found`). ⇒ `init_db`, `upsert_ohlcv`, `upsert_symbol_meta`, `query_ohlcv`, `history_span`, `retention_policies`, `stored_days` và **cả ba file migration** chưa từng chạm một server PostgreSQL/TimescaleDB nào.
   Thay thế đã làm được: compile mọi câu lệnh bằng dialect `postgresql` của SQLAlchemy (`tests/test_ingest.py`) — bắt được tên cột sai, `ON CONFLICT` sai cú pháp, construct dialect không nhận. ⛔ **Không** bắt được: tương tác với hypertable/chunk đã nén, `LEAST(...EXCLUDED...)` có thật sự chạy, hay `remove_retention_policy` có tồn tại ở TimescaleDB 2.24.
2. ⚠️ **Upsert vào chunk đã nén chưa thử.** `init_db` đặt `compress_after => 365 days` (thay cho `1 day` của project cũ) chính vì lý do này, nhưng tình huống "ingest lại một đoạn lịch sử đã nén" ⛔ chưa kiểm.
3. ⚠️ **`ptkt migrate --apply` chưa chạy thật** — nằm trong mục #1 ở trên. `apply_migrations` chỉ được test bằng engine giả, nên ⛔ chưa biết `exec_driver_sql` với một script nhiều câu lệnh có chạy đúng trên psycopg3 thật hay không.
4. ⚠️ **CafeF có rate-limit hay không: chưa biết.** Xem mục "Bổ sung" ở trên. Nếu có thì ngưỡng cụ thể ⛔ chưa đo.
5. ⚠️ **`make_session()` warm-up chưa chứng minh là cần.** Mọi request trong session này đều kèm header `referer` và đều thành công; ⛔ chưa thử bỏ warm-up để xem có khác gì không.
6. ⚠️ **Vì sao CafeF dừng ở 2022-01-13 thì chưa biết.** Có thể là cửa sổ lưu trữ, cũng có thể archive cũ hơn dùng quy ước đặt tên khác. ⛔ Chưa thử quy ước nào khác — đó sẽ là phỏng đoán.
7. ⚠️ **Dữ liệu CafeF đã điều chỉnh chia tách/cổ tức hay chưa: chưa biết.** Ảnh hưởng trực tiếp tới volume profile và ATR lịch sử. `symbol_meta.price_adjusted` đã có cột nhưng ⛔ chưa có cách điền.
8. ⚠️ **Giờ CafeF công bố zip của phiên hôm đó: chưa đo.** Scheduler cần biết để đặt giờ chạy.
9. ⛔ **QMV chưa gọi lần nào** (cần credential của user). Client ⛔ chưa viết — chỉ có config key.
10. ⛔ **Gate vốn hoá vẫn không có nguồn.** 🔬 CafeF chỉ có 7 cột.
11. ⛔ `resample.to_weekly` chưa được nối vào ingest — chưa có lệnh nào ghi nến `1W` vào DB.
12. ⛔ Chưa chạm Phase 2: ⛔ không có Ichimoku, ATR, tín hiệu nào.

## Follow-up đề xuất

**Cần người quyết định:**

1. ❗**Xoá `materials/stock-screener/login_api.txt` và `.env.debug.7z`**, và **đổi mật khẩu QMV**. Đã chặn ở git nhưng hai file vẫn nằm trên đĩa. Mọi thứ hữu ích đã rút ra (endpoint + schema ở `MEMORY.md`), nên ⛔ không cần giữ bản capture.
2. **Cung cấp `DATABASE_URL`** (hoặc dựng TimescaleDB 2.24-pg17 bằng Docker) để chạy thật 3 migration + `ptkt db-status` + `ptkt ingest vn`. ⛔ Cho tới lúc đó mục "Chưa xác minh" #1 vẫn đứng.
3. ❗**Quyết định phạm vi backtest Phase 3** sau phát hiện ~5 năm: (a) nhận backtest 5 năm và ghi rõ giới hạn — ⚠️ lưu ý kịch bản "chỉ vùng đáy" của `bai7.md` chỉ cho ~25–50 giao dịch **trong 15 năm**, nên 5 năm có thể quá mỏng để SQN có nghĩa; (b) lấy lịch sử sâu từ FireAnt trên máy Windows; (c) tìm nguồn thứ ba.

**Việc kỹ thuật tiếp theo:**

4. Chạy `ptkt db-status` ngay sau migration để **đếm thiệt hại** retention policy (`min(ts)` cách hôm nay bao nhiêu).
5. Nối `resample.to_weekly` vào ingest và ghi nến `1W`.
6. Viết client QMV (`ptkt/data/sources/qmv.py`), và **kiểm bằng một request thật** xem response có vốn hoá không → trả lời mục "Chưa xác minh" #10.
7. Đo giờ công bố của CafeF để đặt lịch scheduler.
8. Phase 2: tự cài Ichimoku + ATR kèm **test bất biến no-look-ahead**, rồi **đối chiếu đầu ra với project cũ trên cùng một ngày** — phép kiểm mạnh nhất có được cho lỗi #1.

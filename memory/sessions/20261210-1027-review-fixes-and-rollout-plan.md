---
status: done
started: 2026-12-10 10:27
goal: Tự code review một lượt toàn bộ code đã có, sửa mọi lỗi tìm được (P0→P3), và viết lộ trình sản phẩm vào `docs/rollout-plan.md` trong repo.
---

# Session: sửa phát hiện code review + lộ trình sản phẩm trong repo

## Mục tiêu

Người dùng yêu cầu hai việc: **(1)** tự code review một lượt, **(2)** viết kế hoạch triển khai sản phẩm.

Review đã làm xong trong plan mode. Lượt này là phần **thực hiện**: sửa mọi phát hiện và đưa lộ trình vào repo.

## Trạng thái khi bắt đầu

Session trước: [20261209-1615-cafef-data-layer.md](20261209-1615-cafef-data-layer.md) (`status: done`) — Phase 0 + Phase 1 đã xong trên đĩa.

🔬 **MEASURED** 2026-12-10, `.venv` Python 3.11.9 trên Windows 11:

| Lệnh | Kết quả |
|---|---|
| `.venv/Scripts/python.exe -m pytest tests/ -q -p no:cacheprovider` | **115 passed** in 1.87s |
| `.venv/Scripts/python.exe -m ruff check .` | All checks passed! |
| `grep -oE '^[A-Z0-9_]+' .env \| wc -l` | **0** ⇒ `.env` **tồn tại nhưng rỗng** |

❗Điểm cuối sửa một dữ kiện của session trước: log 2026-12-09 ghi "repo ⛔ không có `.env`". Giờ file **có**, nhưng **rỗng** ⇒ vẫn ⛔ không có `DATABASE_URL`, nên kết luận "đường ghi DB chưa chạy thật" ⛔ **không đổi**.

### Phát hiện của review — ⭐ cái quan trọng nhất

**⛔ Không có đường nào dựng được một database mới.** ✅ **REPO**: `init_db()` (`ptkt/data/db.py:170`) là thứ duy nhất tạo bảng `ohlcv` + hypertable, nhưng ⛔ **không có caller nào**; `003_new_tables.sql` tạo 9 bảng nhưng ⛔ không có `ohlcv`; `002_add_market_interval.sql:20` là `ALTER TABLE ohlcv` ⇒ lỗi trên DB trắng. ⇒ Quy trình mà `README.md` §0 và §3b hướng dẫn **không chạy được**.

❗Lỗ hổng này bị che bởi đúng cái mà session trước đã ghi là "chưa xác minh #1": vì đường ghi DB chưa từng chạy thật, ⛔ không ai phát hiện ra nó **không thể** chạy.

Danh sách đầy đủ 22 phát hiện (P0 ×2, P1 ×3, P2 ×3, P3 ×14) nằm ở plan file `C:\Users\quangnh14\.claude\plans\d-a-v-o-project-ang-majestic-thacker.md`, và được đẩy vào mục **Kết quả** dưới đây khi làm xong.

### Quyết định của người dùng, 2026-12-10

| Chủ đề | Lựa chọn |
|---|---|
| Phạm vi kế hoạch | **Lộ trình đầy đủ Phase 2→10** tới khi bot Telegram sống trên VPS |
| Xử lý lỗi review | **Sửa tất cả P0 → P3** |
| Nơi lưu kế hoạch | **`docs/rollout-plan.md` trong repo** — để nó survive một bản clone |

## Kế hoạch

1. **P0.1** — thêm `ptkt init-db`; `migrate --apply` chạy `init_db()` trước; bọc `001`/`002` bằng guard `to_regclass` để chúng là no-op trên DB trắng; sửa `README.md` §0/§3b/§7.
2. **P0.2** — sửa `ptkt/config.py:27-28` và `.env.example:98`: hai chỗ đó khẳng định "chuẩn hoá về VND tại ingest", ngược với code và với quyết định đã chốt.
3. **P1** — `last_seen` dùng `GREATEST`; `query_ohlcv` localize `start`/`end` theo `LOCAL_TZ`; guard số dòng của `migrate` ⛔ không được im lặng khi không đếm được.
4. **P2** — cờ `partial` của nến tuần; cảnh báo khi archive chứa phiên khác ngày đã xin; `repair_zero_prices` ⛔ không được để NaN đi tiếp.
5. **P3** — 14 điểm nhỏ, xem plan file.
6. **`docs/rollout-plan.md`** — 8 mục, trong đó ⭐ phần có giá trị nhất là **ba cổng chặn G1/G2/G3**.
7. **`memory/MEMORY.md`** — sửa **tại chỗ**, thêm quyết định 2026-12-10 và dữ kiện về đường dựng DB.

## Việc KHÔNG làm trong lượt này

- ⛔ Không chạm Phase 2: ⛔ không Ichimoku, ⛔ không ATR, ⛔ không tín hiệu nào.
- ⛔ Không gọi QMV lần nào (cần credential của người dùng).
- ⛔ Không backfill thật 1.270 phiên.
- ⛔ Không xoá `materials/stock-screener/login_api.txt` và `.env.debug.7z` — quyết định của người.
- ⛔ Không commit, ⛔ không push, ⛔ không mở PR (`AGENTS.md` §6).
- ⚠️ ⛔ **Không mở được G1** trong lượt này: `.env` rỗng và `docker` ⛔ không có trên máy. Fix P0.1 làm cho đường dựng DB **có thể** chạy; nó ⛔ không chứng minh rằng nó **đã** chạy.

## Kết quả

### Lệnh đã chạy và kết quả

Mọi lệnh chạy bằng `.venv/Scripts/python.exe` (Python 3.11.9) tại `d:/projects/ptkt`.

| Lệnh | Kết quả |
|---|---|
| `-m pytest tests/ -p no:cacheprovider` | ✅ **168 passed** in 1.89s (trước: 115 ⇒ **+53 test**) |
| `-m ruff check .` | ✅ All checks passed! |
| `-m ptkt.cli --version` | ✅ `ptkt 0.1.0` |
| `-m ptkt.cli init-db --env-file absent.env` | ✅ exit **1** + "Missing required setting(s) for database access: DATABASE_URL", ⛔ không traceback |
| `-m ptkt.cli db-status --env-file absent.env` | ✅ exit **1**, cùng thông điệp |
| `-m ptkt.cli migrate --apply --env-file absent.env` | ✅ exit **1**, cùng thông điệp |
| `-m ptkt.cli migrate --env-file absent.env` (dry-run) | ✅ exit **0**, in cả bước `init-db` và 3 file SQL; `to_regclass` xuất hiện **3** lần trong SQL in ra |
| `-m ptkt.cli ingest vn --count 0` | ✅ exit **1** + "--count must be at least 1, got 0." |
| `-m ptkt.cli ingest vn --date 2026-12-08 --count 5` | ✅ exit **1** + "cannot be combined" |
| `NAV_VND=Infinity ... config` | ✅ "Setting NAV_VND='Infinity' is invalid: expected a finite number." |
| `QMV_ENABLED=ture ... config` | ✅ "expected true (1, on, t, true, y, yes) or false (0, f, false, n, no, off)" |
| `-m ptkt.cli probe-source "2026-12-09"` | 🔬 **200 · 1.274 mã** (HSX 811, HNX 180, UPCOM 283) · median close **7,29** · ⛔ không có cảnh báo đơn vị giá |

### 🔬 Số đo CafeF 2026-12-10

| Phiên | Kết quả |
|---|---|
| 2026-12-09 | 200 · **1.274 mã** (HSX 811, HNX 180, UPCOM 283) · median close 7,29 |

Đối chiếu với 2026-12-08 (1.269 mã: HSX 791, HNX 181, UPCOM 297) ⇒ nguồn vẫn ổn định, tổng số mã nhích nhẹ. Đơn vị giá vẫn là **nghìn đồng**, khớp `PRICE_UNIT=KVND`.

### Phát hiện của code review, và cách sửa

**P0 — chặn triển khai**

| # | Phát hiện | Sửa |
|---|---|---|
| P0.1 | ❗**⛔ Không có đường dựng database mới.** `init_db()` là thứ duy nhất tạo được `ohlcv`, nhưng ⛔ không có caller; `003` tạo 9 bảng mà ⛔ không có `ohlcv`; `002` là `ALTER TABLE ohlcv` ⇒ lỗi trên DB trắng ⇒ quy trình README §0/§3b **không chạy được** | Thêm `ptkt init-db`; `migrate --apply` gọi `init_db()` **trước**; bọc `001`/`002` bằng `to_regclass` để là no-op trên DB trắng; `002` thêm hai hàng rào nữa (⛔ không đổi PK khi `pk_ohlcv` đã đúng; **dừng kèm hướng dẫn** nếu còn chunk nén) |
| P0.2 | ❗**Hai tài liệu nói ngược code về đơn vị giá** (`config.py` và `.env.example` đều ghi "chuẩn hoá về VND tại ingest") | Viết lại cả hai, nêu rõ `price_to_vnd` tại chỗ dùng; 2 test (một **hành vi**, một văn bản) |

**P1 — sai số liệu**

| # | Phát hiện | Sửa |
|---|---|---|
| P1.1 | **`symbol_meta.last_seen` đi lùi**: `first_seen` dùng `LEAST` nhưng `last_seen` lấy `EXCLUDED` vô điều kiện ⇒ `backfill` sau `ingest` rewind về 2022-01-13 | `GREATEST(...)`; 3 test, trong đó một test gọi **chính** `upsert_symbol_meta` chứ ⛔ không dựng lại câu SQL |
| P1.2 | **`query_ohlcv` so `timestamptz` với datetime naive** ⇒ trên VPS chạy UTC, **mất một phiên ở mỗi biên**. Cùng họ lỗi #4 của project cũ, ở đường đọc | Thêm `db.market_boundary()`; `query_ohlcv` nhận `tz_name`; 2 test (trước đó ⛔ **không có test nào** cho `query_ohlcv`) |
| P1.3 | **Guard số dòng của `migrate --apply` rỗng nghĩa**: `count_rows` bắt `Exception` trần ⇒ bảng biến mất vẫn in "All migrations applied" màu xanh | `count_rows` dùng `to_regclass`: `None` **chỉ** nghĩa là bảng không tồn tại, lỗi khác thì raise; CLI exit 1 khi `before` có mà `after` không; 4 test |

**P2**

| # | Phát hiện | Sửa |
|---|---|---|
| P2.1 | **Cờ `partial` sai khi thứ Sáu là ngày lễ**: `day_of_week < 4` ⇒ tuần kết thúc thứ Năm bị gắn `partial` **mãi mãi**, và với `keep_partial=False` (đường backtest) **cả tuần biến mất** | `partial` = "chỉ tuần mới nhất của mã này, và chưa tới thứ Sáu"; 4 test, trong đó một test kiểm đúng tuần lễ-thứ-Sáu còn sống sau resample |
| P2.2 | **Lưu dữ liệu của phiên khác mà ⛔ không cảnh báo** — và `test_bar_date_comes_from_the_file_not_the_request` **ghim** hành vi đó với docstring nói ngược | `SessionResult.dates` + `date_mismatch`; `fetch_session` log, `ingest` đẩy vào `report.warnings`; sửa docstring của test cũ; 4 test mới |
| P2.3 | **`repair_zero_prices` sinh NaN và bỏ sót**: chỉ chạy khi `close == 0`, và dòng đầu tiên của một mã để lại NaN | Vá theo **mọi** cột giá; dòng còn NaN thì **loại** kèm log — để ⛔ không bất đối xứng với `finalize()` ở đường ghi; 2 test |

**P3 — 14 điểm, đã sửa hết**

`--count 0` nạp 5 phiên · `--date` + `--count` cùng lúc im lặng · guard retention im lặng khi không đọc được (`has_timescaledb` + `_retention_or_exit`) · `_bool` nhận giá trị lạ âm thầm · `Decimal` không hữu hạn (`NAV_VND=Infinity` qua được validate) · `count_rows` f-string → `KNOWN_TABLES` · `symbol_meta` định nghĩa hai lần (có test so cột) · `upsert_symbol_meta` gọi mỗi ngày → gom một lần · `sleep` sau ngày cuối · `iter_sessions` chết (xoá) · thông điệp `check_price_unit` lệch ngưỡng · warm-up hardcode timeout · `logging.basicConfig` ở mức module → chuyển vào callback · extra `vnstock` trỏ package quarantine (xoá).

### File đã thay đổi

🔬 `git diff --stat`: **18 file sửa, +1.310 / −165**, cộng 2 file mới.

| File | Việc |
|---|---|
| `ptkt/data/db.py` | `KNOWN_TABLES`, `count_rows` viết lại, `InitReport`, `init_db` trả báo cáo, `has_timescaledb`, `market_boundary`, `upsert_symbol_meta` dùng `GREATEST`, `repair_zero_prices` viết lại |
| `ptkt/cli.py` | Lệnh `init-db` **mới**; `migrate --apply` gọi `init_db` trước; `_print_init_report`, `_retention_or_exit`, `_configure_logging`; validate `--count`; guard bảng biến mất |
| `ptkt/config.py` | `_bool` raise thay vì âm thầm `False`; `_decimal` từ chối `NaN`/`Infinity`; comment đơn vị giá viết lại |
| `ptkt/data/ingest.py` | `_merge_symbol_meta` thay `_symbol_meta_rows`; gom `symbol_meta` một lần; ⛔ không sleep sau ngày cuối; cảnh báo lệch ngày; xoá `iter_sessions` |
| `ptkt/data/sources/vn_cafef.py` | `SessionResult.dates` + `date_mismatch`; `make_session(timeout)`; thông điệp đơn vị giá khớp ngưỡng |
| `ptkt/data/resample.py` | `partial` tính lại; ghi chú `sessions`/`partial` ⛔ không vào DB được |
| `ptkt/data/migrations/001`, `002` | Bọc `DO $$` + `to_regclass`; `002` thêm hàng rào PK và chunk nén |
| `.env.example`, `pyproject.toml` | Đơn vị giá; bỏ extra `vnstock` |
| `README.md` | §0 thêm `init-db` và giải thích thứ tự; §3b thêm bước dựng schema; §3c bảng migration viết lại + cảnh báo chunk nén; §7 nói thẳng lỗ hổng vừa sửa; §10 cấu trúc; §12 trỏ `rollout-plan.md` |
| `docs/rollout-plan.md` | **mới**, 7 mục: ⭐ ba cổng chặn G1/G2/G3 · Phase 2→10 kèm "xong khi" đo được · deploy VPS · 5 rủi ro làm sai kết quả |
| `memory/MEMORY.md` | Thêm section "đường dựng DB mới từng không tồn tại"; thêm quyết định 2026-12-10; **sửa tại chỗ** dòng trỏ kế hoạch ngoài repo → `docs/rollout-plan.md`; 3 dòng mới ở "Môi trường phát triển" |
| 6 file test | 115 → **168** |

### Quyết định đáng giữ

- **`migrate --apply` tự chạy `init_db()` trước** thay vì bắt người dùng nhớ hai lệnh. Lý do: một đường đi đúng cho **cả** DB trắng và DB của project cũ thì ⛔ không có cơ hội làm sai thứ tự. `ptkt init-db` vẫn tồn tại riêng để **xem** trạng thái schema mà ⛔ chưa chạm migration.
- **`001`/`002` là no-op trên DB trắng, ⛔ không phải lỗi.** Chúng là migration cho DB của project cũ; "không có việc gì làm" ⛔ không được là lỗi.
- **`count_rows` phân biệt "bảng không tồn tại" với "không đếm được".** Một phép kiểm không chạy được ⛔ không phải một phép kiểm đã pass — đó chính là cách guard cũ trở thành rỗng nghĩa.
- **`partial` = "tuần mới nhất và chưa tới thứ Sáu"**, ⛔ không phải "tuần này không có thứ Sáu". Một tuần là xong khi đã có phiên muộn hơn, bất kể nó kết thúc vào thứ mấy.
- **`repair_zero_prices` loại dòng không vá được** thay vì trả NaN, để hai đường đọc/ghi đồng ý với nhau về "một nến dùng được là gì".
- **Lộ trình vào repo** (`docs/rollout-plan.md`) thay vì plan file ngoài repo.

## Correction

1. ❗**Test `test_bar_date_comes_from_the_file_not_the_request` của session trước có docstring nói ngược điều nó chứng minh.** Nó ghi "A mislabelled archive must not silently shift a session" nhưng điều nó chứng minh là bars **có** được lưu cho ngày 4 khi xin ngày 8 — và lưu **lặng lẽ**. Đã sửa docstring và thêm hai test cho tính chất thật sự cần (có cảnh báo). ⇒ Cùng loại sai lầm với `Correction` #2 của session 2026-12-09, nhưng ở dạng khác: không phải test pass rỗng nghĩa, mà là test **đặt tên sai** cho điều nó kiểm.
2. ❗**Test đầu tiên tôi viết cho P0.2 tự vướng chính comment nó bảo vệ.** Tôi assert rằng câu sai cũ ⛔ không còn trong `config.py` — nhưng comment mới **trích lại** câu đó để giải thích, nên test fail vì đúng cái text sửa lỗi. Đã đổi sang assert điều hai file **có** nói, và ghi lý do vào docstring của test. ⇒ Bài học: assert sự **vắng mặt** của một chuỗi trong tài liệu là một phép kiểm giòn.
3. **Assertion `BEGIN`/`END` của tôi cho khối PL/pgSQL sai**: `END IF;` cũng chứa `END` ⇒ 1 vs 5. Đổi sang cặp ` THEN` / `END IF;`.
4. **Fixture `fake_fetcher` của session trước trả archive 2026-12-08 cho **mọi** ngày được xin.** Khi cảnh báo lệch ngày của P2.2 được thêm vào, 1 test cũ fail — đúng chức năng, sai fixture. Đã thêm `build_archive_for(day)`. ⇒ Fixture không trung thực với nguồn thật thì sớm muộn cũng chặn một phép kiểm đúng.
5. **Kế hoạch lượt này nói "sửa `tests/test_db.py:234-240` docstring vì nó không còn mô tả DB trắng".** Thực tế tôi giữ nguyên test đó (nó vẫn kiểm đúng việc "một migration lỗi thì dừng các file sau") và thay vào đó viết **test mới** `test_migrations_for_the_old_database_are_no_ops_on_a_new_one`. Lý do: điều cần ghim là **hàng rào `to_regclass`**, ⛔ không phải cách diễn đạt của một test khác.
6. **`MEMORY.md` ghi hai file credential bị chặn ở `.gitignore` "dòng 24–25" — dữ kiện đó đã lệch.** 🔬 **MEASURED** 2026-12-10: `git check-ignore -v` trả **`.gitignore:38`**, một luật `/materials/stock-screener` loại **cả cây**, được thêm sau session trước. Bảo vệ **mạnh hơn** trước chứ ⛔ không yếu hơn, nên ⛔ không có rủi ro mới. Đã sửa `MEMORY.md` **tại chỗ**. ⚠️ Dòng 38 nằm dưới tiêu đề `# OS và editor` — đặt sai chỗ, vô hại; ⛔ tôi không tự di chuyển một dòng do người thêm.

## Chưa xác minh / chưa làm

⭐ Mục quan trọng nhất của log này.

1. ❗**Cổng G1 vẫn ĐÓNG. Toàn bộ đường ghi vào DB vẫn chưa chạy thật một lần nào.** 🔬 **MEASURED** 2026-12-10: `.env` tồn tại nhưng **rỗng** (0 dòng ⇒ ⛔ không có `DATABASE_URL`), `docker` ⛔ không có trên máy này. ⇒ `init_db`, `apply_migrations`, mọi upsert và cả ba file migration **vẫn chưa chạm một server PostgreSQL nào**.
   ❗**Nói thẳng về giới hạn của lượt này:** fix P0.1 làm cho đường dựng DB **có thể** chạy; nó ⛔ **không** chứng minh rằng nó **đã** chạy.
2. ⚠️ **Cú pháp PL/pgSQL của các khối `DO $$` trong `001`/`002` chưa được PostgreSQL parse lần nào.** Thay thế đã làm được: một test kiểm dollar-quote cân bằng, `DO $$` khớp `END $$;`, và ` THEN` khớp `END IF;`. ⛔ **Không** bắt được: tên cột của `timescaledb_information.chunks`, `is_compressed` có đúng tên không, `PERFORM remove_retention_policy(...)` có chạy trong một DO block không.
3. ⚠️ **Nhánh "chunk đã nén" của `002` chưa chạy lần nào**, và chính nó là nhánh có khả năng gặp DB của project cũ (project cũ nén sau **1 ngày**).
4. ⚠️ **`remove_retention_policy` nhận `REGCLASS` nên lỗi trên bảng không tồn tại** — đây là lý do chính để bọc `001`, nhưng nó vẫn là ⚠️ **UNVERIFIED** (suy ra từ chữ ký hàm, ⛔ chưa đo). ⭐ Phần sửa ⛔ **không phụ thuộc** vào câu trả lời: hàng rào `to_regclass` đúng trong cả hai trường hợp, và `002` thì chắc chắn lỗi (`ALTER TABLE` trên bảng không tồn tại) nên lỗ hổng P0.1 đứng vững bằng bằng chứng ✅ **REPO** một mình.
5. ⚠️ **`GREATEST`/`LEAST` với `NULL`**: PostgreSQL bỏ qua `NULL` nên một `first_seen` đang `NULL` ⛔ không đầu độc kết quả. ⚠️ **UNVERIFIED** trên server thật.
6. ⚠️ **CafeF có rate-limit hay không: vẫn chưa biết.** Lượt này chỉ gọi **1** request (2026-12-09), ⛔ không đủ để kiểm lại hiện tượng ~31 request của 2026-12-09.
7. ⚠️ **Giờ CafeF công bố zip: vẫn chưa đo.** Là bước đầu tiên của Phase 8 trong `docs/rollout-plan.md`.
8. ⚠️ **Dữ liệu CafeF đã điều chỉnh chia tách/cổ tức hay chưa: vẫn chưa biết.**
9. ⛔ **Gate vốn hoá vẫn không có nguồn.** 🔬 CafeF chỉ có 7 cột. Đã chuyển thành lý do để làm Phase 9 sớm.
10. ⛔ **QMV chưa gọi lần nào**; client ⛔ chưa viết.
11. ⛔ **`resample.to_weekly` vẫn chưa được nối vào ingest.** Lượt này ⛔ không nối, và nêu rõ **vì sao**: `sessions`/`partial` ⛔ không nằm trong `OHLCV_COLUMNS` ⇒ cần một quyết định ở Phase 2.
12. ⛔ **Chưa chạm Phase 2**: ⛔ không Ichimoku, ⛔ không ATR, ⛔ không tín hiệu nào.

## Follow-up đề xuất

**Cần người quyết định** (không đổi so với session trước, và vẫn đang chặn):

1. ❗**Xoá `materials/stock-screener/login_api.txt` + `.env.debug.7z`, đổi mật khẩu QMV.**
2. ❗**Cấp `DATABASE_URL`** để mở **cổng G1**. ⇒ Mở được nó là đóng lại các mục "chưa xác minh" #1–#5 ở trên trong một lượt.
3. ❗**Quyết định phạm vi backtest** (5 năm / FireAnt / nguồn thứ ba). `docs/rollout-plan.md` §4 Phase 3 đã nêu hệ quả định lượng: kịch bản "chỉ vùng đáy" cho ~25–50 giao dịch trong 15 năm ⇒ với 5 năm có thể chỉ còn ~8–17, ⛔ quá mỏng để SQN có nghĩa.

**Việc kỹ thuật tiếp theo:**

4. Mở **G1** theo đúng checklist của `docs/rollout-plan.md` §2, gồm phép kiểm "`ingest` hai lần ⇒ `count(*)` ⛔ không đổi" và "`ingest` rồi `backfill` ⇒ `last_seen` ⛔ không đi lùi".
5. Phase 2 — engine KT06, kèm **G2**. Quyết định luôn chuyện ghi nến `1W` (mục "chưa xác minh" #11).
6. Đo giờ công bố của CafeF (3 phiên) để đặt lịch scheduler.

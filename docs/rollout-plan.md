# Lộ trình triển khai sản phẩm

Từ trạng thái hôm nay tới một bot Telegram sống 24/7 trên VPS.

> Luật ghi file này: [AGENTS.md](../AGENTS.md) §4 — tiếng Việt có dấu, mỗi dữ kiện kèm tag nguồn gốc (✅ **REPO** · 🔬 **MEASURED** · ✅ **WEB** · ⚠️ **UNVERIFIED**), ngày dạng `YYYY-MM-DD`, mọi tham chiếu kèm `file:dòng`.

---

## 0. File này là gì, và ⛔ không là gì

| File | Trả lời câu hỏi |
|---|---|
| **File này** | **Việc gì làm trước việc gì, và làm sao biết một bước đã xong** |
| [`../README.md`](../README.md) | Chạy hệ thống thế nào, hôm nay |
| [`methodology-mapping.md`](methodology-mapping.md) | Một luật nghiệp vụ đến từ dòng nào của giáo trình |
| [`../memory/MEMORY.md`](../memory/MEMORY.md) | Những dữ kiện ⛔ không suy ra được từ code |
| `../memory/sessions/` | Lượt làm việc nào đã làm gì, và cái gì **chưa** được xác minh |

⛔ File này **không** nhân bản bốn file kia — nó trỏ tới chúng. Hai tài liệu nói cùng một chuyện là cách một repo bắt đầu tự nói dối (`AGENTS.md` §3.2), và chuyện đó đã xảy ra thật một lần trong project này: xem [§1.2](#12-ba-điều-rút-ra-từ-ba-lượt-đầu).

File này ⛔ cũng **không** phải lời hứa về thời gian. Nó là thứ tự phụ thuộc cộng với tiêu chí "xong khi" **đo được**. ⛔ Không có ngày dự kiến nào, vì ⛔ chưa có một phase nào được đo để suy ra tốc độ.

---

## 1. Trạng thái hôm nay (2026-12-10)

### 1.1 Cái gì chạy được

🔬 **MEASURED** 2026-12-10, `.venv` Python 3.11.9 trên Windows 11: `pytest` **168 passed**, `ruff check .` sạch.

| Phase | Trạng thái |
|---|---|
| **0. Bootstrap** | ✅ xong 2026-12-07 — `pyproject.toml`, `.env.example`, `ptkt/config.py`, `ptkt/cli.py`, `methodology-mapping.md` |
| **1. Tầng dữ liệu** | ✅ xong 2026-12-09, ⚠️ **chưa chạm DB thật** — `vn_cafef.py`, `db.py`, 3 migration, `ingest.py`, `resample.py` |
| **2 → 10** | ⛔ chưa bắt đầu |

Bảng lệnh nào chạy, lệnh nào `exit 2`: `README.md` §7. ⭐ Một lệnh chưa làm thì **báo lỗi**, ⛔ không trả kết quả rỗng — với một screener, kết quả rỗng đọc thành "hôm nay không có cơ hội", một câu trả lời sai đang đội lốt câu trả lời đúng.

### 1.2 Ba điều rút ra từ ba lượt đầu

Ghi ở đây vì chúng đổi **cách làm việc**, ⛔ không chỉ đổi code:

1. ❗**"Đã có test" ⛔ không giống "đã chạy".** Tầng dữ liệu có 115 test xanh trong khi ⛔ **không có cách nào dựng được một database mới**: `init_db()` (`ptkt/data/db.py`) là thứ duy nhất tạo được bảng `ohlcv`, và ⛔ không có lệnh nào gọi tới nó. Quy trình mà `README.md` §0 hướng dẫn **không chạy được**. Phát hiện trong code review 2026-12-10, sửa cùng ngày bằng `ptkt init-db`. ⇒ Mọi phase từ nay phải có một tiêu chí "xong khi" **chạy thật**, ⛔ không phải một con số test.
2. ❗**Hai tài liệu từng nói ngược code về đơn vị giá.** `ptkt/config.py` và `.env.example` đều khẳng định "chuẩn hoá về VND ngay tại tầng ingest", trong khi code lưu **đúng đơn vị nguồn** (KVND). Hệ quả nếu không phát hiện: Phase 2 so `close` 7,20 với `MIN_PRICE_VND=10000` và **loại sạch thị trường**. ⇒ Khi một hằng số nghiệp vụ xuất hiện ở hai chỗ, chỗ thứ hai phải có **test ghim**.
3. ❗**Một con số copy từ tài liệu mà chưa đo là một con số sai.** `CAFEF_BACKFILL_START` ban đầu đặt `2010-01-01` theo kế hoạch; 🔬 đo xong mới biết CafeF chỉ lùi tới **2022-01-13** ⇒ mốc cũ sẽ tiêu ~3.100 request vào 404 chắc chắn.

### 1.3 ❗Ba việc cần **người** quyết, ⛔ agent không tự quyết được

| # | Việc | Nó chặn cái gì |
|---|---|---|
| 1 | **Xoá `materials/stock-screener/login_api.txt` và `.env.debug.7z`, rồi đổi mật khẩu QMV.** ✅ **REPO** `login_api.txt` chứa một capture đăng nhập thật (`UserName=`, `Password=`, `ASP.NET_SessionId`). Cả hai đã bị `.gitignore` chặn (dòng 24–25, đã xác minh bằng `git check-ignore`) nhưng **vẫn nằm trên đĩa**. Mọi thứ hữu ích đã rút ra vào `MEMORY.md` | ⛔ Không chặn phase nào, nhưng là rủi ro đang mở |
| 2 | **Cấp `DATABASE_URL`** (hoặc dựng TimescaleDB 2.24-pg17 bằng Docker) | ⛔ Chặn **G1**, và G1 chặn mọi phase còn lại |
| 3 | **Phạm vi backtest**, sau khi biết CafeF chỉ cho ~5 năm | ⛔ Chặn **Phase 3** |

Chi tiết lựa chọn cho #3 ở [§4, Phase 3](#phase-3--backtest-và-xếp-hạng).

---

## 2. ⭐ Ba cổng chặn

Đây là phần quan trọng nhất của file này. Mỗi cổng là một phép kiểm **chạy thật**, ⛔ không phải một bản tự đánh giá. ⛔ **Không vượt qua một cổng khi nó chưa xanh** — mỗi cổng chặn đúng một loại sai lầm mà nếu đi qua thì **mọi thứ xây lên trên đó đều vô nghĩa**, chứ không phải chỉ chậm.

### G1 — Tầng ghi DB chạy thật một lần

**Chặn:** Phase 2 và mọi phase sau.

**Vì sao:** 🔬 **MEASURED** 2026-12-10, ⛔ **không đổi** khi kiểm lại 2026-12-15: `.env` tồn tại nhưng **rỗng**, `docker` ⛔ không có trên máy phát triển (và `make` cũng ⛔ không có). ⇒ `init_db`, mọi hàm upsert và **cả ba file migration** chưa chạm một server PostgreSQL nào. Mọi câu lệnh do SQLAlchemy sinh đã được compile bằng dialect `postgresql`, nhưng việc đó ⛔ không kiểm được: cú pháp PL/pgSQL của các khối `DO $$`, hay `CREATE TABLE … PARTITION OF` có chạy đúng không.

**Mở cổng:** ⭐ Từ 2026-12-10 đã có artifact để chạy — thứ tự đầy đủ kèm tiêu chí từng bước ở [`deployment.md`](deployment.md) §2:

```bash
make image            # build, VÀ tự kiểm 3 file .sql đã vào bản install
make up               # PostgreSQL 17 thuần, đợi tới khi healthcheck xanh
make smoke            # image đọc được file migration của chính nó
make init             # thứ DUY NHẤT tạo được bảng ohlcv và hai partition của nó
# ⭐ rồi kiểm partition bằng SQL — deployment.md §2 bước 4b
make migrate          # đọc SQL trước (dry-run là mặc định)
make migrate-apply    # tự chạy init-db trước, rồi 001 → 002 → 003
make status
make ingest           # phiên gần nhất
make ingest           # chạy lại: upsert phải ⛔ KHÔNG nhân đôi số dòng
make weekly           # ⭐ dựng interval='1W' từ 1D đã lưu
make weekly           # chạy lại: cũng ⛔ KHÔNG được nhân đôi
```

⚠️ Cái còn thiếu để mở cổng giờ ⛔ **không** phải code, mà là **một máy có Docker** và một `.env` đã điền (🔬 `.env` hiện **rỗng**). Lượt 2026-12-10 chuyển G1 từ *"chưa có artifact để thử"* sang *"có artifact, chờ một máy"* — ⛔ nó **không** mở cổng, và lượt 2026-12-15 cũng ⛔ không.

⭐ **Một may mắn, ghi lại vì nó sẽ ⛔ không lặp lại:** PostgreSQL ⛔ **không có** `ALTER TABLE … PARTITION BY`, nên chuyển một `ohlcv` đã tồn tại sang partitioned đòi dump-and-reload. Nhưng 🔬 **G1 chưa từng mở** ⇒ ⛔ không có `ohlcv` nào tồn tại ở bất cứ đâu ⇒ đổi schema ngày 2026-12-15 là **miễn phí**. ❗Sau khi G1 mở, mọi thay đổi schema kiểu này đều **đắt**.

**Xong khi** — mọi dòng dưới đây đã quan sát được, ⛔ không phải suy ra:

| Phép kiểm | Mong đợi |
|---|---|
| `ptkt init-db` | `ohlcv partitions: ohlcv_1d, ohlcv_1w`, `retention policies: none` |
| ⭐ `pg_inherits` của `ohlcv` | Đúng **hai** partition, ⛔ **không** có DEFAULT partition ([`deployment.md`](deployment.md) §2 bước 4b) |
| `ptkt migrate --apply` trên DB trắng | 3 file **applied**, ⛔ không file nào lỗi vì "relation does not exist" |
| `ptkt db-status` | `min(ts)`/`max(ts)`/`count(*)` in ra được |
| `ptkt ingest vn` hai lần liên tiếp | `count(*)` ⛔ không đổi lần thứ hai |
| `ptkt ingest vn` rồi `ptkt backfill vn --start <cũ>` | `symbol_meta.last_seen` ⛔ **không đi lùi** (đây là lỗi `GREATEST` đã sửa 2026-12-10, nhưng chỉ DB thật chứng minh được) |
| ⭐ `ptkt resample-weekly vn` hai lần liên tiếp | Số dòng `ohlcv_1w` ⛔ không đổi lần thứ hai, **và** một tuần đã kết thúc có `partial = false` |
| ⭐ Ghi một `interval` lạ | INSERT **fail** với `no partition of relation "ohlcv" found for row` — ⭐ thất bại **ồn ào** là hành vi mong muốn |
| `make image` | In `migration files: 3 in the source tree, 3 in the installed package` — ⭐ phép kiểm cho lỗi đóng gói đã sửa 2026-12-10 |
| `make smoke` | `ptkt migrate` **trong container** liệt kê được cả ba file `.sql` |
| `make up` | healthcheck của `db` chuyển `healthy`; `depends_on.condition` thật sự chờ nó |
| ⭐ `EXPLAIN (ANALYZE, BUFFERS)` cho `lookback` | `Index Scan Backward` chứ ⛔ không `Seq Scan` — ⚠️ nếu `Seq Scan` thì đổi sang `LATERAL` ([`server-sizing.md`](server-sizing.md) §8) |

⇒ Mở được G1 là trả lời xong **6 trong các điểm "chưa xác minh"** của session log 2026-12-09, **cộng** toàn bộ phần ⚠️ UNVERIFIED của `deploy/` và những con số PostgreSQL ở [`server-sizing.md`](server-sizing.md) §8.

### G2 — Ichimoku ⛔ không look-ahead

**Chặn:** Phase 3 và mọi phase sau.

**Vì sao:** ✅ **REPO** project cũ `materials/stock-screener/app/src/ichimoku.py:419` đổi tên `ICS_26` → `chikou_span` rồi so `chikou_span` với `close` **cùng dòng** (`:118-123`, `:531`, `:543`). Chikou Span là giá đóng cửa vẽ **lùi** 26 phiên. Nếu `ICS_26 = close.shift(-26)` thì mỗi dòng đang nhìn giá 26 phiên **tương lai** ⇒ `early`, `KM1`, `KJ1` và mọi chuỗi golden/silver đều sai. ⚠️ `pandas_ta` làm gì thì vẫn **UNVERIFIED** (🔬 2026-12-09: cả ba nhánh GitHub trả 404, `www.pandas-ta.dev` ⛔ không phân giải DNS) — và thiết kế ⛔ **không phụ thuộc** vào câu trả lời đó.

**Mở cổng — ba phép kiểm:**

1. **Test bất biến.** Cắt dữ liệu ở phiên `t` ⇒ mọi giá trị chỉ báo tại `t` phải **bằng** giá trị tại `t` khi tính trên dữ liệu đầy đủ. ⭐ Đây là phép kiểm chứng minh code mới đúng mà ⛔ không cần biết `pandas_ta` làm gì.
2. **`kumo_top` ⛔ không bao giờ là 0.** Chuỗi 30 nến (ngắn hơn 52+26 nên mây chưa tính được) ⇒ `signal_buy_km2` và `signal_buy_kj2` phải **toàn False**, ⛔ không phải toàn True. Đây là lỗi #2 của project cũ: `fillna(0)` (`ichimoku.py:427`) biến `close > kumo_top` thành `close > 0` = **luôn đúng**.
3. **Đối chiếu với project cũ trên cùng một ngày.** Chạy `ptkt scan` và `app/src/screener.py` trên cùng dữ liệu, so danh sách mã theo từng loại tín hiệu. ⭐ Phép kiểm mạnh nhất có được. ⛔ **Mọi chỗ lệch phải truy được về một trong bốn lỗi đã biết** (`MEMORY.md`, section "bốn lỗi"); ⛔ không được để một chỗ lệch mà không giải thích.

**Xong khi** cả ba xanh và chỗ lệch nào cũng có một dòng giải thích trong session log.

### G3 — Guard chặn được số bịa

**Chặn:** bật chat 1-1 bằng LLM cho người thật.

**Vì sao:** Quyết định của người dùng 2026-12-07 ghi rõ ⛔ **LLM bịa số là rủi ro lớn nhất của tầng này**. Engine tính **mọi** con số; Claude API chỉ **diễn giải**.

**Mở cổng — test tiêm:** đưa một JSON card thật nhưng ép model (bằng prompt test) viết một con số ⛔ không có trong card ⇒ `narrate/guard.py` phải **fail** và rơi về template. Chạy trên ≥20 mã thật, đếm tỷ lệ guard fail và ghi vào session log.

**Xong khi** test tiêm fail đúng như thiết kế, **và** push vào channel ⛔ không gọi LLM lần nào (channel dùng template, ⛔ không phụ thuộc guard).

---

## 3. Luật áp dụng cho mọi phase

| # | Luật | Vì sao |
|---|---|---|
| 1 | ⭐ **Mỗi phase sửa `docs/methodology-mapping.md` cùng lúc với code.** Sửa một con số trong code mà ⛔ không sửa dòng tương ứng ở đó là đang đi lệch khỏi phương pháp mà ⛔ không ghi lại | File đó là **hợp đồng** giữa code và giáo trình |
| 2 | **Kết thúc phase: session log `status: done` + đẩy dữ kiện bền lên `MEMORY.md`** (`AGENTS.md` §3.5) | Một hành động không được ghi lại thì coi như đã không xảy ra |
| 3 | ⛔ **Hệ thống không phát ra price target.** Ràng buộc của chính phương pháp, ⛔ không phải lựa chọn kỹ thuật ⇒ ⛔ đừng "sửa" nó ở phase sau | 4 nguồn, `README.md` §9 |
| 4 | **Mọi tin nhắn kết thúc bằng câu miễn trừ, do code nối vào** chứ ⛔ không tin LLM tự thêm | `materials/kt07/ai-assistant/claude-skill/kt07-chart-analyst/SKILL.md:28` |
| 5 | ⛔ **Mọi mốc thời gian đi qua `LOCAL_TZ`.** VPS chạy UTC | Ruff đã bật rule `DTZ`. ⚠️ Nó ⛔ không bắt được datetime naive do **pandas** sinh — đó đúng là lỗi P1.2 của review 2026-12-10 (`db.market_boundary`) |
| 6 | **Giá lưu đúng đơn vị nguồn** (KVND), nhân `price_to_vnd` **tại chỗ dùng** | `ptkt/data/db.py:20-24`. ❗Xem [§1.2](#12-ba-điều-rút-ra-từ-ba-lượt-đầu) #2 |

---

## 4. Phase 2 → 10

Thứ tự có hai chỗ **cố ý** khác với trực giác:

- **Phase 3 (backtest) đứng trước Phase 4 (KT07).** Nó là thứ duy nhất biến các con số của giáo trình thành số đo trên dữ liệu thật. Nếu trọng số đo ra lệch nhiều so với `bai7.md` thì thiết kế score ở Phase 5 phải đổi — biết sớm thì rẻ.
- **Phase 6 (bot + template) đứng trước Phase 7 (LLM).** Để bot chạy được và kiểm chứng được mà ⛔ chưa tốn một đồng API nào.

### Phase 2 — engine KT06

**Chặn bởi:** G1. **Mở ra:** G2.

| Việc | Ghi chú |
|---|---|
| `ichimoku.py` **tự cài** | ⛔ Bỏ `pandas_ta`. ~30 dòng, để kiểm soát quy ước dịch chuyển của Chikou |
| `atr.py` | `ATR_PERIOD=20` (giáo trình tự xung đột: `bai8.md:332` ghi 14, `bai6.md:762` ghi 20) |
| Port `is_support_test` | ⭐ `materials/stock-screener/app/src/detect_patterns.py:7-51` — vectorised, ⛔ không look-ahead, là hạt nhân của KM2/KJ1/KJ2 |
| 5 tín hiệu mua: `KJ1`, `KJ2`, `KM1`, `KM2`, `early` | ❗Prototype `materials/kt06/screener/ichimoku.py` ⛔ **không cài** KJ1/KJ2/KM1/KM2 — nó chỉ quét `early`, thứ xếp **cuối** bảng SQN (`bai7.md:174-199`) |
| `stage.py` — 4 giai đoạn thị trường | `methodology-mapping.md` §2.4 |
| `structure.py` — cấu trúc chuẩn bị, Sakata | §2.5 |
| 3 gate sân chơi, tính trên **nến gần nhất** | ❗Gate vốn hoá ⛔ **chưa có nguồn**: 🔬 CafeF chỉ có 7 cột. Xem Phase 9 |
| `ptkt scan` | ⭐ **Phải truyền `lookback=cfg.gates.min_bars_daily`** — xem khối "đọc nông / lưu sâu" bên dưới |
| ✅ **Đã quyết 2026-12-15:** nến tuần `1W` ghi vào DB thế nào | ✅ **REPO** `ohlcv` có thêm hai cột `sessions` (`SmallInteger`) và `partial` (`Boolean`), và được **LIST partition theo `interval`** ⇒ `ohlcv_1d` và `ohlcv_1w` là hai bảng vật lý. Lệnh `ptkt resample-weekly` ghi `1W`. ❗`upsert_ohlcv` đưa cả hai cột vào **cả** `VALUES` lẫn `DO UPDATE SET`, nếu ⛔ không thì một tuần đã kết thúc sẽ giữ `partial=true` vĩnh viễn |

#### ⭐ Quyết định "đọc nông / lưu sâu" — việc **còn phải nối** trong Phase 2

Ngày **2026-12-15**, `query_ohlcv` nhận thêm tham số `lookback: int | None` = "N nến gần nhất **mỗi mã**", cài bằng `row_number() OVER (PARTITION BY market, symbol, interval ORDER BY ts DESC)`.

| Lệnh | `lookback` | Vì sao |
|---|---|---|
| `scan` | ⭐ `cfg.gates.min_bars_daily` (= 250), ⛔ **không hardcode** | 🔬 Đọc đủ lịch sử tốn **482,5 MB** đỉnh RSS; 250 nến tốn ⚠️ ~150 MB |
| `backtest` | ⛔ **không truyền** | Cần đủ lịch sử theo định nghĩa |
| `analyze` | ⛔ **không truyền** | Một mã, ⛔ không tốn RAM đáng kể |

❗**Trạng thái thật, 2026-12-15:** `lookback` ✅ **đã có trong `query_ohlcv` và có test**, nhưng ⛔ **chưa được truyền ở đâu cả** — vì `ptkt scan` vẫn `_not_implemented` (exit 2). ⇒ Nối nó vào là **việc của Phase 2**, và nó nằm trong danh sách "xong khi" bên dưới. ⛔ Đừng coi con số ~150 MB ở [`server-sizing.md`](server-sizing.md) §2.1 là hành vi hiện tại — nó là **năng lực**.

**Xong khi:** `ptkt scan` ra bảng theo loại tín hiệu trên dữ liệu thật, **và** nó gọi `query_ohlcv(..., lookback=cfg.gates.min_bars_daily)` với một test ghim rằng con số đến từ config chứ ⛔ không phải hằng số; **G2 xanh**.

### Phase 3 — backtest và xếp hạng

**Chặn bởi:** G2, và quyết định #3 của người dùng ([§1.3](#13-ba-việc-cần-người-quyết-agent-không-tự-quyết-được)).

❗**Phạm vi đã thu hẹp so với kế hoạch ban đầu.** 🔬 **MEASURED** 2026-12-09 bằng dò nhị phân: CafeF chỉ lùi tới **2022-01-13** ⇒ **~5 năm** (~1.270 phiên), ⛔ **không phải 15 năm**. Backtest tham chiếu của `bai7.md` chạy 808 mã trên **2010–2024** ⇒ ⛔ **không tái lập được** chỉ bằng CafeF.

⚠️ Và đây là chỗ nguy hiểm: kịch bản "chỉ vào lệnh ở vùng đáy" của `bai7.md:242-274` chỉ cho **~25–50 giao dịch trong 15 năm**. Với 5 năm, con số đó có thể là **~8–17 giao dịch** — ⛔ quá mỏng để SQN có ý nghĩa thống kê. ⇒ Đừng để Phase 3 tự phát hiện điều này sau khi đã chạy xong.

Ba lựa chọn, cần người chọn **trước** khi Phase 3 bắt đầu:

| Lựa chọn | Hệ quả |
|---|---|
| **(a)** Nhận 5 năm, ghi rõ giới hạn | Nhanh nhất. ⚠️ Trọng số score sẽ dựa trên một mẫu nhỏ ⇒ phải ghi nhãn ⚠️ trong mọi tin nhắn dùng tới score |
| **(b)** Lấy lịch sử sâu từ **FireAnt** | ✅ **REPO** `materials/kt06/screener/fireant_reader.py:79-93` đòi app FireAnt desktop ⇒ ⛔ chỉ chạy trên máy Windows, là một **backfill chạy tay** qua SSH tunnel, ⛔ không bao giờ nằm trong scheduler |
| **(c)** Tìm nguồn thứ ba | ⚠️ Chưa khảo sát nguồn nào |

| Việc | Ghi chú |
|---|---|
| `backtest/engine.py`, `metrics.py` | SQN, expectancy, profit factor, win rate, max DD theo R |
| **15 kịch bản** = 5 entry × 3 trailing, cộng biến thể "chỉ vùng đáy" | `methodology-mapping.md` §5 |

**Xong khi:** bảng SQN 🔬 **MEASURED** trên dữ liệu của repo này, **so thứ hạng** (⛔ không so con số — dữ liệu khác) với `bai7.md:174-199`.

❗**Phép kiểm chéo quan trọng nhất:** nếu `early` ⛔ **không** ở cuối bảng thì khả năng cao **look-ahead vẫn còn** ⇒ dừng lại và điều tra, ⛔ đừng dùng trọng số đó. ⚠️ Lưu ý thứ hạng ở vùng đáy **đảo** so với toàn bộ: KJ2 tốt hơn KJ1 khi mua đáy (`bai7.md:262-268`).

⇒ **Trọng số score của Phase 5 lấy từ đây**, ⛔ không lấy từ bảng của giáo trình.

### Phase 4 — engine KT07

**Chặn bởi:** G1 (cần 250 nến/mã — 🔬 5 năm của CafeF **thừa sức** đáp ứng).

`volume_profile.py` · `swings.py` · `range_detect.py` · `wyckoff.py` · `vsa.py` · `accum_vs_dist.py` · `poe.py` · `cvd.py`.

⚠️ **Rủi ro của chính phương pháp, ⛔ không phải của code:** Wyckoff là **khung tư duy, ⛔ không phải hệ thống tín hiệu** (`materials/kt07/KT07-Phuong-phap-tong-hop.md:684`), và phân biệt tái tích lũy với phân phối là "chén thánh" mà người học lâu năm vẫn nhầm (`:876`). ⇒ Output ⛔ **không kết luận một chiều**: xuất **điểm có dấu + từng tiêu chí** của bảng `:878-890`, kèm bằng chứng volume, **tối thiểu 2 kịch bản**, và mức tin cậy Thấp/TB/Cao.

**Xong khi:** `ptkt analyze VNM` in ra pha + bản đồ vùng giá + VSA + POE theo thứ tự mục 0→10, **và** đối chiếu được với các mã đã có kết luận trong giáo trình: ACB 3/2020 (Spring, `:762`), VNM (`:1365-1371`), STB/TCB (`:890`), và bảng `:828-835` (TCH, KBC, NVL, VND, SSI, PNJ — đều "chưa đủ điều kiện"). Chỗ lệch ghi vào session log.

### Phase 5 — tầng quyết định

**Chặn bởi:** Phase 3 (trọng số score) + Phase 4.

`risk.py` (⭐ lấy **MIN** của hai khung — quyết định người dùng 2026-12-07) · `targets.py` (thang chốt lời từng phần, ⛔ không price target) · `score.py` · `portfolio.py` · `card.py`.

Port sizing: ⭐ `materials/stock-screener/app/signal_oracle/ai_tools.py:307-332` — `floor(capital × 0.003 / (2×ATR))` → lô 100, đúng công thức unit KT06.

**Xong khi:** `ptkt recommend` ra bảng đầy đủ, **và** 3 ví dụ số của giáo trình khớp: SAB (`bai8.md:685-706`: NAV 100tr, ATR 600, entry 45.500 → ~250–300 cp) và 2 bài tập KT07 (`:1610-1611` → ~3.300 cp và 2.000 cp).

### Phase 6 — bot Telegram (template, ⛔ chưa LLM)

**Chặn bởi:** Phase 5.

`bot/` (long polling, router, auth whitelist, format, chia tin) · `template.py` · `push.py` + bảng `pushed_signal` · scheduler.

⭐ **Ranh giới riêng tư là code, ⛔ không phải quy ước:** channel ⛔ **không** có NAV và ⛔ không có số cổ phiếu tuyệt đối; chat riêng thì có đủ. Lý do: channel read-only vẫn có thể có người khác đọc.

**Xong khi** — bốn test, mỗi test chặn một cách lộ:

| Test | Mong đợi |
|---|---|
| Riêng tư channel | Render tin push từ một card có `NAV_VND` và `qty` ⇒ chuỗi output ⛔ không chứa hai giá trị đó |
| Chống đăng trùng | `ptkt push --dry-run` hai lần cùng dữ liệu ⇒ lần hai ⛔ không có tin nào |
| Whitelist | Handler với `user_id` ngoài danh sách ⇒ từ chối, ⛔ không lộ danh sách lệnh |
| Câu miễn trừ | Có trong **mọi** tin, và do code nối vào |

⭐ `ptkt push --dry-run` **mặc định là true**: ⛔ không bao giờ push thật vào channel trước khi xem nội dung.

### Phase 7 — tầng diễn giải LLM

**Chặn bởi:** Phase 6. **Mở ra:** G3.

`llm.py` (Opus 5.5, prompt caching, refusal fallback) · `narrate/guard.py` · bảng `llm_call` + budget.

⚠️ Model và giá tra ngày 2026-12-07 ⇒ **tra lại trước khi bật**, ⛔ đừng sửa từ trí nhớ.

**Xong khi:** **G3 xanh**; chat trả văn tiếng Việt; log cho thấy `cache_read_input_tokens > 0` từ lần gọi thứ 2; `LLM_DAILY_BUDGET_USD` chặn được khi vượt.

### Phase 8 — deploy VPS

**Chặn bởi:** Phase 6 (Phase 7 ⛔ không cần — bot template deploy được trước). Quyết định còn lại ở [§5](#5-deploy-vps-phase-8); định cỡ server ở [`server-sizing.md`](server-sizing.md); runbook ở [`deployment.md`](deployment.md).

⭐ **Phần hạ tầng của phase này đã làm trước, 2026-12-10**, vì nó ⛔ không chặn bởi Phase 6: artifact Docker đã có trên đĩa và chỉ còn chờ một máy có Docker. ⇒ Việc còn lại của Phase 8 **không** phải là viết file, mà là: (a) đo giờ CafeF công bố zip (§5.1), (b) nối `bot`/`scheduler` vào hai service đang đứng sau `profiles: ["prod"]`, (c) thay healthcheck placeholder của `bot` bằng phép kiểm fail thật khi long polling đã dừng, (d) diễn tập restore.

### Phase 9 — tham chiếu ngoài (QMV, VNOrderFlow)

**Chặn bởi:** Phase 4. ⭐ **Nên làm trước Phase 10.**

| Việc | Ghi chú |
|---|---|
| `qmv.py` — client có login | ✅ **REPO** endpoint và schema đã biết (`MEMORY.md`). Một session dùng lại cookie cho nhiều mã. Ghi vào `qmv_bar` |
| 🔬 **Kiểm response có vốn hoá hay không** | ⭐ Đây là lý do nên làm sớm: ⛔ **gate vốn hoá 1.000 tỷ hiện không có nguồn nào** (🔬 CafeF chỉ có 7 cột), mà `bai7.md:218-240` cho thấy ba gate là phần **đòn bẩy cao nhất** của cả hệ thống |
| Cờ cấu trúc `Spring`/`Upthrust`/`DemandUp`/`SupplyUp` | ⭐ Trùng trực tiếp với sự kiện Wyckoff ⇒ dùng làm **đối chiếu độc lập** với `kt07/wyckoff.py` |
| `vnorderflow.py` — đọc CSV/JSON xuất tay | ⚠️ Endpoint cụ thể ⛔ chưa biết. Thiếu dữ liệu thì ghi "chưa có dữ liệu", ⛔ không đoán |

**Xong khi:** `ptkt import-ref qmv VNM` nạp được; **test ghim** rằng `TargetPrice1`, `TargetPrice2`, `StopLoss` của QMV ⛔ không xuất hiện trong bất kỳ tin nhắn nào; `ptkt config` và mọi dòng log ⛔ không chứa `QMV_PASSWORD`.

### Phase 10 — crypto parity

**Chặn bởi:** Phase 6. Cùng engine, sàn Binance, **chỉ dữ liệu nến** (⛔ chưa footprint).

Tham số riêng: 24/7 (⛔ không có khái niệm "phiên") · ⛔ không lô 100 · ⛔ không trần/sàn · ATR theo **%** thay vì tuyệt đối · thanh khoản theo USD.

**Xong khi:** `ptkt scan --market crypto` và push 4H chạy cùng engine.

---

## 5. Deploy VPS (Phase 8)

### 5.1 ❗Phase này **bắt đầu bằng một phép đo**

⚠️ **Chưa đo được CafeF công bố zip của phiên hôm đó lúc mấy giờ.** Scheduler ⛔ không thể đặt giờ mà không biết con số này, và ⛔ **không được đoán một giờ**.

Cách đo: chạy `ptkt probe-source "<hôm-nay>"` lặp lại từ ~15:00 ICT cho tới khi nó trả `yes`, ghi lại giờ. Lặp **3 phiên** rồi lấy mốc muộn nhất cộng biên an toàn.

### 5.2 Hạ tầng — ⛔ không nhân bản ở đây

Hai tài liệu riêng trả lời hai câu hỏi khác nhau, và file này ⛔ **không** lặp lại nội dung của chúng:

| Câu hỏi | File |
|---|---|
| **Mua server nào?** RAM/CPU/đĩa bao nhiêu, cài gì lên host, tune PostgreSQL thế nào | [`server-sizing.md`](server-sizing.md) |
| ⭐ **Tốn bao nhiêu tiền?** Dự toán bằng đồng, nhà cung cấp cụ thể, cái gì phải hỏi trước khi đặt | [`server-sizing.md`](server-sizing.md) **§10** |
| **Chạy lệnh nào, theo thứ tự nào?** Fail thì gỡ ra sao, backup/restore, nâng cấp | [`deployment.md`](deployment.md) |

Artifact đã có trên đĩa (✅ **REPO**, 2026-12-10), ⚠️ **UNVERIFIED** — ⛔ chưa từng được build hay chạy:

| File | Vai |
|---|---|
| `.dockerignore` | ⭐ **Lý do số một là bảo mật, ⛔ không phải cỡ**: `.gitignore` ⛔ không áp dụng cho build context của Docker, nên nếu thiếu file này thì hai file credential trong `materials/` đi thẳng vào một layer của image |
| `deploy/Dockerfile` | multi-stage, `python:3.11-slim` (⛔ **không** alpine), **non-root**, `ENTRYPOINT ["ptkt"]`, cài `tzdata` vì `ZoneInfo("Asia/Ho_Chi_Minh")` cần nó, **và tự kiểm số file `.sql` đã được đóng gói** |
| `deploy/docker-compose.yml` | ⭐ **`postgres:17-alpine`** (từ 2026-12-15, ⛔ không còn TimescaleDB) + `ptkt`; `depends_on.condition: service_healthy`; named volume; **⛔ không publish 5432**; `TZ=UTC`; giới hạn log; `mem_limit` trên app nhưng ⛔ không trên DB; `profiles: ["prod"]` cho `bot`/`scheduler` |
| `deploy/systemd/` | `ptkt.service` (boot) + `ptkt-backup.service`/`.timer`. ⛔ **Không** có timer `ingest` — xem §5.1 |
| `deploy/backup.sh`, `Makefile` | `pg_dump` giữ 7 bản; `make` che đi `-f deploy/docker-compose.yml` |

Ba quyết định của file này vẫn đứng, và giờ chúng được **ghim bằng test** (🔬 `tests/test_deploy.py`, **34** phép kiểm tính ngày 2026-12-15 — vì ⛔ không build được image, test trên văn bản artifact là lớp bảo vệ duy nhất):

| Quyết định | Ghim ở đâu |
|---|---|
| `TZ=UTC` trong container; mọi mốc phiên đi qua `LOCAL_TZ` | `test_containers_run_in_utc` |
| ⛔ Không bake secret vào image; `.env` chmod 600 đến lúc **chạy** | `test_no_env_file_is_copied_into_the_image`, `test_the_compose_file_holds_no_secret_values` |
| `pg_dump` **bắt buộc trước mỗi migration** trên DB có dữ liệu thật | `deployment.md` §4, và `server-sizing.md` §4 thêm luật "trống ≥ 3× cỡ bảng" |

❗**Một lỗi thật được tìm ra khi làm việc này** (🔬 **MEASURED** 2026-12-10): `pyproject.toml` ⛔ không khai `package-data`, nên `setuptools build_py` đóng gói **0 / 3** file migration `.sql`. ⇒ `ptkt migrate` **raise** trong bất kỳ image build bằng `pip install .`. Vô hình trên máy dev vì máy dev dùng `pip install -e .`. Đã sửa; 🔬 đo lại: **0 → 3**.

### 5.3 ❗Dự phòng cho một-nguồn-duy-nhất

CafeF là nguồn **duy nhất**, miễn phí, ⛔ không hợp đồng. Nếu nó đổi URL hoặc chặn, ingest dừng. Ba lớp:

1. `run_log` ghi mỗi lần tải ⇒ truy được chuỗi đã sinh ra một output sai.
2. Scheduler **cảnh báo vào DM** khi một phiên **phải có** (ngày làm việc, ⛔ không phải lễ) mà trả 404. ⭐ Đây là chỗ phân biệt 404 với 500 trở nên quan trọng: `fetch_session` coi 404 là "không có phiên" nhưng 500/timeout **có** raise — "không biết" ⛔ không được ghi thành "không có giao dịch".
3. FireAnt là đường tay từ máy Windows qua SSH tunnel (`ssh -L 5432:localhost:5432 <vps>`). ⛔ Nó không bao giờ nằm trong scheduler trên VPS.

⚠️ **Rate-limit của CafeF: chưa biết.** 🔬 **MEASURED** 2026-12-09: sau ~31 request liên tiếp, host `cafef1.mediacdn.vn` **tạm thời không tới được** — cả `ptkt` **và** `curl --max-time 20` đều timeout (`http_code 000`), rồi bình thường lại. ⚠️ **UNVERIFIED** là rate-limit hay sự cố mạng. ⇒ Backfill là ~1.270 request, nên đặt `CAFEF_REQUEST_DELAY_SEC=3` cho lượt đầu.

---

## 6. Năm rủi ro có thể làm **sai kết quả**

Danh sách này cố ý ⛔ **không** gồm rủi ro làm chậm tiến độ — chỉ những thứ khiến hệ thống đưa ra một con số **sai mà trông đúng**.

| # | Rủi ro | Xử lý |
|---|---|---|
| 1 | ❗**Port code cũ kéo theo lỗi cũ** — nguy cơ lớn nhất của cả lộ trình | 4 lỗi đã biết ở `MEMORY.md`; mỗi lỗi một phép kiểm riêng; cộng **G2** phép kiểm #3 bao trùm. ⛔ Chỉ port **hai** thứ: `is_support_test` và công thức sizing |
| 2 | ❗**LLM bịa số** | `guard.py` chặn cơ học (**G3**); push vào channel ⛔ không gọi LLM; mọi lần fail đều được log |
| 3 | **Wyckoff là khung tư duy, ⛔ không phải hệ tín hiệu** | ⛔ Không kết luận một chiều; xuất từng tiêu chí + ≥2 kịch bản + mức tin cậy |
| 4 | ❗**CafeF là nguồn duy nhất** | Ba lớp ở [§5.3](#53-dự-phòng-cho-một-nguồn-duy-nhất) |
| 5 | ⚠️ **Dữ liệu CafeF đã điều chỉnh chia tách/cổ tức hay chưa: chưa biết** | Ảnh hưởng **trực tiếp** tới volume profile và ATR lịch sử. `symbol_meta.price_adjusted` đã có cột nhưng ⛔ chưa có cách điền. ⇒ Kiểm bằng một mã đã chia tách đã biết, điền cột đó; chưa rõ thì gắn nhãn ⚠️ trong tin nhắn |

---

## 7. Lịch sử của file này

| Ngày | Thay đổi |
|---|---|
| 2026-12-15 | Trả lời câu hỏi "PostgreSQL có nặng không": ⛔ **không đổi engine** (lý do là kiến trúc, ⛔ không phải dung lượng), nhưng hạ tune, bỏ TimescaleDB khỏi đường mặc định, **LIST partition `ohlcv` theo `interval`**, và thêm `query_ohlcv(lookback=…)`. ⭐ G1 nhận thêm bốn phép kiểm (partition, `resample-weekly` idempotent, interval lạ phải fail ồn ào, `EXPLAIN`) và ghi lại lý do **đổi schema lúc này là miễn phí**. Phase 2 nhận quyết định "đọc nông / lưu sâu" — ❗nhưng `lookback` ⛔ **chưa được nối vào `scan`**, vì `scan` vẫn exit 2. Chi tiết: `../memory/sessions/20261215-1113-read-shallow-store-deep.md` |
| 2026-12-10 | Bổ sung theo yêu cầu của người dùng: §5.2 ⛔ **thôi nhân bản** phần hạ tầng, chuyển thành con trỏ tới hai file mới [`server-sizing.md`](server-sizing.md) (mua gì, cài gì, bao nhiêu RAM/CPU) và [`deployment.md`](deployment.md) (runbook). Artifact Docker thật đã có ở `deploy/` + `.dockerignore` + `Makefile`, ⚠️ UNVERIFIED. G1 và Phase 8 được cập nhật cho đúng trạng thái mới. Một lỗi đóng gói thật được tìm ra và sửa: 🔬 **0 / 3** file migration `.sql` từng ⛔ không được đóng gói vào bản install |
| 2026-12-10 | Tạo file. Thay vai trò kế hoạch 11 mục từng nằm **ngoài** repo (`C:\Users\quangnh14\.claude\plans\`) — ⚠️ file đó ⛔ không survive một bản clone, nên nó ⛔ không còn là nguồn chân lý. Nội dung được cập nhật ở ba chỗ so với bản cũ: Phase 1 đánh ✅ xong nhưng **chưa chạm DB thật** ⇒ thêm cổng **G1**; Phase 3 ghi thẳng giới hạn ~5 năm và ba lựa chọn; Phase 2 nhận thêm quyết định về nến tuần `1W` |

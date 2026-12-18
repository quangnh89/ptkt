# MEMORY.md — dữ kiện bền của project

Luật ghi vào file này nằm ở [AGENTS.md](../AGENTS.md) §3.2 và §4. Tóm lại: mỗi dữ kiện phải có tag nguồn gốc (✅ **REPO** · 🔬 **MEASURED** · ✅ **WEB** · ⚠️ **UNVERIFIED**), sửa section cũ tại chỗ chứ không thêm section thứ hai về cùng chủ đề, và không ghi lại những gì code hay lịch sử git đã ghi.

⭐ **File này chỉ giữ những gì KHÔNG suy ra được từ repo.**

---

## Project này làm gì

Biến hai phương pháp đang ở dạng tài liệu trong `materials/` thành một hệ thống chạy được: screener quét toàn thị trường (chứng khoán VN + crypto) theo KT06, phân tích pha theo KT07, hợp nhất tham chiếu VNOrderFlow/QMV, rồi phát ra khuyến nghị có tỷ lệ % NAV, stop-loss theo cấu trúc và vùng chốt lời.

Giao diện là **bot Telegram chạy 24/7 trên VPS**: tự đẩy setup đạt chuẩn vào một channel read-only, và trả lời chat 1-1 khi người dùng hỏi phân tích một mã bất kỳ — kể cả mã không có trong kết quả screener. CLI vẫn tồn tại, làm đường kiểm chứng và vận hành.

⭐ **`docs/methodology-mapping.md` là hợp đồng giữa code và giáo trình.** Mọi luật nghiệp vụ đều trỏ về `file:dòng` trong `materials/`. Đọc nó thay vì đọc lại ~10.000 dòng giáo trình; sửa một con số trong code mà không sửa dòng tương ứng ở đó là đang đi lệch khỏi phương pháp mà không ghi lại.

---

## Quyết định của người dùng, 2026-12-07

Những lựa chọn này ⛔ không suy ra được từ code, và chúng định hình kiến trúc:

| Chủ đề | Lựa chọn | Vì sao |
|---|---|---|
| Khung quản trị rủi ro | Tính **cả** công thức KT06 **và** KT07 rồi lấy **MIN**, chặn thêm bởi ≤10% NAV/mã | Hai phương pháp cho ra khối lượng khác nhau; lấy MIN thì vị thế thoả mãn cả hai |
| VNOrderFlow / QMV | Adapter đọc file **xuất tay** trước; tự động hoá sau khi xác nhận cách truy cập | Cả hai nằm sau đăng nhập học viên |
| Giao diện | Bot Telegram (channel push + chat 1-1) | |
| Cách bot trả lời | Engine tính **mọi** con số; Claude API chỉ **diễn giải**; `narrate/guard.py` kiểm từng con số trong câu trả lời phải có trong JSON card | ⛔ LLM bịa số là rủi ro lớn nhất của tầng này |
| Đầu vào bot | **Chỉ text.** ⛔ Không nhận ảnh chart | Bot đã có OHLCV và các nguồn khác; ⛔ không cần đọc ảnh |
| Riêng tư | Channel: ⛔ **không** có NAV và số cổ phiếu tuyệt đối. Chat riêng: có đủ | Channel read-only vẫn có thể có người khác đọc |
| Runtime | VPS ngoài, 24/7 | Độc lập với máy cá nhân |
| Crypto | Cùng engine, sàn Binance, **chỉ dữ liệu nến** (chưa footprint) | |

## Quyết định bổ sung, 2026-12-10

| Chủ đề | Lựa chọn |
|---|---|
| Phạm vi kế hoạch được yêu cầu | **Lộ trình đầy đủ Phase 2→10** tới khi bot Telegram sống trên VPS |
| Xử lý phát hiện của code review | **Sửa tất cả**, từ P0 tới P3 |
| Nơi lưu lộ trình | ⭐ **`docs/rollout-plan.md`, trong repo** |
| Mức Docker hoá | **Artifact chạy được + tài liệu** — ⛔ không phải tài liệu suông |
| Vị trí database khi deploy | **Cùng VPS, trong Docker** ⇒ app và PostgreSQL **chia nhau** RAM, nên phải tune, ⛔ không để mặc định |
| Vùng VPS | **Việt Nam** (gần CDN CafeF) |
| Phạm vi định cỡ | **VN + watchlist QMV ~50 mã** ⇒ `qmv_bar` ≈ 263 MB thay vì 6,53 GB (chênh **25×**) |

⭐ **Sửa tại chỗ 2026-12-10: `docs/rollout-plan.md` giờ là nguồn chân lý cho lộ trình.** Section này trước đây trỏ tới `C:\Users\quangnh14\.claude\plans\t-i-mu-n-thi-t-k-lexical-piglet.md`. ⚠️ File đó **nằm ngoài repo** nên ⛔ không survive một bản clone ⇒ nó ⛔ **không còn** là nguồn chân lý, chỉ là lịch sử của một session. Ba chỗ nội dung đã khác bản cũ, ghi ở `docs/rollout-plan.md` §7.

---

## Quyết định bổ sung, 2026-12-15

Người dùng hỏi *"PostgreSQL liệu quá nặng không? < 100 user thì dùng engine nhẹ hơn có nên hơn không?"*, rồi bổ sung *"dữ liệu OHLCV chỉ cần lưu 200 nến là vừa (dựa vào công thức Ichimoku)"* và *"nến ngày nến tháng cần có bảng riêng"*.

| Chủ đề | Lựa chọn |
|---|---|
| Engine SQL | ⭐ **Giữ PostgreSQL**, ⛔ không đổi sang SQLite/DuckDB/MySQL |
| DB của project cũ | **Bắt đầu sạch**, ⛔ không migrate từ DB cũ |
| Phạm vi lượt này | **Hạ tune + TimescaleDB thành tuỳ chọn** |
| Lưu trữ | ⭐ **Giữ đủ 5 năm trên đĩa**; giới hạn ở **đường đọc**, ⛔ không ở đường lưu |
| Tách khung thời gian | ⭐ **LIST partition** theo `interval` — bảng vật lý riêng, một bảng logic |
| Khung thời gian lưu | **1D + 1W**, ⛔ không 1M |

⇒ Hệ quả đã cài: `ohlcv` partition thành `ohlcv_1d`/`ohlcv_1w` + hai cột `sessions`/`partial`; `query_ohlcv(lookback=N)`; pool tường minh; `postgres:17-alpine`; lệnh `ptkt resample-weekly`. Chi tiết: `sessions/20261215-1113-read-shallow-store-deep.md`.

### ⛔ Vì sao không đổi sang một engine nhẹ hơn

❗**Số user ⛔ không liên quan tới định cỡ DB.** Người dùng Telegram ⛔ không kết nối tới database — chỉ `bot`, `scheduler` và CLI kết nối. 100 user hay 1 user thì số kết nối **không đổi**. ⛔ Đừng để câu hỏi "bao nhiêu user" dẫn tới một quyết định về engine.

| Engine | Lý do chặn — là **kiến trúc**, ⛔ không phải dung lượng |
|---|---|
| **SQLite** | **Một writer tại một thời điểm**, mà Phase 6–8 có `bot` **và** `scheduler` cùng ghi. Thêm: ⛔ không có `timestamptz` (mà lỗi đắt nhất của project cũ đúng là lệch múi giờ), ⛔ không có `numeric` chính xác (mà hệ này tính **tiền**) |
| **DuckDB** | **Chỉ một tiến trình mở được ở chế độ ghi** — giới hạn **thiết kế**, ⛔ không phải tham số tune |
| **MySQL/MariaDB** | ⛔ Không nhẹ hơn đáng kể; `jsonb` và ngữ nghĩa timezone đều kém hơn |

✅ REPO: schema dùng `jsonb` (6 cột), `timestamptz` (11 cột), `numeric` (nhiều), `ON CONFLICT … LEAST/GREATEST` ⇒ đổi engine là **viết lại tầng dữ liệu**. ⛔ **Đừng hỏi lại câu này** — trả lời đầy đủ bằng số ở `docs/server-sizing.md` §0.1–§0.2.

### ⭐ Lưu sâu / đọc nông

🔬 `query_ohlcv` trước 2026-12-15 ⛔ **không có giới hạn số nến**: `scan` đọc 1.274 mã × 1.270 phiên = 1,62 M dòng ⇒ frame **169,7 MB** ⇒ đỉnh RSS **482,5 MB**. Với `lookback=250`: 318.500 dòng ⇒ frame ⚠️ **~33 MB** ⇒ đỉnh RSS ⚠️ **~150 MB**.

⇒ Lịch sử đầy đủ trên đĩa chỉ tốn ~300 MB (rẻ); RAM mới là thứ đắt. ⭐ **Giới hạn ở đường đọc, ⛔ không ở đường lưu.**

❗**Cài bằng `row_number()`, ⛔ không bằng phép trừ ngày.** "250 **phiên** trước" ⛔ không bằng "250 **ngày lịch** trước" — VN có Tết và nhiều kỳ nghỉ. Phép trừ ngày lấy **thiếu** nến ở những mã có lịch sử ngắt quãng, và nó ⛔ **không báo lỗi**.

❗**Ichimoku cần 78 nến, nhưng gate của hệ này là 250.** Phép tính của người dùng đúng (tenkan 9 / kijun 26 / senkou B 52, lùi 26 ⇒ 78). Nhưng `MIN_BARS_DAILY=250` là gate của **KT07**, ⛔ không rút từ Ichimoku; và **lưu** 200 nến tái tạo đúng **lỗi #3** bên dưới (300 ngày ≈ 205 phiên, và 200 < 205). ⇒ ⛔ Đừng hạ `MIN_BARS_DAILY` "theo công thức Ichimoku".

### ⛔ Vì sao không lưu nến tháng `1M`

⚠️ 5 năm CafeF chỉ cho **~60 nến tháng/mã**, **dưới** cả 52 chu kỳ của senkou B ⇒ Ichimoku khung tháng ⛔ **không dùng được** với nguồn hiện tại. Thêm `1M` là thêm một partition rỗng nghĩa.

### ⭐ alpine: OK cho PostgreSQL, ⛔ KHÔNG OK cho Python

| Image | alpine? | Vì sao |
|---|---|---|
| `postgres:17-alpine` | ✅ **OK** | PostgreSQL là C, build cho musl bình thường |
| `python:3.11-slim` | ⛔ **Không alpine** | pandas/numpy ⛔ **không có wheel musl** ⇒ pip build từ nguồn: image phình, build hàng chục phút, dễ hỏng |

❗Luật "⛔ không alpine" ghi ở các section khác **chỉ áp cho image Python**. ⛔ Đừng "thống nhất" hai image này.

### ⭐ Thay schema lúc này **miễn phí** — vì G1 chưa mở

PostgreSQL ⛔ **không có** `ALTER TABLE … PARTITION BY`: chuyển một bảng đã tồn tại sang partitioned đòi tạo bảng mới rồi chép dữ liệu. Nhưng 🔬 **G1 chưa từng mở** ⇒ ⛔ không có `ohlcv` nào tồn tại ở bất cứ đâu ⇒ `init_db` tạo nó partitioned ngay từ đầu, ⛔ không migration, ⛔ không dump-and-reload.

❗**Bài học, ⛔ không phải may mắn lặp lại được:** sau khi G1 mở, mọi thay đổi schema kiểu này đều **đắt**. ⇒ Việc gì về hình dạng bảng mà còn phân vân thì quyết **trước** khi mở G1.

### ❗Pool kết nối: một con số tôi đã phải rút lại

🔬 `ptkt/data/db.py` trước 2026-12-15: `create_engine(db_url, future=True)` — ⛔ không cấu hình pool ⇒ mặc định `QueuePool` là `pool_size=5, max_overflow=10` = **15 kết nối/tiến trình**, × 3 tiến trình = trần **45**.

⇒ Đề xuất "hạ `max_connections` 25 → 10" của tôi là **sai**: nó sẽ cho `FATAL: sorry, too many clients already`. ⭐ **Cách đúng: đặt pool tường minh và nhỏ ở phía ứng dụng** (`POOL_SIZE=2`, `POOL_MAX_OVERFLOW=3` ⇒ trần 3 tiến trình = 15 < 25), kèm `pool_pre_ping=True` (bắt buộc với bot 24/7: kết nối nằm im qua đêm bị cắt, truy vấn **đầu tiên** sau đó fail) và `pool_recycle=3600`.

❗**Bài học tổng quát:** một con số ở `deploy/` mà ⛔ không đọc code sinh ra tải thì là **đoán**. `tests/test_deploy.py::test_the_server_allows_more_connections_than_the_pools_can_open` giờ ghim **cả hai nửa**.

---

## Nguồn OHLCV chứng khoán VN = **CafeF**. `vnstock` đã bị loại khỏi hệ thống

⭐ Sửa tại chỗ 2026-12-09: section này trước đây ghi "Phase 1 đang bị chặn". **Blocker đã được dỡ** — không phải bằng cách giải quyết `vnstock`, mà bằng cách không cần tới nó nữa.

🔬 **MEASURED** 2026-12-09 (`curl` rồi mở zip bằng `zipfile`): CafeF phát hành **một file zip cho mỗi phiên, chứa toàn bộ thị trường**, ⛔ không cần đăng nhập, ⛔ không cần API key.

```
https://cafef1.mediacdn.vn/data/ami_data/<YYYYMMDD>/CafeF.SolieuGD.<DDMMYYYY>.zip
header bắt buộc: referer: https://cafef.vn/
```

| Hạng mục | Số đo |
|---|---|
| Nội dung 1 zip | 3 file CSV: `CafeF.HSX.*`, `CafeF.HNX.*`, `CafeF.UPCOM.*` ⇒ **sàn lấy từ tên file**, không cần nguồn thứ hai |
| Phiên 2026-12-08 | HSX 791 + HNX 181 + UPCOM 297 = **1.269 mã** trong **một** request |
| Cột | `<Ticker>,<DTYYYYMMDD>,<Open>,<High>,<Low>,<Close>,<Volume>` — ⛔ **không có vốn hoá** |
| Cuối tuần / nghỉ lễ | **404** `application/json` ⇒ "không có phiên", ⛔ **không phải lỗi** |

❗**Lịch sử chỉ lùi tới 2022-01-13, ⛔ không phải 2010.** 🔬 **MEASURED** 2026-12-09 bằng dò nhị phân: `2022-01-13` trả 200 với 1.108 dòng, còn `2022-01-12`, `2022-01-11`, `2022-01-10`, `2022-01-07`, `2022-01-06` và mọi mốc cũ hơn đã thử (2021-06-09, 2020-06-09, 2020-01-02, 2019-06-11, 2018-06-11, 2016-06-09, 2015-01-02, 2010-01-04) đều trả **404**.

⇒ CafeF cho **~5 năm** (~1.270 phiên), trong khi backtest tham chiếu của `bai7.md` chạy 808 mã trên **2010–2024**. Hệ quả: gate 250 nến của KT07 thừa sức đáp ứng, nhưng **backtest Phase 3 không tái lập được 15 năm**. Muốn sâu hơn phải lấy từ **FireAnt trên máy Windows**. Hằng số này sống ở `ptkt/data/sources/vn_cafef.py` → `EARLIEST_SESSION`, có test ghim lại.

**Vì sao `vnstock` bị loại hẳn** (🔬 **MEASURED** 2026-12-07, `curl` lên PyPI):

| Package | Simple API | `project-status` | JSON API |
|---|---|---|---|
| `vnstock` | **404** | — | 404 → **đã bị xoá hẳn** |
| `vnstock3`, `vnstock-data`, `vnstock-ezchart`, `vnstock-pipeline` | 200 | **quarantined** | 404 |
| `requests` (đối chứng) | 200 | active | 200 |

✅ **WEB** (https://blog.pypi.org/posts/2025-08-14-project-status-markers/, mở 2026-12-07): theo PEP 792, `quarantined` nghĩa là PyPI coi project "generally unsafe for use, e.g. due to malware" và ⛔ không serve file nào của nó.

⇒ Vì CafeF phủ đúng phần việc đó, ⛔ **không cần** `vnstock`, ⛔ **không cần** `libraries/vnai-new/` (bản stub không-telemetry của `vnai` trong project cũ), và ⛔ **không phải** quyết định chuyện cài một package PyPI đã gắn cờ. `VN_DEFAULT_SOURCE=vnstock` giờ là **giá trị không hợp lệ**, có test ghim lại.

⚠️ `tcbs-mcp` có trong cấu hình session nhưng **cần đăng nhập OAuth**, ⛔ không làm được trong session không tương tác. Không còn liên quan vì đã có CafeF.

---

## Project cũ `materials/stock-screener` — bốn lỗi ⛔ không được port theo

Khảo sát 2026-12-09. Project cũ có code chạy thật và **cài đủ 5 tín hiệu mua KT06** (`app/src/ichimoku.py:497-552`), nhưng mang bốn lỗi đúng-sai. ⚠️ `openspec/stock-screener-and-signal-oracle.md` của chính nó liệt kê 12 điểm nợ kỹ thuật mà **không** nêu hai lỗi đầu tiên dưới đây.

| # | Lỗi | Bằng chứng | Vì sao chí tử |
|---|---|---|---|
| 1 | **Nghi vấn look-ahead 26 phiên ở Chikou** | `app/src/ichimoku.py:419` đổi tên `ICS_26`→`chikou_span`, rồi `:118-123`, `:531`, `:543` so `chikou_span` với `close` **cùng dòng** | Chikou Span là giá đóng cửa vẽ **lùi** 26 phiên. Nếu `ICS_26 = close.shift(-26)` thì mỗi dòng đang nhìn giá 26 phiên **tương lai** ⇒ `early`, `KM1`, `KJ1` và mọi chuỗi golden/silver đều sai, backtest lạc quan vô nghĩa. So sánh đúng: `close[t]` với `close[t-26]`, ghi tại dòng `t` |
| 2 | **`fillna(0)` làm trần mây thành 0** | `app/src/ichimoku.py:427` | `close > kumo_top` thành `close > 0` = **luôn đúng** ⇒ `KM2`/`KJ2` nổ giả khi mây chưa tính được |
| 3 | **Retention policy xoá dữ liệu > 300 ngày** | `models/timescaledb/ohlcv.py:76` và `.../signal.py:62`; comment `questdb/ohlcv.py:49` nói rõ "tối ưu cho 300 ngày" ⇒ **cố ý** | 300 ngày lịch ≈ 205 phiên — **thấp hơn** gate `MIN_BARS_DAILY=250` của chính hệ này. ⭐ 2026-12-15: lỗi này **suýt tái sinh** qua đề xuất "chỉ lưu 200 nến" — xem "Quyết định bổ sung, 2026-12-15" |
| 4 | **Bar ngày lưu lệch 7 giờ** | `cafef_reader.py:43` tạo `ts` với `utc=True` trong khi `ohlcv.py:32` ghi chú cột lưu "00:00:00+07:00" | Lệch ranh giới phiên, sai resample D→W, sai cả "nến mới nhất" |

⚠️ Lỗi #1 vẫn **UNVERIFIED** ở phần "pandas_ta làm gì": 🔬 **MEASURED** 2026-12-09 cả ba nhánh `raw.githubusercontent.com/twopirllc/pandas-ta/{main,master,development}/.../ichimoku.py` trả **404**, và `www.pandas-ta.dev` ⛔ không phân giải DNS. ⇒ Thiết kế ⛔ **không phụ thuộc** vào câu trả lời: tự cài Ichimoku, và **test bất biến** (cắt dữ liệu ở `t` → giá trị tại `t` không đổi) chứng minh code mới đúng mà không cần biết `pandas_ta` làm gì.

⭐ **Thứ đáng port**: `app/src/detect_patterns.py:7-51` (`is_support_test` — vectorised, ⛔ không look-ahead, là hạt nhân của KM2/KJ1/KJ2) và `app/signal_oracle/ai_tools.py:307-332` (sizing `floor(capital × 0.003 / (2×ATR))` → lô 100, đúng công thức unit KT06).

---

## QMV có API dùng được — ⛔ không còn là "nhập liệu tay"

✅ **REPO** `materials/stock-screener/api-documentation.md` + `login-api-documentation.md` + client chạy được `app/src/fintech_login_fetch.py:14-67`:

```
POST https://fintech.qmvgroup.com/login       (form: UserName, Password, btnLogin)
GET  https://fintech.qmvgroup.com/bbsym/GetChiSoTienVaoCoPhieu?id=<MÃ>&nDay=50
```

Trả về mỗi phiên một bản ghi (~150 trường): dòng tiền (`Tienvaomanh`, `Tienkhoe`, `TIENVAO_*`), chỉ số áp lực (`DSPI*`), thanh khoản (`VAL_20`), điểm tổng hợp (`TradingScore`), và ⭐ **cờ cấu trúc `Spring` / `Upthrust` / `DemandUp` / `SupplyUp`** — trùng trực tiếp với sự kiện Wyckoff nên dùng làm **đối chiếu độc lập** với `kt07/wyckoff.py`.

⛔ **`TargetPrice1`, `TargetPrice2`, `StopLoss` là giá mục tiêu do QMV phát ra.** Hệ này ⛔ không phát ra price target, nên chúng chỉ nằm trong `qmv_bar.raw` (jsonb) để truy vết và ⛔ **không bao giờ** được nâng thành cột hay render vào tin nhắn. Có test ghim trong `tests/test_db.py`.

⚠️ Chưa biết response có vốn hoá hay không — bảng trường của tài liệu ⛔ không nêu. Cần một request thật để kiểm (xem Follow-up).

❗**`materials/stock-screener/login_api.txt` chứa capture đăng nhập thật** (`UserName=`, `Password=`, `ASP.NET_SessionId`), và `.env.debug.7z` là archive của các file env. 🔬 **MEASURED** 2026-12-09: cây đó **untracked** (`git ls-files` = 0 file) và `.gitignore` của project cũ ⛔ không loại `*.txt`/`*.7z` ⇒ một lệnh `git add -A` sẽ stage cả hai.

⭐ **Sửa tại chỗ 2026-12-10:** 🔬 **MEASURED** `git check-ignore -v` trả luật **`/materials/stock-screener`** cho cả hai file — luật đó loại **cả cây**, nên bảo vệ **mạnh hơn** hai luật hẹp theo tên file, ⛔ không yếu hơn. ⚠️ Nó nằm dưới tiêu đề `# OS và editor`, tức đặt sai chỗ — vô hại nhưng gây nhầm khi đọc.

⚠️ **⛔ Đừng ghi số dòng của `.gitignore` vào đây.** Dữ kiện này đã sai **hai lần** vì đúng lý do đó: ghi "dòng 24–25" rồi đo lại thành 38, ghi 38 rồi thành **45** khi lượt sau thêm vài dòng vào `.gitignore`. ⇒ Nêu **nội dung luật**, và kiểm bằng `git check-ignore -v <file>`, ⛔ không nêu số dòng.

⭐⭐ **Và một lớp bảo vệ nữa, 2026-12-10: `.gitignore` ⛔ KHÔNG áp dụng cho build context của Docker.** `docker build` ⛔ không đọc file đó, nên hai file credential này sẽ đi thẳng vào một layer của image. ⇒ `.dockerignore` loại `materials/` và `.env` là một luật **bảo mật**, ⛔ không phải tối ưu cỡ. Ghim bởi `tests/test_deploy.py`.

⚠️ **Hai file vẫn nằm trên đĩa** — xoá chúng và **đổi mật khẩu QMV** là quyết định của người.

---

## FireAnt chỉ chạy được trên máy Windows

✅ **REPO** `materials/kt06/screener/fireant_reader.py:79-93`: `find_data_file` đòi `<FIREANT_DB_PATH>/Amibroker/EOD/<TICKER>.dat` — đó là database của **app FireAnt desktop**. VPS ⛔ không có.

⇒ FireAnt ⛔ không bao giờ nằm trong scheduler trên VPS. Nó là một **backfill lịch sử chạy tay** từ máy Windows, trỏ `DATABASE_URL` vào VPS qua SSH tunnel (`ssh -L 5432:localhost:5432 <vps>`).

---

## ⛔ Hệ thống không phát ra price target

Đây là ràng buộc của **chính phương pháp**, ⛔ không phải lựa chọn kỹ thuật, nên ⛔ đừng "sửa" nó ở session sau:

| Nguồn | Nội dung |
|---|---|
| `materials/kt07/KT07-Phuong-phap-tong-hop.md:896` | Point & Figure đo mục tiêu giá: giảng viên cho rằng độ chính xác không cao, **không khuyến khích** |
| `...:1643` | R:R là "la bàn, không phải cái lồng"; ⛔ **không** chốt lời cứng theo tỷ lệ R:R |
| `materials/kt06/bai8.md:824` | Giá đạt target → **cảnh giác**, ⛔ KHÔNG tự động bán |
| `materials/kt07/ai-assistant/claude-skill/kt07-chart-analyst/SKILL.md:52` | **KHÔNG đưa giá mục tiêu** |

Thay vào đó TP là **thang chốt lời từng phần**: vùng cảnh giác (VAH, HVN, nPOC chưa test, target E/N/V/NT) + luật thoát 1/3-1/3-1/3 + 7 tín hiệu chốt lời + 4 tín hiệu cắt ngay. Chi tiết và số dòng: `docs/methodology-mapping.md` §4.5.

Câu bắt buộc ở cuối **mọi** tin nhắn (`SKILL.md:28`), và nó phải do **code nối vào** chứ ⛔ không tin LLM tự thêm:

> Đây là phân tích theo phương pháp để bạn tự kiểm chứng, không phải khuyến nghị đầu tư.

---

## Chín điểm xung đột trong giáo trình đã được chốt

Bảng đầy đủ kèm số dòng: `docs/methodology-mapping.md` §7. Ba điểm hay gây lỗi nhất:

1. **Chu kỳ ATR**: `bai8.md:332` ghi 14, `bai6.md:762` ghi 20, prototype dùng 20 → hệ thống dùng **20**, tham số `ATR_PERIOD`.
2. ✅ **Đơn vị giá — ĐÃ ĐÓNG 2026-12-09, không còn là xung đột.** 🔬 **MEASURED**: CafeF trả giá bằng **nghìn đồng** (`AAA` đóng cửa `6.14` = 6.140 VND). Vậy `trading_value = Close × Volume` cũng tính bằng nghìn đồng, nên ngưỡng `10_000_000` ở `materials/kt06/screener/ichimoku.py:325` **đúng bằng** 10 tỷ VND của `bai7.md:213`. Prototype ⛔ **không** sai. ⇒ `PRICE_UNIT=KVND` là mặc định; giá được **lưu đúng đơn vị nguồn** và chỉ nhân `price_to_vnd` tại chỗ dùng, nên con số trong DB luôn khớp con số CafeF công bố. `vn_cafef.check_price_unit()` chặn ngay tại ingest nếu cấu hình lệch 1000 lần.
3. **Cột Bid/Ask footprint**: bản tóm tắt buổi 7 của KT07 ghi ngược nghĩa. Đúng là **trái = bán chủ động, phải = mua chủ động** (`KT07...md:2118`).

---

## Hai biến có đòn bẩy cao nhất lên chất lượng tín hiệu

Theo backtest 808 mã 2010–2024 của `materials/kt06/bai7.md` (✅ **REPO**) — ⚠️ chưa đo lại trên dữ liệu của repo này:

1. **Ba gate lọc sân chơi** (vốn hoá > 1.000 tỷ, giá > 10.000, thanh khoản MA20 > 10 tỷ): drawdown từng giao dịch giảm từ 60–100% xuống **15–26%**, số mã từ 1.600+ còn **175** (`bai7.md:218-240`).
2. **Chỉ vào lệnh ở giai đoạn đáy (San-sen)**: số giao dịch giảm từ 4.000+ xuống **~25–50 trong 15 năm**, win rate 50–70%, expectancy cao nhất 4R+, drawdown cao nhất 26% (`bai7.md:242-274`).

❗Và phát hiện quan trọng nhất: tín hiệu **KJ1/KJ2** (do giảng viên phát triển) xếp đầu bảng SQN, còn **"Mua sớm"** — Tenkan×Kijun + Chikou×Giá, chính là thứ prototype `materials/kt06/screener/ichimoku.py` đang quét — xếp **cuối bảng**, SQN 1,2–1,3, drawdown 60–100% (`bai7.md:174-199`). Prototype ⛔ **không cài** KJ1, KJ2, KM1, KM2.

⚠️ Thứ hạng ở vùng đáy **đảo** so với toàn bộ: KJ2 tốt hơn KJ1 khi mua đáy (`bai7.md:262-268`). Trọng số score phải lấy từ số đo của Phase 3, ⛔ không phải từ bảng này.

---

## ❗Đường dựng database mới từng KHÔNG tồn tại — và vì sao nó bị che

Dữ kiện này ⛔ không suy ra được từ code hiện tại, vì code hiện tại **đã đúng**. Nó giải thích **vì sao** code có hình dạng đó, và nó là một bài học về cách làm việc.

✅ **REPO**, phát hiện bằng code review 2026-12-10, sửa cùng ngày:

| Dữ kiện | Nguồn |
|---|---|
| `init_db()` là thứ **duy nhất** tạo được bảng `ohlcv` + hypertable | `ptkt/data/db.py`, hàm `init_db` |
| Suốt hai session đầu, `init_db` ⛔ **không có caller nào** | `grep -n "init_db"` toàn repo |
| `003_new_tables.sql` tạo 9 bảng phụ trợ nhưng ⛔ **không có `ohlcv`** | file đó |
| `001` và `002` chỉ **sửa** một bảng đã có ⇒ trên DB trắng đều lỗi `42P01` | hai file đó |

⇒ Quy trình mà `README.md` §0 hướng dẫn (docker compose lên DB trắng → `ptkt migrate --apply` → `ingest`) **không chạy được**, dù 115 test đều xanh.

❗**Vì sao không ai thấy:** đúng cái mục "Chưa xác minh #1" của session log 2026-12-09 đã ghi — đường ghi DB chưa từng chạy thật — nên ⛔ không ai phát hiện ra nó **không thể** chạy. Một lỗ hổng nằm đúng trong vùng mà ta đã tự ghi là chưa kiểm.

⇒ Ba hệ quả **sống trong code**, ⛔ đừng "dọn" chúng ở session sau:

1. `ptkt init-db` tồn tại, và `ptkt migrate --apply` **gọi `init_db()` trước** khi chạy 001/002/003.
2. `001` và `002` được bọc bởi `to_regclass` để là **no-op** trên DB trắng. ❗`remove_retention_policy` nhận một `REGCLASS`, nên gọi tên một bảng không tồn tại là lỗi bất kể `if_exists` — `if_exists` nói về **policy**, ⛔ không nói về **bảng**.
3. `002` còn hai hàng rào nữa: ⛔ không đổi PK khi `pk_ohlcv` đã đúng (vì `init_db` vừa tạo nó), và **dừng kèm hướng dẫn** nếu `ohlcv` còn chunk đã nén (project cũ nén sau 1 ngày nên DB của nó rất có thể có).

⭐ **Bài học áp dụng cho mọi phase sau: "đã có test" ⛔ không giống "đã chạy".** Mỗi phase phải có một tiêu chí "xong khi" chạy thật. Đó là lý do `docs/rollout-plan.md` có ba cổng chặn.

---

## ❗File migration `.sql` từng KHÔNG được đóng gói — lỗi chỉ hiện ra trong container

Cùng họ với section trên, và cũng là dữ kiện ⛔ không suy ra được từ code hiện tại vì code hiện tại đã đúng.

🔬 **MEASURED** 2026-12-10 trên cây code trước khi sửa, bằng `setuptools build_py`:

```
so file .sql duoc dong goi: 0
tong so file: 11
```

| Dữ kiện | Nguồn |
|---|---|
| `db.migration_sql()` đọc file qua `importlib.resources.files("ptkt.data.migrations")` | `ptkt/data/db.py` |
| Ba file `.sql` là **toàn bộ** file không-`.py` trong package | 🔬 liệt kê |
| `pyproject.toml` ⛔ không khai `package-data` / `include-package-data`, ⛔ không có `MANIFEST.in` | file đó, trước 2026-12-10 |
| `ptkt.egg-info/SOURCES.txt` chứa **0** dòng `.sql` | 🔬 `grep -c` |

⇒ Trong mọi image build bằng `pip install .`, **`ptkt migrate` raise** vì ⛔ không tìm thấy file SQL. Nghĩa là `deploy/` sẽ không bao giờ mở được cổng G1.

❗**Vì sao vô hình:** máy dev dùng `pip install -e .`, nơi `importlib.resources` đọc **thẳng từ source tree**. ⇒ ⭐ **Một lớp lỗi riêng: thứ chỉ sai ở bản install không-editable.** Test chạy trên máy dev ⛔ không bao giờ thấy nó, bất kể viết bao nhiêu test.

⇒ Ba hệ quả **sống trong repo**, ⛔ đừng "dọn":

1. `pyproject.toml` có `[tool.setuptools.package-data]` với `"ptkt.data.migrations" = ["*.sql"]`. 🔬 Sau khi thêm: **0 → 3**.
2. `deploy/Dockerfile` có một bước **tự kiểm lúc build**: so số file `.sql` trong source tree với số file trong bản install, ⛔ không hardcode con số 3 (thêm `004_*.sql` thì vẫn đúng).
3. `tests/test_packaging.py` ghim cả khai báo `package-data` lẫn đường đọc qua `importlib`.

⭐ **Và `ccxt` + `tqdm` bị bỏ khỏi dependency lõi cùng lượt đó.** 🔬 ⛔ Không file nào trong `ptkt/` hay `tests/` import hai thứ này, nhưng `ccxt` là **39 MB** trong 189 MB `site-packages` ⇒ mỗi image mang thêm 39 MB cho code chưa tồn tại. `ccxt` chuyển sang extra `crypto` (Phase 10 mới cần), `tqdm` bỏ hẳn (`rich` đã có progress). ⚠️ `psycopg` **vẫn phải ở lõi** dù ⛔ không ai import nó: SQLAlchemy nạp nó từ URL `postgresql+psycopg://`.

---

## Định cỡ server và Docker hoá

Con số đầy đủ: `docs/server-sizing.md`. Runbook: `docs/deployment.md`. Đây chỉ là những dữ kiện mà một session sau cần **mà ⛔ không phải mở file**:

🔬 **MEASURED** 2026-12-10, Windows 11 / Python 3.11.9:

| Dữ kiện | Số |
|---|---|
| ⭐ Sàn RAM của **mọi** lệnh `ptkt` (sau `import ptkt.cli`) | **88,6 MB** |
| ⭐ Đỉnh RAM của `scan` toàn thị trường (1.274 mã × 1.270 phiên = 1,62 M bar) | **482,5 MB** |
| Ichimoku 3 đường toàn thị trường, **1 core** | **0,59 s** ⇒ ⭐ CPU ⛔ **không** phải ràng buộc; 2 vCPU là đủ |
| Frame toàn thị trường, `symbol` kiểu `object` → `category` | 169,7 MB → **77,2 MB** ⇒ một `astype` tiết kiệm ~90 MB; cả 3 cột text ~270 MB. ⛔ **Chưa làm** — việc của Phase 2 |
| 1 dòng `qmv_bar.raw` (150 field, JSON) | **4,2 KB** ⇒ 50 mã = 263 MB, toàn thị trường = **6,53 GB** (~25× `ohlcv`) |
| Build context khi ⛔ không có `.dockerignore` | **275 MB** (`.venv` 207, `materials` 36, `.git` 32) so với ~3 MB source |
| Backfill 1.270 phiên | 42–85 phút tuỳ delay; tải về chỉ **19,1 MB** ⇒ băng thông ⛔ không phải ràng buộc |

⭐ **Sửa tại chỗ 2026-12-15 — cấu hình chốt đã hạ:** **2 vCPU / 4 GB / 40 GB** để mở G1, và ⭐ **4 GB cũng đủ cho production** (⛔ không còn là 8 GB). Hai việc làm nên điều đó: `shared_buffers` 1GB → 256MB (**~770 MB** resident, là phần thật) và `query_ohlcv(lookback=250)` (⚠️ **~330 MB** phía ứng dụng, là ước tính tỉ lệ). ⚠️ Con số đỉnh `scan` **~150 MB** là **tỉ lệ từ** 482,5 MB đo được, ⛔ **không** phải một phép đo mới.

⭐⭐ **Ba luật vận hành ⛔ không được bỏ**, mỗi luật đã có test hoặc đã nằm trong artifact:

1. **5432 ⛔ KHÔNG BAO GIỜ ra Internet.** ❗Docker tự ghi iptables và **đi vòng qua `ufw`**, nên một port đã `publish` thì tường lửa host ⛔ không chặn được. `deploy/docker-compose.yml` ⛔ không có `ports:` cho `db` chút nào; cần tunnel thì copy `docker-compose.override.yml.example` (bind `127.0.0.1`).
2. ⭐ **`.gitignore` ⛔ KHÔNG áp dụng cho build context của Docker.** Hai file credential trong `materials/stock-screener/` bị git từ chối **chỉ vì** `.gitignore`; `docker build` ⛔ không đọc file đó. ⇒ `.dockerignore` loại `materials/` và `.env` là một luật **bảo mật**, ⛔ không phải tối ưu cỡ.
3. **`mem_limit` trên app nhưng ⛔ KHÔNG trên `db`.** Giới hạn cgroup của PostgreSQL làm kernel giết backend bên trong cgroup đó; để DB tự quản buffer và chặn app mới là đúng chiều. Trên 4 GB, một `scan` không giới hạn có thể làm OOM killer chọn **PostgreSQL**.

⚠️ Ngoài ra, ⛔ **không có timer `ingest`** trong `deploy/systemd/` — cố ý. Giờ chạy phụ thuộc phép đo "CafeF công bố zip lúc mấy giờ", mà phép đo đó ⛔ chưa làm. Một giờ đoán cho ra một job "thành công mà ⛔ không tải gì", tệ hơn ⛔ không có job.

⚠️ `python:3.11-slim` rất có thể ⛔ **không** có `tzdata`, mà `ZoneInfo("Asia/Ho_Chi_Minh")` cần nó ⇒ `deploy/Dockerfile` cài `tzdata` **vô điều kiện**. ⚠️ UNVERIFIED là slim có sẵn hay không (⛔ không pull được image ở đây), nhưng cài thì đúng ở cả hai trường hợp.

⭐ **Sửa tại chỗ 2026-12-15 — image database đổi thành `postgres:17-alpine`.** TimescaleDB ⛔ không còn nằm trên đường mặc định, vì `ohlcv` được LIST partition theo `interval` và ⚠️ `create_hypertable` gần như chắc chắn ⛔ không nhận một bảng đã declarative-partitioned. Hai hệ quả phải nhớ:

- ❗`timescaledb.max_background_workers` **đã bị gỡ** khỏi `command:`. Một tham số lạ làm PostgreSQL thuần **từ chối khởi động** ⇒ nếu ai đó thêm lại một tham số `timescaledb.*` mà không đổi image thì `make up` **không bao giờ healthy**. `tests/test_deploy.py::test_no_timescale_parameters_are_passed_to_postgres` ghim.
- ⭐ `has_timescaledb()`, `_retention_or_exit`, và hai file `001`/`002` (đổi nhãn **legacy-only**) được **giữ lại cố ý** — rẻ, đã có test, và là đường duy nhất gỡ retention policy 300 ngày khi trỏ vào DB cũ. ⛔ Đừng dọn chúng đi.

### Khảo giá VPS, 2026-12-18 — chi phí bằng đồng

Dự toán đầy đủ: `docs/server-sizing.md` **§10**. Đây là những dữ kiện mà session sau cần **mà ⛔ không phải mở file**:

| Dữ kiện | Nguồn |
|---|---|
| ❗**Nhân Hòa có HAI dòng VPS**, và dòng SSD đắt hơn **2,74 triệu đ/năm** mà cấu hình **yếu hơn** (SSD D: 4 core/3 GB/60 GB = 549.000 đ · NVMe C: 3 core/**4 GB**/55 GB = 321.000 đ) | ✅ WEB 2026-12-18, hai URL ở §10.1 |
| ⭐ Gói khớp §1 là **NVMe Cloud VPS C**, 4 GB ở **mức cơ sở**. ⛔ Gói B ("Phổ biến") chỉ 2,5 GB — **dưới** sàn | ✅ WEB |
| ⚠️ RAM tặng thêm **chỉ có khi cam kết 12 tháng** ⇒ ⛔ **đừng tính vào năng lực** | ✅ WEB |
| ⚠️ Nhân Hòa **đắt gần gấp đôi** quốc tế (Hetzner CX23 cùng cấu hình ≈ €5,99) | ✅ WEB |
| ⭐ Hoàn tiền **30 ngày** ⇒ dùng nó để đặt **cam kết tiền sau phép đo** | ✅ WEB |

⭐⭐ **Khoản Claude API ngang tiền server**, và nó là một **quyết định kỹ thuật**, ⛔ không phải quyết định mua sắm:

- ⚠️ ~600 lượt/tháng trên `claude-opus-5-5` ≈ **$9,5–16,3/tháng**, tức ngang hoặc hơn 321.000 đ tiền VPS.
- ❗**Cache mặc định 5 phút gần như ⛔ không bao giờ trúng** ở tần suất ~20 lượt/ngày (trung bình **72 phút** giữa hai lượt). ⇒ Phải đặt `cache_control: {"type": "ephemeral", "ttl": "1h"}`; tiết kiệm ⚠️ ~180 k đ/tháng, **nhiều hơn** chênh lệch giữa hai gói VPS. Kiểm bằng `usage.cache_read_input_tokens` — bằng 0 qua nhiều lượt nghĩa là cache hỏng.
- **Token đầu ra chiếm 76% chi phí mỗi lượt** ⇒ đòn bẩy là **độ dài bản tin**, ⛔ không phải độ dài system prompt. Rút ngắn system prompt là tối ưu nhầm chỗ.

❗**Quyết định "đặt ở Việt Nam" vẫn ⚠️ chưa được đo.** Lý do ghi ngày 2026-12-10 là "gần CDN CafeF", nhưng §8 liệt kê chính nó là một con số chưa đo, và 🔬 tải trọng thật chỉ là **một file 19,1 MB/ngày** ⇒ độ trễ gần như vô nghĩa. ⭐ Lý do **thật sự mạnh** để ở VN là **rủi ro CafeF chặn/giới hạn IP nước ngoài** — cũng ⚠️ chưa đo, nhưng 🔬 2026-12-09 đã gặp host tạm không tới được sau ~31 request **ngay từ IP trong nước**. ⇒ ⛔ Đừng ghi "ở VN vì độ trễ" như thể đã đo.

⚠️ **Giá mau hỏng.** §10 mang hạn dùng **2027-06-18**; sau mốc đó ⛔ đừng tin con số trong file, mở lại URL.

---

## Môi trường phát triển

🔬 **MEASURED** 2026-12-07, máy Windows 11:

- `.venv` dựng bằng `C:/Python311/python.exe` → **Python 3.11.9**. Máy có cả 3.10/3.11/3.13/3.14, mặc định toàn cục là **3.14.2**.
- ⛔ Dùng 3.11 chứ không 3.14 vì các package data cho Python mới nhất chưa chắc có wheel; và `materials/kt07/AGENTS.md:20` cũng quy ước 3.11.
- `pandas_ta` ⛔ **không** nằm trong dependency: Phase 2 tự cài Ichimoku và ATR (~30 dòng) để kiểm soát quy ước dịch chuyển của Chikou và chu kỳ ATR.
- Image Docker dùng `python:3.11-slim`, ⛔ **không** dùng `alpine` như `materials/kt06/screener/Dockerfile:2` — pandas/numpy trên musl phải build từ source. ⭐ Từ 2026-12-10 đây ⛔ không còn là ghi chú mà là code: `deploy/Dockerfile`, ghim bởi `tests/test_deploy.py`.
- ⛔ Mọi mốc thời gian phải đi qua `LOCAL_TZ`; VPS chạy UTC. Ruff đã bật rule `DTZ` để chặn `datetime` không timezone.
- Console Windows dùng cp1252 → `ptkt/cli.py` gọi `_force_utf8_output()` khi import, nếu không thì output tiếng Việt bị méo. 🔬 **MEASURED**: không reconfigure thì dấu gạch dài ra `\x97` thay vì `\xe2\x80\x94`.
- ⚠️ **Ruff rule `DTZ` ⛔ không bắt được datetime naive do pandas sinh.** 🔬 2026-12-10: `pd.Timestamp(date(...)).to_pydatetime()` cho một datetime **naive** mà `DTZ` cho qua, và PostgreSQL diễn giải nó theo `TimeZone` của session (UTC trên VPS) ⇒ lệch 7 giờ. Đã sửa bằng `db.market_boundary()`. ⇒ Mọi mốc đi vào một query phải qua hàm đó hoặc `sources/_common.daily_bar_ts`, ⛔ không tin `DTZ` một mình.
- ⚠️ **`.env` tồn tại nhưng RỖNG** (🔬 **MEASURED** 2026-12-10, kiểm lại 2026-12-15 ⛔ không đổi: 0 dòng). Nên vẫn ⛔ không có `DATABASE_URL`, và `docker` ⛔ không có trên máy này ⇒ cổng **G1** của `docs/rollout-plan.md` vẫn đóng. ⭐ Từ 2026-12-10 **đã có artifact** (`deploy/`, `Makefile`, `.dockerignore`) nên thứ còn thiếu để mở G1 ⛔ không còn là code, mà là **một máy có Docker** cộng một `.env` đã điền.
- ⚠️ **`make` cũng ⛔ KHÔNG có trên máy này** (🔬 **MEASURED** 2026-12-10: `command -v make` → rỗng). ⇒ ⛔ **Không một `make` target nào từng chạy.** `Makefile` được kiểm gián tiếp: chạy thẳng các lệnh mà nó bọc, cộng `tests/test_deploy.py::test_every_makefile_recipe_line_starts_with_a_tab`. ❗⛔ Đừng viết "`make test` đã chạy" ở bất cứ đâu — tôi đã viết sai câu đó một lần.
- ⚠️ **`pip wheel` ⛔ không chạy được trong `.venv` này**: 🔬 2026-12-10 báo `invalid command 'bdist_wheel'` vì package `wheel` ⛔ không được cài, và `pip wheel` không có `--no-build-isolation` thì phải tải qua mạng. ⇒ Muốn kiểm **cái gì được đóng gói** thì dùng `python -c "import setuptools; setuptools.setup()" build_py --build-lib <dir>` — thuần offline và trả lời đúng câu hỏi đó.
- `PyYAML` nằm trong extra `dev` (⛔ không phải dependency runtime): `tests/test_deploy.py` **parse** `deploy/docker-compose.yml` chứ ⛔ không grep chuỗi. Lý do: file đó ⛔ không chạy được trên máy này, nên nếu cũng ⛔ không parse được thì nó ⛔ **không có phép kiểm nào**.

---

## Session index

| Session log | Trạng thái | Nội dung |
|---|---|---|
| [20261207-1500-system-design-bootstrap.md](sessions/20261207-1500-system-design-bootstrap.md) | done | Thiết kế hệ thống, chốt 8 quyết định kiến trúc, dựng Phase 0: `pyproject.toml`, `.env.example`, `ptkt/config.py`, `ptkt/cli.py`, `docs/methodology-mapping.md`, 46 test. Phát hiện `vnstock` bị xoá/quarantine khỏi PyPI → Phase 1 bị chặn |
| [20261209-1615-cafef-data-layer.md](sessions/20261209-1615-cafef-data-layer.md) | done | Khảo sát project cũ `materials/stock-screener`; dỡ blocker `vnstock` bằng CafeF; chặn hai file credential khỏi git; dựng `ptkt/data/` (db, 3 migration, CafeF reader, resample D→W, ingest+backfill resume được) + 4 lệnh CLI mới; 111 test. 🔬 Đo được CafeF chỉ lùi tới **2022-01-13** |
| [20261210-1027-review-fixes-and-rollout-plan.md](sessions/20261210-1027-review-fixes-and-rollout-plan.md) | done | Code review toàn bộ code đã có → 22 phát hiện; sửa hết P0→P3. ❗Lớn nhất: ⛔ không có đường dựng DB mới (`init_db` không ai gọi) ⇒ thêm `ptkt init-db` + hàng rào `to_regclass` cho 001/002. Cộng: hai tài liệu nói ngược code về đơn vị giá, `last_seen` đi lùi, `query_ohlcv` lệch 7 giờ, guard số dòng rỗng nghĩa, cờ `partial` sai khi lễ thứ Sáu. Viết `docs/rollout-plan.md` (3 cổng chặn + Phase 2→10 + deploy). 115 → **168 test** |
| [20261210-1128-server-sizing-and-dockerization.md](sessions/20261210-1128-server-sizing-and-dockerization.md) | done | Định cỡ server + Docker hoá, theo yêu cầu của người dùng. Viết `docs/server-sizing.md` (2 vCPU / 4–8 GB / 40–80 GB, bảng RAM quy từ số đo, tune PostgreSQL, cài gì lên host) và `docs/deployment.md` (runbook). Dựng `deploy/` thật: Dockerfile multi-stage non-root, compose với `service_healthy` + `profiles` + ⛔ không publish 5432, systemd, `backup.sh`, `Makefile`, `.dockerignore`. ❗Tìm và sửa một lỗi đóng gói: 🔬 **0 / 3** file migration `.sql` ⛔ không được đóng gói ⇒ `ptkt migrate` sẽ raise trong container. Bỏ `ccxt` (39 MB) + `tqdm` khỏi lõi. 168 → **207 test**. ⚠️ Toàn bộ `deploy/` **chưa từng được build hay chạy** — G1 vẫn đóng |
| [20261215-1113-read-shallow-store-deep.md](sessions/20261215-1113-read-shallow-store-deep.md) | done | Trả lời "PostgreSQL có nặng không": ⛔ **không đổi engine** (lý do là kiến trúc, ⛔ không phải dung lượng; số user ⛔ không liên quan). Cài **đọc nông / lưu sâu**: `query_ohlcv(lookback=N)` bằng `row_number()`. **LIST partition `ohlcv` theo `interval`** ⇒ `ohlcv_1d`/`ohlcv_1w`, thêm cột `sessions`/`partial`, lệnh mới `ptkt resample-weekly`. Bỏ TimescaleDB khỏi đường mặc định (`postgres:17-alpine`), hạ tune, đặt pool tường minh (❗rút lại con số `max_connections=10` của chính mình). Production hạ **8 GB → 4 GB**. 207 → **224 test**. ⚠️ ⛔ Chưa một câu `PARTITION OF` nào chạm một server; G1 vẫn đóng |
| [20261218-1018-nhanhoa-vps-cost-estimate.md](sessions/20261218-1018-nhanhoa-vps-cost-estimate.md) | done | Khảo giá VPS theo URL người dùng gửi, rồi viết **§10 "Chi phí thật"** vào `docs/server-sizing.md` (§1 trước đó mang tên "Mua gì" mà ⛔ không có con số đồng nào). ❗Phát hiện: Nhân Hòa có **hai** dòng VPS, dòng SSD đắt hơn **2,74 triệu đ/năm** mà **yếu hơn** ⇒ gói đúng là **NVMe Cloud VPS C** (321.000 đ/tháng). ⭐ Khoản **Claude API ngang tiền server**, và cache mặc định 5 phút ⛔ không trúng ở ~20 lượt/ngày. Tổng dự toán ⚠️ **~605.000 đ/tháng**. ⚠️ Lượt này chỉ là tài liệu: ⛔ không thuê, ⛔ không thanh toán, ⛔ không chạm code; G1 vẫn đóng |

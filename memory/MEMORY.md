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

⭐ **Sửa tại chỗ 2026-12-10: `docs/rollout-plan.md` giờ là nguồn chân lý cho lộ trình.** Section này trước đây trỏ tới `C:\Users\quangnh14\.claude\plans\t-i-mu-n-thi-t-k-lexical-piglet.md`. ⚠️ File đó **nằm ngoài repo** nên ⛔ không survive một bản clone ⇒ nó ⛔ **không còn** là nguồn chân lý, chỉ là lịch sử của một session. Ba chỗ nội dung đã khác bản cũ, ghi ở `docs/rollout-plan.md` §7.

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
| 3 | **Retention policy xoá dữ liệu > 300 ngày** | `models/timescaledb/ohlcv.py:76` và `.../signal.py:62`; comment `questdb/ohlcv.py:49` nói rõ "tối ưu cho 300 ngày" ⇒ **cố ý** | 300 ngày lịch ≈ 205 phiên — **thấp hơn** gate `MIN_BARS_DAILY=250` của chính hệ này |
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

⭐ **Sửa tại chỗ 2026-12-10** (dữ kiện cũ nêu "dòng 24–25" đã lệch): 🔬 **MEASURED** `git check-ignore -v` trả **`.gitignore:38`** cho cả hai file — giờ có **ba** luật, hai luật hẹp ở dòng 24–25 và một luật `/materials/stock-screener` ở dòng 38 loại **cả cây**. Luật cuối thắng, nên bảo vệ **mạnh hơn** trước, ⛔ không yếu hơn. ⚠️ Dòng 38 nằm dưới tiêu đề `# OS và editor`, tức là đặt sai chỗ — vô hại nhưng gây nhầm khi đọc.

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

## Môi trường phát triển

🔬 **MEASURED** 2026-12-07, máy Windows 11:

- `.venv` dựng bằng `C:/Python311/python.exe` → **Python 3.11.9**. Máy có cả 3.10/3.11/3.13/3.14, mặc định toàn cục là **3.14.2**.
- ⛔ Dùng 3.11 chứ không 3.14 vì các package data cho Python mới nhất chưa chắc có wheel; và `materials/kt07/AGENTS.md:20` cũng quy ước 3.11.
- `pandas_ta` ⛔ **không** nằm trong dependency: Phase 2 tự cài Ichimoku và ATR (~30 dòng) để kiểm soát quy ước dịch chuyển của Chikou và chu kỳ ATR.
- Image Docker dùng `python:3.11-slim`, ⛔ **không** dùng `alpine` như `materials/kt06/screener/Dockerfile:2` — pandas/numpy trên musl phải build từ source.
- ⛔ Mọi mốc thời gian phải đi qua `LOCAL_TZ`; VPS chạy UTC. Ruff đã bật rule `DTZ` để chặn `datetime` không timezone.
- Console Windows dùng cp1252 → `ptkt/cli.py` gọi `_force_utf8_output()` khi import, nếu không thì output tiếng Việt bị méo. 🔬 **MEASURED**: không reconfigure thì dấu gạch dài ra `\x97` thay vì `\xe2\x80\x94`.
- ⚠️ **Ruff rule `DTZ` ⛔ không bắt được datetime naive do pandas sinh.** 🔬 2026-12-10: `pd.Timestamp(date(...)).to_pydatetime()` cho một datetime **naive** mà `DTZ` cho qua, và PostgreSQL diễn giải nó theo `TimeZone` của session (UTC trên VPS) ⇒ lệch 7 giờ. Đã sửa bằng `db.market_boundary()`. ⇒ Mọi mốc đi vào một query phải qua hàm đó hoặc `sources/_common.daily_bar_ts`, ⛔ không tin `DTZ` một mình.
- ⚠️ **`.env` tồn tại nhưng RỖNG** (🔬 **MEASURED** 2026-12-10: 0 dòng). Nên vẫn ⛔ không có `DATABASE_URL`, và `docker` ⛔ không có trên máy này ⇒ cổng **G1** của `docs/rollout-plan.md` vẫn đóng.

---

## Session index

| Session log | Trạng thái | Nội dung |
|---|---|---|
| [20261207-1500-system-design-bootstrap.md](sessions/20261207-1500-system-design-bootstrap.md) | done | Thiết kế hệ thống, chốt 8 quyết định kiến trúc, dựng Phase 0: `pyproject.toml`, `.env.example`, `ptkt/config.py`, `ptkt/cli.py`, `docs/methodology-mapping.md`, 46 test. Phát hiện `vnstock` bị xoá/quarantine khỏi PyPI → Phase 1 bị chặn |
| [20261209-1615-cafef-data-layer.md](sessions/20261209-1615-cafef-data-layer.md) | done | Khảo sát project cũ `materials/stock-screener`; dỡ blocker `vnstock` bằng CafeF; chặn hai file credential khỏi git; dựng `ptkt/data/` (db, 3 migration, CafeF reader, resample D→W, ingest+backfill resume được) + 4 lệnh CLI mới; 111 test. 🔬 Đo được CafeF chỉ lùi tới **2022-01-13** |
| [20261210-1027-review-fixes-and-rollout-plan.md](sessions/20261210-1027-review-fixes-and-rollout-plan.md) | done | Code review toàn bộ code đã có → 22 phát hiện; sửa hết P0→P3. ❗Lớn nhất: ⛔ không có đường dựng DB mới (`init_db` không ai gọi) ⇒ thêm `ptkt init-db` + hàng rào `to_regclass` cho 001/002. Cộng: hai tài liệu nói ngược code về đơn vị giá, `last_seen` đi lùi, `query_ohlcv` lệch 7 giờ, guard số dòng rỗng nghĩa, cờ `partial` sai khi lễ thứ Sáu. Viết `docs/rollout-plan.md` (3 cổng chặn + Phase 2→10 + deploy). 115 → **168 test** |

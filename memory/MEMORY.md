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

Kế hoạch đầy đủ 11 mục nằm ở `C:\Users\quangnh14\.claude\plans\t-i-mu-n-thi-t-k-lexical-piglet.md` — ⚠️ file đó **nằm ngoài repo**, nên ⛔ không survive một bản clone mới. Phần cốt lõi của nó được đẩy vào file này và các session log.

---

## ❗`vnstock` không còn cài được từ PyPI — Phase 1 đang bị chặn

🔬 **MEASURED** 2026-12-07 (`curl` lên Simple API và JSON API của PyPI):

| Package | Simple API | `project-status` | JSON API |
|---|---|---|---|
| `vnstock` | **404** | — | 404 → **đã bị xoá hẳn** |
| `vnstock3`, `vnstock-data`, `vnstock-ezchart`, `vnstock-pipeline` | 200 | **quarantined** | 404 |
| `requests` (đối chứng) | 200 | active | 200 |

✅ **WEB** (https://blog.pypi.org/posts/2025-08-14-project-status-markers/, mở 2026-12-07): theo PEP 792, `quarantined` nghĩa là PyPI coi project "generally unsafe for use, e.g. due to malware" và ⛔ không serve file nào của nó.

Hệ quả:

- `materials/kt06/screener/requirements.txt:3` yêu cầu `vnstock>=3.2.6` → ⛔ **prototype không dựng lại được** từ PyPI.
- `pyproject.toml` để `vnstock` thành extra **không pin version**, chỉ để **ghi lại** phụ thuộc của prototype, ⛔ không phải để cài.
- ⛔ **Agent không tự cài nó từ GitHub.** Repo `https://github.com/thinh-vu/vnstock` vẫn trả 200 (🔬 **MEASURED** 2026-12-07) nên khả thi về kỹ thuật, nhưng ⚠️ **UNVERIFIED** vì sao PyPI gắn cờ — đây là quyết định của người dùng.

⭐ **Nguồn OHLCV chứng khoán VN là câu hỏi mở.** Bốn hướng đã nêu ở `memory/sessions/20261207-1500-system-design-bootstrap.md` mục Follow-up. Lưu ý: session này có server MCP `tcbs-mcp` trong cấu hình nhưng nó **cần đăng nhập OAuth**, ⛔ không làm được trong session không tương tác.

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
2. **Đơn vị giá**: `materials/kt06/screener/ichimoku.py:325` lọc thanh khoản ở `10_000_000` trong khi `bai7.md:213` nói **10 tỷ** — hai con số chỉ khớp nếu nguồn trả giá bằng **nghìn đồng**. Hệ thống chuẩn hoá về VND ngay tại ingest (`PRICE_UNIT`) và kiểm tra khởi động.
3. **Cột Bid/Ask footprint**: bản tóm tắt buổi 7 của KT07 ghi ngược nghĩa. Đúng là **trái = bán chủ động, phải = mua chủ động** (`KT07...md:2118`).

---

## Hai biến có đòn bẩy cao nhất lên chất lượng tín hiệu

Theo backtest 808 mã 2010–2024 của `materials/kt06/bai7.md` (✅ **REPO**) — ⚠️ chưa đo lại trên dữ liệu của repo này:

1. **Ba gate lọc sân chơi** (vốn hoá > 1.000 tỷ, giá > 10.000, thanh khoản MA20 > 10 tỷ): drawdown từng giao dịch giảm từ 60–100% xuống **15–26%**, số mã từ 1.600+ còn **175** (`bai7.md:218-240`).
2. **Chỉ vào lệnh ở giai đoạn đáy (San-sen)**: số giao dịch giảm từ 4.000+ xuống **~25–50 trong 15 năm**, win rate 50–70%, expectancy cao nhất 4R+, drawdown cao nhất 26% (`bai7.md:242-274`).

❗Và phát hiện quan trọng nhất: tín hiệu **KJ1/KJ2** (do giảng viên phát triển) xếp đầu bảng SQN, còn **"Mua sớm"** — Tenkan×Kijun + Chikou×Giá, chính là thứ prototype `materials/kt06/screener/ichimoku.py` đang quét — xếp **cuối bảng**, SQN 1,2–1,3, drawdown 60–100% (`bai7.md:174-199`). Prototype ⛔ **không cài** KJ1, KJ2, KM1, KM2.

⚠️ Thứ hạng ở vùng đáy **đảo** so với toàn bộ: KJ2 tốt hơn KJ1 khi mua đáy (`bai7.md:262-268`). Trọng số score phải lấy từ số đo của Phase 3, ⛔ không phải từ bảng này.

---

## Môi trường phát triển

🔬 **MEASURED** 2026-12-07, máy Windows 11:

- `.venv` dựng bằng `C:/Python311/python.exe` → **Python 3.11.9**. Máy có cả 3.10/3.11/3.13/3.14, mặc định toàn cục là **3.14.2**.
- ⛔ Dùng 3.11 chứ không 3.14 vì các package data cho Python mới nhất chưa chắc có wheel; và `materials/kt07/AGENTS.md:20` cũng quy ước 3.11.
- `pandas_ta` ⛔ **không** nằm trong dependency: Phase 2 tự cài Ichimoku và ATR (~30 dòng) để kiểm soát quy ước dịch chuyển của Chikou và chu kỳ ATR.
- Image Docker dùng `python:3.11-slim`, ⛔ **không** dùng `alpine` như `materials/kt06/screener/Dockerfile:2` — pandas/numpy trên musl phải build từ source.
- ⛔ Mọi mốc thời gian phải đi qua `LOCAL_TZ`; VPS chạy UTC. Ruff đã bật rule `DTZ` để chặn `datetime` không timezone.
- Console Windows dùng cp1252 → `ptkt/cli.py` gọi `_force_utf8_output()` khi import, nếu không thì output tiếng Việt bị méo. 🔬 **MEASURED**: không reconfigure thì dấu gạch dài ra `\x97` thay vì `\xe2\x80\x94`.

---

## Session index

| Session log | Trạng thái | Nội dung |
|---|---|---|
| [20261207-1500-system-design-bootstrap.md](sessions/20261207-1500-system-design-bootstrap.md) | done | Thiết kế hệ thống, chốt 8 quyết định kiến trúc, dựng Phase 0: `pyproject.toml`, `.env.example`, `ptkt/config.py`, `ptkt/cli.py`, `docs/methodology-mapping.md`, 46 test. Phát hiện `vnstock` bị xoá/quarantine khỏi PyPI → Phase 1 bị chặn |

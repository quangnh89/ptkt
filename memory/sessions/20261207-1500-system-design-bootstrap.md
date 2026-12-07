---
status: done
started: 2026-12-07 15:00
goal: Thiết kế hệ thống screener KT06 + phân tích pha KT07 + bot Telegram, và dựng xong Phase 0 (bootstrap) của package `ptkt`.
---

# Session: Thiết kế hệ thống và bootstrap package `ptkt`

## Mục tiêu

Biến hai phương pháp đang nằm ở dạng tài liệu (`materials/kt06/`, `materials/kt07/`) thành một hệ thống chạy được: quét toàn thị trường (chứng khoán VN + crypto), gán pha Wyckoff, hợp nhất tham chiếu VNOrderFlow/QMV, và phát ra khuyến nghị có tỷ lệ % NAV, stop-loss theo cấu trúc, vùng chốt lời. Giao diện là bot Telegram chạy trên VPS.

Lượt này chỉ làm **Phase 0 — Bootstrap**. Các phase 1–10 nằm ở kế hoạch đã được người dùng phê duyệt (xem mục Kế hoạch).

## Trạng thái khi bắt đầu

Đây là **session log đầu tiên** của repo; `memory/MEMORY.md` trống, không có session trước để trỏ tới.

Trên đĩa (✅ **REPO**, `git status`: toàn bộ ở trạng thái `A`, chưa có commit nào):

| Thứ | Đường dẫn |
|---|---|
| Luật vận hành | `AGENTS.md`, `CLAUDE.md` |
| Giáo trình KT06, 10 bài | `materials/kt06/bai*.md` |
| Prototype screener Ichimoku | `materials/kt06/screener/` (8 file `.py`, `Dockerfile`, `db/docker-compose.yml`) |
| Tài liệu tổng hợp KT07, 2.144 dòng | `materials/kt07/KT07-Phuong-phap-tong-hop.md` |
| Skill phân tích chart KT07 | `materials/kt07/ai-assistant/claude-skill/kt07-chart-analyst/SKILL.md` |
| PDF hướng dẫn VNOrderFlow, QMV | `materials/vnorderflow/`, `materials/qmv/` |

⛔ Chưa có: `ptkt/`, `tests/`, `docs/`, `pyproject.toml`, `.env.example` ở gốc repo.

## Kế hoạch

Kế hoạch đầy đủ 11 mục đã được người dùng phê duyệt và lưu ở
`C:\Users\quangnh14\.claude\plans\t-i-mu-n-thi-t-k-lexical-piglet.md`
(⚠️ file này **nằm ngoài repo** nên không survive một bản clone mới — những phần cốt lõi của nó phải được đẩy vào `memory/MEMORY.md` khi từng phase hoàn tất, theo `AGENTS.md` §3.5).

Quyết định của người dùng trong session này (2026-12-07):

| Chủ đề | Lựa chọn |
|---|---|
| Khung quản trị rủi ro | Tính cả KT06 và KT07 rồi lấy **MIN**, chặn thêm bởi ≤10% NAV/mã |
| VNOrderFlow / QMV | Adapter + nhập liệu tay trước, tự động hoá sau |
| Giao diện | Bot Telegram: tự đẩy vào channel read-only + chat 1-1 phân tích theo yêu cầu |
| Nội dung bot trả lời | Engine tính số + Claude API diễn giải; LLM ⛔ không được tự sinh con số |
| Đầu vào của bot | Chỉ text. ⛔ Không nhận ảnh chart |
| Riêng tư | Channel: không có NAV và số lượng tuyệt đối. Chat riêng: có đủ |
| Runtime | VPS ngoài, 24/7 |
| Crypto | Cùng engine, sàn Binance, chỉ dữ liệu nến |

Thứ tự phase: 0 Bootstrap → 1 Data layer → 2 KT06 engine → 3 Backtest → 4 KT07 engine → 5 Decision → 6 Bot + template → 7 Diễn giải LLM → 8 Deploy VPS → 9 Tham chiếu ngoài → 10 Crypto parity.

Phase 3 (backtest) đặt **trước** KT07 vì nó là thứ duy nhất biến các con số của giáo trình thành số đo trên dữ liệu thật; trọng số xếp hạng lấy từ đó. Phase 6 (bot + template) đặt **trước** Phase 7 (LLM) để bot chạy được và kiểm chứng được mà chưa tốn tiền API.

### Việc của Phase 0 trong lượt này

1. Session log này (`status: planned`).
2. `pyproject.toml` — package `ptkt`, Python 3.11.
3. `.env.example` ở gốc repo, công bố mọi key (`AGENTS.md` §5).
4. `ptkt/config.py` — đọc `.env`, validate, ⛔ không bày ra mặc định cho key bắt buộc.
5. `ptkt/cli.py` — khung lệnh, `ptkt --version` chạy được.
6. `docs/methodology-mapping.md` — ánh xạ từng luật nghiệp vụ → `file:dòng` trong `materials/`.
7. `.venv` bằng Python 3.11 (`C:\Python311\python.exe`).

## Việc KHÔNG làm trong lượt này

- ⛔ Không cài logic nghiệp vụ nào (Ichimoku, Wyckoff, VSA, sizing) — đó là Phase 1–5.
- ⛔ Không chạm vào `materials/` — code được **copy** sang `ptkt/`, bản gốc giữ nguyên làm tham chiếu.
- ⛔ Không gọi Claude API, không tạo bot Telegram, không deploy.
- ⛔ Không `git commit` / `git push` (`AGENTS.md` §6).
- ⛔ Không migration database (chưa biết DB của người dùng đang có dữ liệu gì).

## Kết quả

### Cái gì trên đĩa đã thay đổi

| File | Nội dung |
|---|---|
| `pyproject.toml` | Package `ptkt`, Python `>=3.11,<3.13`, entry point `ptkt = ptkt.cli:app`, ruff + pytest config |
| `.env.example` | 44 key, mỗi key có mô tả và trích nguồn giáo trình. 4 key bắt buộc để trống có chủ ý |
| `ptkt/__init__.py` | Docstring mô tả layout, `__version__ = "0.1.0"` |
| `ptkt/config.py` | 533 dòng. 9 dataclass section, validate, `Decimal` thay vì `float` cho mọi tỷ lệ tiền |
| `ptkt/cli.py` | 263 dòng. `--version`, `config`, 9 lệnh stub exit code 2 |
| `tests/test_config.py` | 33 test |
| `tests/test_cli.py` | 13 test |
| `docs/methodology-mapping.md` | Ánh xạ 8 mục: gates, KT06, KT07, quản trị vị thế, backtest, vận hành, 9 điểm xung đột, 8 chỗ phương pháp tự giới hạn |
| `memory/MEMORY.md` | Thêm 6 section dữ kiện bền |
| `.venv/` | Python 3.11.9 (bị `.gitignore` loại) |

⛔ `materials/` ⛔ không bị sửa một dòng nào.

### Lệnh đã chạy và kết quả

🔬 **MEASURED** (2026-12-07, máy Windows 11, `.venv` Python 3.11.9):

| Lệnh | Kết quả |
|---|---|
| `C:/Python311/python.exe -m venv .venv` | OK, Python 3.11.9 |
| `.venv/Scripts/python.exe -m pip install -e ".[dev]"` | OK **sau khi** gỡ `vnstock` khỏi dependency — xem Correction |
| `.venv/Scripts/ptkt.exe --version` | `ptkt 0.1.0` |
| `.venv/Scripts/ptkt.exe config` | In 2 bảng; 4 capability báo `not ready` kèm đúng tên key thiếu |
| `.venv/Scripts/ptkt.exe scan` | Exit 2, `not implemented yet ... Phase 2 — KT06 engine` |
| `.venv/Scripts/python.exe -m ruff check ptkt tests` | `All checks passed!` |
| `.venv/Scripts/python.exe -m pytest tests/ -q` | **46 passed** |

Biến môi trường đã dùng: không có. `ptkt config` chạy với `.env` không tồn tại, nên mọi giá trị là mặc định trong code.

### ❗Chặn cứng phát hiện được: `vnstock` không còn cài được từ PyPI

🔬 **MEASURED** (2026-12-07, `curl -s -o /dev/null -w '%{http_code}' https://pypi.org/simple/<pkg>/` và `.../pypi/<pkg>/json`):

| Package | Simple API | `project-status` | JSON API |
|---|---|---|---|
| `vnstock` | **404** | — | 404 |
| `vnstock3` | 200 | **quarantined** | 404 |
| `vnstock-data` | 200 | **quarantined** | 404 |
| `vnstock-ezchart` | 200 | **quarantined** | — |
| `vnstock-pipeline` | 200 | **quarantined** | — |
| `requests` (đối chứng) | 200 | active | 200 |

✅ **WEB** (https://blog.pypi.org/posts/2025-08-14-project-status-markers/, mở 2026-12-07): theo PEP 792, `quarantined` nghĩa là "project is considered generally unsafe for use, e.g. due to malware"; PyPI ⛔ không serve file nào của nó. Quarantined thì Simple API trả 200 kèm marker còn JSON API trả 404 — đúng khớp với `vnstock3`/`vnstock-data`. `vnstock` trả 404 ở **cả hai** API, nghĩa là nó đã bị **xoá hẳn**, không phải quarantine.

Hệ quả: `materials/kt06/screener/requirements.txt:3` yêu cầu `vnstock>=3.2.6` → ⛔ prototype **không dựng lại được** từ PyPI, và Phase 1 ⛔ không có nguồn OHLCV chứng khoán VN.

Hành động trong lượt này: gỡ `vnstock` khỏi `dependencies`, chuyển thành extra `[project.optional-dependencies] vnstock` **không pin version**, kèm comment giải thích rằng extra này tồn tại để **ghi lại** phụ thuộc của prototype, ⛔ không phải để cài. ⛔ **Không** cài từ GitHub — chọn nguồn dữ liệu thay thế là quyết định của người dùng, và cài một package PyPI đang gắn cờ malware từ một kênh khác là việc agent không tự làm.

Repo gốc `https://github.com/thinh-vu/vnstock` vẫn trả 200 (🔬 **MEASURED** 2026-12-07) nên cài từ git là khả thi về mặt kỹ thuật, nhưng ⚠️ **UNVERIFIED** về việc code ở đó có sạch hay không, và vì sao PyPI gắn cờ.

## Correction

1. **`vnstock` trong dependency ban đầu là sai.** Lần `pip install -e ".[dev]"` đầu tiên fail với `No matching distribution found for vnstock>=3.2.6`. Tôi đã copy phụ thuộc này từ `materials/kt06/screener/requirements.txt` mà ⛔ không kiểm nó còn tồn tại không — đúng vào lỗi mà `AGENTS.md` §3.2 cảnh báo ("xác minh trước khi tin"). Đã sửa bằng cách gỡ khỏi `dependencies`.

2. **Lệnh `pip install` đầu tiên của tôi báo "INSTALL OK" trong khi nó fail.** Nguyên nhân: tôi nối `pip install ... | tail -20 && echo OK`, nên exit code của pipeline là của `tail` chứ không phải của `pip`. Các lệnh sau đã thêm `set -o pipefail`. Ghi lại vì đây là cách một lượt chạy báo thành công giả.

3. **Kế hoạch được phê duyệt ghi `ohlcv.py:66` cho `interval='1D'`; đúng là dòng 67.** 🔬 **MEASURED** 2026-12-07 (`sed -n '63,68p'`). `docs/methodology-mapping.md` ⛔ không chứa lỗi này.

4. **Encoding console.** `ptkt scan` lần đầu in dấu gạch dài thành `?` vì console Windows dùng cp1252. Đã thêm `_force_utf8_output()` vào `ptkt/cli.py`. 🔬 **MEASURED**: sau fix, byte là `\xe2\x80\x94`; nếu ⛔ không reconfigure thì là `\x97`, tức strict UTF-8 decode sẽ fail. `tests/test_cli.py::test_vietnamese_output_survives_a_subprocess` chạy CLI như một process thật (CliRunner bắt text trong process nên ⛔ không phát hiện được lỗi này).

## Chưa xác minh / chưa làm

| Việc | Trạng thái |
|---|---|
| Nguồn OHLCV chứng khoán VN | ❗**Chặn Phase 1.** Đang chờ người dùng quyết định — xem Follow-up |
| Nghi vấn look-ahead ở Chikou của prototype | ⚠️ **UNVERIFIED**. `pandas_ta` ⛔ chưa cài nên chưa đọc được `ICS_26` do nó sinh ra. Phase 2 sẽ tự cài Ichimoku nên câu hỏi này thành không liên quan, nhưng ⛔ chưa chứng minh được prototype sai |
| vnstock có đủ lịch sử tới 2010 không | ⚠️ **UNVERIFIED**, và giờ là câu hỏi sai vì vnstock không cài được |
| Endpoint VNOrderFlow | ⚠️ **UNVERIFIED**. 🔬 **MEASURED** 2026-12-07: `https://vnorderflow.com/` trả 200, `/api/<path không tồn tại>` trả `404 application/json` → có backend JSON sau `/api/`, nhưng ⛔ chưa biết endpoint nào |
| Nội dung 2 file PDF (`materials/vnorderflow/`, `materials/qmv/`) | ⛔ Chưa đọc được: môi trường ⛔ không có `pypdf`, ⛔ không có `poppler`, và PDF ⛔ không chứa URL nào có thể grep ra |
| `db/docker-compose.yml` | 🔬 **MEASURED**: trỏ `./database/timescale.env` (dòng 7) và `./database/pgadmin.env` (dòng 26) nhưng file thật ở `db/timescale.env`, `db/pgadmin.env` → ⛔ compose này chưa chạy được. Sửa ở Phase 8, ⛔ chưa sửa trong lượt này |
| Migration bảng `ohlcv` | ⛔ Chưa làm. ⛔ Chưa biết DB của người dùng đang chứa dữ liệu gì |

## Follow-up đề xuất

1. ❗**Người dùng cần chọn nguồn OHLCV chứng khoán VN** trước khi Phase 1 bắt đầu. Bốn hướng:
   a. Viết client HTTP mỏng gọi thẳng API của VCI/TCBS — chính là thứ `vnstock` bọc lại. Bền hơn về lâu dài, ⛔ không phụ thuộc package bị gắn cờ, nhưng phải tự dò và tự bảo trì endpoint.
   b. Dùng `tcbs-mcp` — server MCP đã có trong cấu hình session này nhưng **cần đăng nhập OAuth**, ⛔ không làm được trong session không tương tác.
   c. Làm FireAnt thành nguồn chính, chạy ingest trên máy Windows rồi đẩy lên DB của VPS. Đổi lại: VPS phụ thuộc máy cá nhân bật.
   d. Cài `vnstock` từ GitHub. ⚠️ Chấp nhận rủi ro của một package PyPI đang gắn cờ `quarantined`; ⛔ tôi ⛔ không tự làm việc này.
2. Đọc 2 file PDF: cần `pypdf` (cài vào `.venv`) hoặc người dùng trích xuất giúp. Chúng là nguồn duy nhất về cấu trúc dữ liệu VNOrderFlow và QMV.
3. Người dùng commit lượt này. Gợi ý commit message ở cuối phần báo cáo cho người dùng.

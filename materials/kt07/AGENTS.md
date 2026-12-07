# AGENTS.md

## Tổng quan dự án

Tài liệu ôn tập khóa học **KT07 — Giao dịch theo dòng tiền thông minh** (QMV) và bộ chỉ dẫn dựng trợ lý AI phân tích chart theo phương pháp KT07.

## Cấu trúc thư mục

| Đường dẫn | Nội dung |
|---|---|
| `KT07-Phuong-phap-tong-hop.md` | Tài liệu tổng hợp toàn bộ phương pháp |
| `KT07-On-tap-Hoi-Dap.xlsx` | Bộ câu hỏi ôn tập |
| `materials/` | Tài liệu gốc: slide PDF từng buổi, ghi chép `bai*.md`, dữ liệu xuất từ Discord |
| `ai-assistant/` | Chỉ dẫn trợ lý AI phân tích chart và Claude Skill `kt07-chart-analyst` |

`ai-assistant/claude-skill/kt07-chart-analyst/references/KT07-Phuong-phap-tong-hop.md` là bản sao của tài liệu tổng hợp ở thư mục gốc. Khi sửa một bản thì cập nhật bản còn lại cho khớp.

## Môi trường Python

Mọi lệnh Python và pip (chạy script, cài gói, gọi module) **bắt buộc** dùng virtualenv của dự án tại `E:\Projects\qmv-kt07\.venv` (Python 3.11).

- Gọi thẳng file thực thi trong `.venv`. Không dùng `python`, `pip` hay `py` của hệ thống.
- Cài gói bằng `python -m pip` của `.venv`. Không cài với `--user`, không cài vào Python toàn cục.
- Không tạo virtualenv mới.

PowerShell:

```powershell
.\.venv\Scripts\python.exe script.py
.\.venv\Scripts\python.exe -m pip install <package>
```

Bash (Git Bash):

```bash
.venv/Scripts/python.exe script.py
.venv/Scripts/python.exe -m pip install <package>
```

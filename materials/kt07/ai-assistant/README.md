# Trợ lý AI phân tích chart theo KT07

Bộ này giúp bạn dựng một trợ lý AI: bạn **chụp ảnh màn hình chart** (cổ phiếu, phái sinh hoặc crypto) và gửi lên, trợ lý sẽ đối chiếu chart với phương pháp KT07, **chỉ ra dữ liệu còn thiếu và yêu cầu bạn bổ sung chỉ báo cụ thể** (chỉ báo nào, thông số gì, khung thời gian nào, hiển thị trong khoảng thời gian nào), rồi trả về phân tích theo một khuôn cố định.

> **Trợ lý đưa quan điểm mua/bán và không dự báo giá.** Nó làm hai việc AI làm tốt: soát chart theo checklist của phương pháp, và phản biện nhận định của bạn. Quyết định vẫn là của bạn. Đưa quan điểm mua/bán/giữ nhưng phải lưu ý rằng: **"Đây không phải khuyến nghị đầu tư mà chỉ là các phân tích dựa trên dữ liệu"**.

## Có gì trong thư mục

| File | Dùng làm gì |
|---|---|
| `KT07-chart-analyst-instructions.md` | **Chỉ dẫn cố định** (system prompt), 5.885 ký tự — dán vào Gem, Custom GPT hoặc Claude Project |
| `claude-skill/kt07-chart-analyst/SKILL.md` | Cùng nội dung, định dạng Claude Skill (có phần đầu `name` + `description`) |
| `claude-skill/kt07-chart-analyst/references/KT07-Phuong-phap-tong-hop.md` | Bản sao tài liệu tổng hợp, để Skill tra cứu |
| `../KT07-Phuong-phap-tong-hop.md` | Tài liệu tổng hợp — dùng làm **tài liệu nền (knowledge file)** cho mọi nền tảng |

Chỉ dẫn được viết theo khung 7 phần **C.O.R.G.I.C.E** (Context · Output format · Role · Goal · Instruction · Constraints · Examples), mở đầu bằng **dòng kích hoạt 4 vế** (làm gì · không làm gì · khi nào không dùng · những câu bạn hay gõ).

> ⚠️ Giao diện và giới hạn của các nền tảng đổi rất nhanh. Các bước dưới đây mô tả **trình tự**, vị trí nút có thể đã khác. Giới hạn ký tự/số file nêu ở đây là tại thời điểm viết — hãy kiểm tra lại.

---

## Cách 1 — Gemini Gems (miễn phí)

1. Mở Gemini → **Gem manager** (Quản lý Gem) → **New Gem** (Tạo Gem mới).
2. **Tên:** `Trợ lý chart KT07`. **Mô tả:** "Soát chart theo Volume Profile – Wyckoff – VSA – Order Flow; không khuyến nghị mua bán".
3. **Instructions:** dán toàn bộ nội dung `KT07-chart-analyst-instructions.md`.
4. **Knowledge:** tải lên `KT07-Phuong-phap-tong-hop.md` (nếu Gem không nhận `.md`, đổi đuôi thành `.txt` hoặc in ra PDF).
5. Lưu, rồi **chạy thử trên 2–3 chart thật và sửa chỉ dẫn ít nhất 2 lượt** — trợ lý viết xong lần đầu hiếm khi đúng ngay.

## Cách 2 — ChatGPT Custom GPT (cần gói trả phí)

1. ChatGPT → **Explore GPTs** → **Create** → tab **Configure**.
2. **Name / Description:** như trên.
3. **Instructions:** dán `KT07-chart-analyst-instructions.md` (ô này giới hạn khoảng 8.000 ký tự — bản này 5.885 ký tự nên vừa).
4. **Knowledge:** tải lên `KT07-Phuong-phap-tong-hop.md`.
5. **Capabilities:** bật phần xem ảnh; không cần tìm web (trợ lý không được lấy giá từ nguồn ngoài chart bạn gửi).
6. **Conversation starters** gợi ý: "Phân tích chart này theo KT07", "Vùng đi ngang này tích lũy hay phân phối?", "Đây có phải Spring không?".
7. Để ở chế độ **Only me** nếu tài liệu nền là nội dung khóa học — chia sẻ GPT là chia sẻ luôn file nền.

## Cách 3 — Claude Project

1. Claude → **Projects** → **Create project**.
2. **Project instructions:** dán `KT07-chart-analyst-instructions.md`.
3. **Project knowledge:** tải lên `KT07-Phuong-phap-tong-hop.md`.
4. Mở chat mới trong project, gửi ảnh chart.

## Cách 4 — Claude Skill

Skill khác Gem/Project ở chỗ **Claude tự gọi skill ra** khi câu bạn gõ khớp với phần `description`, không cần mở một trợ lý riêng.

1. Kiểm tra thư mục có đúng cấu trúc:
   ```
   kt07-chart-analyst/
   ├── SKILL.md
   └── references/
       └── KT07-Phuong-phap-tong-hop.md
   ```
2. Nếu bạn sửa tài liệu chính, **copy lại** bản mới vào `references/`.
3. Nén **cả thư mục** `kt07-chart-analyst` thành file `.zip`.
4. Claude → **Settings** → mục **Skills** (trong phần tùy chỉnh/khả năng) → **Upload skill** → chọn file zip.
5. Chạy thử: gửi ảnh chart kèm câu "phân tích chart này theo KT07". Nếu skill không tự chạy, gõ thẳng `/kt07-chart-analyst` hoặc sửa `description` cho khớp với cách bạn hay nói.

---

## Cách dùng hiệu quả

**Ảnh nên chụp thế nào:**
- Chụp **cả trục giá và trục thời gian** để trợ lý đọc được mức giá, ngày.
- Nên có sẵn: cột **volume + SMA20** của volume; **Volume Profile** (VPFR hoặc VPVR, Value Area 70%, Rows 100).
- Gửi **khung lớn trước** (W hoặc D nhiều năm), rồi mới đến khung nhỏ (D gần, M30, footprint) — đúng thứ tự của phương pháp.
- Nếu có footprint, chụp rõ các con số hai bên nến.

**Khi trợ lý yêu cầu bổ sung:** nó sẽ ghi rõ, ví dụ *"Thêm VPFR neo từ đáy ngày 15/03 đến hiện tại, VA 70%, Rows 100, khung D"*. Bổ sung đúng yêu cầu rồi gửi lại ảnh. Nếu bạn không có công cụ (ví dụ footprint), cứ nói — trợ lý sẽ phân tích với mức tin cậy thấp hơn.

**Soát lại kết quả — bắt buộc:**
1. **Mục 0** liệt kê mọi con số trợ lý đọc từ ảnh. Đối chiếu với chart gốc: mô hình AI có thể đọc nhầm giá, volume, ngày tháng.
2. Mỗi sự kiện Wyckoff phải có bằng chứng volume. Chỗ nào ghi "chưa đủ xác nhận" thì đừng tự coi là đã xác nhận.
3. Hỏi ngược lại trợ lý bằng các câu phản biện nó đưa ra ở mục 10, hoặc tự viết nhận định của mình rồi bảo nó phản biện.

**Dữ liệu:** đừng chụp kèm số tài khoản, danh mục, số dư hay thông tin đăng nhập. Chỉ gửi phần biểu đồ.

---

## Ví dụ một lượt hội thoại

**Bạn:** *(gửi ảnh chart khung D, 6 tháng, chỉ có nến và cột volume)* Mã này đang ở pha nào?

**Trợ lý (rút gọn):**
> **0. Tôi đọc được gì:** khung D, khoảng 03/2026 → 09/2026, ~125 nến; có cột volume, chưa có SMA20 và Volume Profile. Đáy thấp nhất ~20.2 (ước lượng); nến volume lớn nhất ở cuối tháng 3.
>
> **1. Dữ liệu còn thiếu:**
> 1. Chart khung W, 3–5 năm gần nhất — để biết đây là tích lũy sau cú giảm dài hay chỉ là nhịp nghỉ.
> 2. VPFR neo từ nến volume lớn cuối tháng 3 đến hiện tại, VA 70%, Rows 100, khung D — để xem volume dồn nửa trên hay nửa dưới vùng đi ngang.
> 3. SMA20 của volume trên khung D — để đánh giá nhịp test gần nhất có cạn cung không.
>
> Chưa đủ dữ liệu để kết luận pha. Bạn bổ sung giúp 2 ảnh đầu, tôi sẽ phân tích tiếp.
>
> *Đây là phân tích theo phương pháp để bạn tự kiểm chứng, không phải khuyến nghị đầu tư.*

---

## Điều chỉnh cho crypto

- Thị trường giao dịch 24/7, không có phiên ATC hay biên độ trần/sàn.
- Volume khác nhau giữa các sàn → dùng chart của một sàn thanh khoản lớn (hoặc volume tổng hợp) và nói rõ sàn khi gửi.
- "Ngày" tính theo UTC trên đa số nền tảng; D-POC theo ngày UTC.
- Khung W/D vẫn là bối cảnh; footprint/CVD lấy từ nền tảng có dữ liệu giao dịch chủ động của sàn đó.

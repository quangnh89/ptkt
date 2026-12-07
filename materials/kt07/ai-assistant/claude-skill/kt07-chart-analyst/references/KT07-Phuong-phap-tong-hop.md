# KT07 — GIAO DỊCH THEO DÒNG TIỀN THÔNG MINH
## Tài liệu tổng hợp toàn bộ phương pháp (Multi-Dimensional Volume Trading)

> **Khóa học gốc:** KT07 — QMV · Giảng viên: Đức Lê · 8 buổi (09–31/07/2026) + 1 buổi hỏi đáp (06/08/2026).
> **Tài liệu này là gì:** bản hệ thống hóa lại toàn bộ phương pháp của khóa học thành một khung lý thuyết, một quy trình vận hành và các checklist tra cứu. Nó **không thay thế** video bài giảng; hãy dùng nó như sổ tay và mục lục để ôn tập.
> **Không phải khuyến nghị đầu tư.** Mọi ví dụ mã cổ phiếu chỉ minh họa cách đọc biểu đồ tại thời điểm khóa học diễn ra.

---

### Cách đọc tài liệu

- **Người mới học xong khóa:** đọc [Chương 1 — Sơ đồ tư duy](#c1) trước để có bức tranh tổng quan, rồi đọc tuần tự Chương 2 → 9.
- **Người cần tra nhanh khi đang phân tích một mã:** đi thẳng tới [Chương 10 — Quy trình vận hành tổng hợp](#c10) và [Chương 11 — Sai lầm & nguyên tắc vàng](#c11).
- **Tự ôn tập:** dùng file `KT07-On-tap-Hoi-Dap.xlsx` đi kèm.
- **Dùng AI hỗ trợ phân tích chart:** xem [Chương 12](#c12) và thư mục `ai-assistant/`.

**Ký hiệu nguồn** ghi trong ngoặc sau mỗi ý:

| Ký hiệu | Nghĩa |
|---|---|
| **B1 … B8** | Buổi học 1–8 (bài giảng + slide của buổi đó) |
| **Slide Bx** | Chỉ có trên slide của buổi x |
| **Q&A** | Buổi hỏi đáp bổ sung ngày 06/08/2026 |
| **DC dd/mm** | Trả lời của giảng viên trên kênh thảo luận của lớp (Discord), ngày dd/mm/2026 |
| *(Ghi chú tổng hợp)* | Diễn giải thêm của người tổng hợp để nối các ý — không phải lời giảng viên |

---

## MỤC LỤC

- [Chương 0 — Giới thiệu & bản đồ hệ thống](#c0)
- [Chương 1 — Sơ đồ tư duy: luồng kiến thức từ đầu đến cuối](#c1)
- [Chương 2 — Nền tảng tư duy: nhìn thị trường như Composite Operator](#c2)
- [Chương 3 — Volume Profile: bản đồ không gian giá trị](#c3)
- [Chương 4 — Wyckoff: giải phẫu Trading Range](#c4)
- [Chương 5 — VSA/VPA: đọc từng dấu vết khối lượng](#c5)
- [Chương 6 — Order Flow: Footprint, Delta, Cumulative Delta](#c6)
- [Chương 7 — Hệ thống tích hợp: thiết kế điểm Khai hỏa](#c7)
- [Chương 8 — Quản lý vị thế & Trading hạ giá vốn](#c8)
- [Chương 9 — Quản trị danh mục chuẩn quỹ](#c9)
- [Chương 10 — Quy trình vận hành tổng hợp (master workflow)](#c10)
- [Chương 11 — Sai lầm thường gặp & nguyên tắc vàng](#c11)
- [Chương 12 — Dùng trợ lý AI để phân tích chart theo KT07](#c12)
- [Phụ lục A — Thuật ngữ](#pa) · [B — Case study theo mã](#pb) · [C — Câu hỏi ôn tập](#pc) · [D — Công cụ & cài đặt](#pd) · [E — Điểm không thống nhất giữa các nguồn](#pe) · [F — Tài liệu tham khảo](#pf)

---

<a id="c0"></a>
## Chương 0 — Giới thiệu & bản đồ hệ thống

### 0.1 Khóa học giải quyết vấn đề gì

Các hệ thống giao dịch cơ học theo xu hướng (như hệ thống của Richard Dennis — "The Turtles", hay Ichimoku đã học ở KT06) có một điểm yếu về tâm lý: **tín hiệu đến thì vào lệnh mà không hiểu vì sao**. Hệ quả là người giao dịch khó chịu nổi chuỗi cắt lỗ liên tiếp, dễ bị rũ bỏ ở vùng đi ngang, và thường "ăn non" — bán sớm trước khi con sóng thực sự kết thúc (B1).

KT07 trả lời ba câu hỏi mà hệ thống theo xu hướng không trả lời được (brochure KT07, B1):

1. **Vì sao** giá tăng/giảm — ai đang mua, ai đang bán, và họ đang làm gì?
2. **Làm sao biết** một cú phá vỡ (breakout) là thật hay giả?
3. **Làm sao** không bị quét stop-loss trước khi giá chạy, và dám giữ lệnh đến cuối sóng?

> **Khác biệt cốt lõi:** Ichimoku cho ta **thấy** giá tăng hay giảm. KT07 cho ta **nguyên nhân** vì sao nó tăng, vì sao nó giảm (DC 04/08).

### 0.2 Triết lý xuyên suốt

| Nguyên tắc | Ý nghĩa |
|---|---|
| **Không đoán mò — phải nhìn thấy** | Chỉ hành động khi dấu chân dòng tiền đã hiện trên biểu đồ. "Nếu có lực gom, em phải nhìn thấy nó. Nếu không nhìn thấy nghĩa là chưa có" (B6, DC 13/07) |
| **Giao dịch bằng MẮT, không bằng TAI** | Tin tức là "màn khói"; volume và spread mới là sự thật (Slide B1) |
| **Bối cảnh trước, chi tiết sau** | Luôn đi từ khung lớn xuống khung nhỏ: Volume Profile → Wyckoff → VSA/VPA → Footprint. Đảo ngược thứ tự là "con đường chết" (B5) |
| **Chờ xác nhận** | Không bắt đáy Spring, không mua đuổi breakout; mua ở nhịp Test/Backup có volume cạn (B3, B4, B6) |
| **Tư duy xác suất** | Không ai biết chắc; luôn có kịch bản A/B; chỉ vào khi xác suất nghiêng hẳn về mình (B3, DC 23/08) |
| **Sống sót trước, lợi nhuận sau** | Rủi ro 1–2%/lệnh, không all-in, không bình quân giá xuống, luôn có stop-loss (B7, B8) |
| **Kiên nhẫn là lợi thế cạnh tranh** | Tích lũy mất nhiều tháng/năm; "80% thời gian thị trường đi ngang" (Slide B3, Q&A) |

### 0.3 Lộ trình 4 giai đoạn của khóa học

| Giai đoạn | Buổi | Chủ đề |
|---|---|---|
| **1. Thấu thị — Cơ chế đấu thầu & thế giới Smart Money** | B1–B2 | Cơ chế khớp lệnh, Composite Man, Volume Profile |
| **2. Giải mã đại cục — Chiến lược phạm vi Wyckoff** | B3–B4 | Trading Range (tích lũy/phân phối), VSA/VPA |
| **3. Đột kích vi mô — Kính hiển vi Footprint** | B5–B6 | Order Flow, Footprint, hấp thụ, thiết kế điểm khai hỏa |
| **4. Thống lĩnh — Đồng bộ vận hành & quy trình quỹ** | B7–B8 | Delta tích lũy, trading hạ giá vốn, quản trị danh mục |

### 0.4 Bốn lớp "zoom" và hai lớp vận hành

Bốn công cụ phân tích không mâu thuẫn mà bổ trợ nhau như các lớp của một củ hành, đi từ tổng quan đến vi mô (B1, B2, B5):

```
LỚP 1  VOLUME PROFILE  — "Tổ chức đang chơi ở ĐÂU?"            (cả chu kỳ, nhiều năm)
  └─ LỚP 2  WYCKOFF    — "Họ đang LÀM GÌ? Tích lũy hay phân phối?"  (một trading range)
       └─ LỚP 3  VSA/VPA  — "Động tác từng phiên ra sao?"           (vài cây nến)
            └─ LỚP 4  FOOTPRINT — "Nhịp tim BÊN TRONG một cây nến?"  (từng mức giá)

        ↓ kết quả phân tích đi vào hai lớp vận hành ↓

QUẢN LÝ VỊ THẾ     — Core/Trading, giải ngân 3 đợt, trailing stop, trading hạ giá vốn
QUẢN TRỊ DANH MỤC  — Top-down, beta/alpha, drawdown, rebalance, nhật ký, kỷ luật
```

Một câu tóm gọn của giảng viên (Slide B6): **Wyckoff = Bản đồ · Composite Profile = Tọa độ · Order Flow = Cò súng.**

---

<a id="c1"></a>
## Chương 1 — Sơ đồ tư duy: luồng kiến thức từ đầu đến cuối

### 1.1 Sơ đồ tư duy toàn khóa (Mermaid)

> Sơ đồ hiển thị được trên GitHub, VS Code (có extension Markdown Preview Mermaid), Obsidian, Notion… Nếu trình xem của bạn không vẽ được, xem bản cây chữ ở mục 1.2.

```mermaid
mindmap
  root((KT07 Dòng tiền thông minh))
    Tư duy CO
      Thị trường không ngẫu nhiên
      Composite Operator mua sỉ bán lẻ
      Khớp lệnh - Thanh khoản - Giá
      Lệnh chủ động và thụ động
      Strong hand và Weak hand
      Tin tức là màn khói
      Chiết khấu 6 đến 9 tháng
      Chu kỳ 4 pha
    Volume Profile
      POC VA VAH VAL
      HVN và LVN
      Naked POC
      Hình dạng D P b kép
      Quy tắc 80 phần trăm
      Breakout và Retest
      Composite Profile và Anchor
      Dịch chuyển giá trị D-POC
    Wyckoff
      Ba quy luật
      Pha A dừng xu hướng
      Pha B xây nguyên nhân
      Pha C Spring và Test
      Pha D JAC và BUEC
      Pha E xu hướng
      Phân phối và UTAD
      Break the Ice
      Tái tích lũy hay phân phối
    VSA VPA
      Volume tương đối
      Xác nhận và Bất thường
      Nỗ lực và Kết quả
      Stopping Volume và Climax
      Cạn cung và Cạn cầu
      Nhịp Test và nến Kill
      Micro Macro Global
    Order Flow
      Footprint Bid trái Ask phải
      Đọc chéo và Imbalance
      Delta và COT
      Tường Limit và Cạn kiệt
      Stacked Imbalance
      Trapped Traders
      Unfinished Business
      Cumulative Delta phân kỳ
    Khai hỏa
      Bối cảnh vĩ mô
      Quét thanh khoản
      Xác nhận vi mô
      Stop-loss theo cấu trúc
      Nếu thì
    Quản lý vị thế
      Core và Trading
      Không bình quân giá xuống
      Trading hạ giá vốn
      Chỉ Core ở vùng nền
    Danh mục chuẩn quỹ
      Top-down 5 bước
      Rủi ro 1 đến 2 phần trăm
      Giải ngân 3 đợt
      Trailing stop
      Beta Alpha Drawdown
      Rebalance
    Kỷ luật
      10 nhiệm vụ Hank Pruden
      Nhật ký giao dịch
      Pre In Post market
      22 phiên luyện tập
```

### 1.2 Cây kiến thức dạng chữ

```
KT07 — GIAO DỊCH THEO DÒNG TIỀN THÔNG MINH
│
├── I. TƯ DUY (vì sao phải học thứ này)                                   → Chương 2
│   ├── Thị trường cổ phiếu KHÔNG ngẫu nhiên — có Composite Operator (CO) chi phối
│   ├── Giá = kết quả của khớp lệnh; thanh khoản = nhiên liệu; chỉ báo = đi sau
│   ├── Lệnh Market (chủ động) làm giá chạy; lệnh Limit (thụ động) hấp thụ
│   ├── Cổ phiếu chuyển Weak hand → Strong hand mới tăng bền
│   ├── Tin tức: hỏi "ai được lợi?", không hỏi "tốt hay xấu?"
│   └── Chu kỳ 4 pha: Tích lũy → Markup → Phân phối → Markdown (+ pha "ngủ đông")
│
├── II. BẢN ĐỒ — VOLUME PROFILE (tổ chức chơi ở đâu)                      → Chương 3
│   ├── POC · VA (70–80%) · VAH · VAL · HVN · LVN · nPOC
│   ├── Hình dạng: D (cân bằng) · P · b · phân phối kép
│   ├── Chiến lược: Quy tắc 80% (reversion) · Breakout & Retest
│   ├── Composite Profile + điểm neo → giá vốn tổ chức
│   └── Dịch chuyển VA/D-POC → xác nhận xu hướng / lộ bẫy "giá chạy, giá trị ở lại"
│
├── III. KỊCH BẢN — WYCKOFF (họ đang làm gì)                               → Chương 4
│   ├── 3 quy luật: Cung–Cầu · Nhân–Quả · Nỗ lực–Kết quả
│   ├── Tích lũy: A (PS, SC, AR, ST) → B (UA, ST) → C (Spring, Test) → D (SOS/JAC, LPS, BUEC) → E
│   ├── Phân phối: PSY, BC, AR, ST → UT → UTAD → SOW, LPSY, Break the Ice → Markdown
│   ├── 2 lần CHoCH: xu hướng → đi ngang; đi ngang → xu hướng mới
│   └── Bài toán khó nhất: TÁI TÍCH LŨY hay PHÂN PHỐI?
│
├── IV. KÍNH LÚP — VSA/VPA (động tác từng phiên)                            → Chương 5
│   ├── Volume luôn TƯƠNG ĐỐI (so với 5–20 nến bên trái, SMA20)
│   ├── Xác nhận (nỗ lực = kết quả) vs Bất thường (nỗ lực ≠ kết quả)
│   ├── Nghịch lý: SOS nằm trong nến giảm, SOW nằm trong nến tăng
│   ├── Stopping Volume · Climax · Cạn cung · Cạn cầu
│   └── Nhịp Test: vol nhỏ + nến "kill" đỉnh cục bộ mới là xác nhận
│
├── V. KÍNH HIỂN VI — ORDER FLOW (nhịp tim trong nến)                       → Chương 6
│   ├── Footprint: trái = bán chủ động (Bid), phải = mua chủ động (Ask)
│   ├── Delta · COT · Imbalance (≥300%) · Stacked Imbalance (≥3 mức)
│   ├── Giá dừng vì CẠN KIỆT hay vì TƯỜNG LIMIT? → hành động khác hẳn
│   ├── Trapped Traders · Absorption · Unfinished Business
│   └── Cumulative Delta: phân kỳ tại ranh giới vĩ mô = radar hấp thụ
│
├── VI. KHAI HỎA — HỆ THỐNG TÍCH HỢP                                        → Chương 7
│   └── Bối cảnh (Wyckoff + Composite Profile) → Quét thanh khoản (Spring/Test) → Xác nhận vi mô (Order Flow)
│
├── VII. QUẢN LÝ VỊ THẾ                                                      → Chương 8
│   ├── Core (≈70%, chỉ ở vùng nền) + Trading (≈30%, linh hoạt, có SL cứng)
│   ├── Trading hạ giá vốn ≠ Rebalancing
│   └── Tuyệt đối không bình quân giá xuống
│
├── VIII. DANH MỤC CHUẨN QUỸ                                                  → Chương 9
│   ├── Top-down: Thị trường → Ngành → Cổ phiếu → Watchlist → POE
│   ├── 1–2% rủi ro/lệnh · ≤10% NAV/mã · giải ngân 3 đợt · trailing stop
│   └── Beta/Alpha · Drawdown · Rebalance · Review/Audit
│
└── IX. KỶ LUẬT & VẬN HÀNH                                                    → Chương 9–10
    ├── 10 nhiệm vụ Hank Pruden · 4 vai: Rình rập → Hành động → Chốt lãi → Hủy bỏ
    ├── Nhật ký giao dịch kỹ thuật + tâm lý
    └── Workflow Pre / In / Post market · 22 phiên để thành phản xạ
```

### 1.3 Luồng học tuần tự — mỗi chặng trả lời một câu hỏi

| # | Chặng | Câu hỏi chặng này trả lời | Phải nắm được trước khi sang chặng sau |
|---|---|---|---|
| 1 | **Tư duy CO** | Ai làm giá di chuyển, và họ kiếm tiền bằng cách nào? | Giải thích được vì sao volume đột biến ở đáy hoảng loạn là dấu chân tổ chức; vì sao tin tốt ở đỉnh thường là lúc phân phối |
| 2 | **Bản đồ (Volume Profile)** | Tổ chức đã đổ tiền ở mức giá nào? Đâu là tường bê tông, đâu là khoảng trống? | Tự vẽ được VPFR cho một nhịp sóng, chỉ ra POC/VA/HVN/LVN và đọc được hình dạng D/P/b |
| 3 | **Kịch bản (Wyckoff)** | Vùng đi ngang này là tích lũy hay phân phối? Đang ở pha nào? | Đánh dấu được SC–AR–ST và ranh giới range; nêu được 2 lần CHoCH; biết vì sao không mua ở pha A–B |
| 4 | **Kính lúp (VSA/VPA)** | Cây nến/cụm nến này là xác nhận hay bất thường? | Phân loại được 4 ô của ma trận nỗ lực–kết quả; nhận ra nhịp Test đạt chuẩn |
| 5 | **Kính hiển vi (Footprint/Delta)** | Bên trong nến, phe nào chủ động, có tường Limit không? | Đọc được trái/phải, delta, COT; phân biệt cạn kiệt với tường chặn |
| 6 | **Khai hỏa (tích hợp)** | Có đủ 3 điều kiện để bấm nút chưa? | Chạy được quy trình 3 bước; đặt stop-loss theo cấu trúc |
| 7 | **Quản lý vị thế** | Phần vốn nào giữ lâu, phần nào lướt? Khi nào gia tăng? | Chia Core/Trading; chỉ gia tăng khi đang lãi |
| 8 | **Danh mục chuẩn quỹ** | Toàn bộ tài khoản đang chịu rủi ro bao nhiêu? | Tính được quy mô vị thế; lập watchlist theo top-down |
| 9 | **Kỷ luật & nhật ký** | Mình có làm đúng những gì đã định không? | Ghi nhật ký đủ trường; chạy workflow 22 phiên liên tiếp |

### 1.4 Câu hỏi nào — công cụ nào trả lời

| Bạn đang muốn biết | Công cụ | Khung thời gian thường dùng |
|---|---|---|
| Thị trường chung đang ở pha nào? | Wyckoff trên VN-Index / VN30F1M | W, D |
| Ngành nào mạnh hơn thị trường? | Blackbox (so sánh ngành, beta) | D, W |
| Tổ chức đã đổ tiền ở đâu, giá vốn của họ ở đâu? | **Volume Profile / Composite Profile** | W, D (nhiều tháng–năm) |
| Vùng đi ngang là tích lũy hay phân phối? Đang ở pha nào? | **Wyckoff** + hình dạng Volume Profile + VSA | D, W |
| Cây nến vừa rồi là thật hay bẫy? | **VSA/VPA** | D (cuối cùng mới M30) |
| Có tường Limit không? Phe nào đã cạn? | **Footprint, Delta, COT** | D, M30, M15 |
| Lực bán có đang yếu đi dù giá làm đáy mới? | **Cumulative Delta** (phân kỳ) | D, W |
| Mua bao nhiêu, cắt lỗ ở đâu? | Quản trị vốn (1–2%, 10% NAV, 3 đợt) | — |

### 1.5 Mười câu cần thuộc lòng

1. Giá là **kết quả**; khớp lệnh và thanh khoản là **nguyên nhân**.
2. Tin tức đánh vào tâm lý ai, và **ai được lợi** từ hành động của đám đông?
3. **Volume là máy phát hiện nói dối** — giá làm giả được, khối lượng khó làm giả.
4. Tổ chức không bảo vệ một đường kẻ; họ bảo vệ **mức giá vốn** của họ (HVN, POC).
5. **Không chặn tàu ở LVN.**
6. **Nén càng chặt, bung càng mạnh** (Nhân–Quả).
7. **Không bắt đáy Spring, không mua đuổi breakout** — chờ Test/Backup với volume cạn.
8. **Sức mạnh nằm trong nến giảm, điểm yếu nằm trong nến tăng.**
9. Giá dừng lại vì **đối thủ kiệt sức** hay vì **đối thủ dựng tường**? Hai thứ đó đòi hai hành động khác nhau.
10. **Chỉ nhồi lệnh khi đang lãi. Không bao giờ bình quân giá xuống.**

---

<a id="c2"></a>
## Chương 2 — Nền tảng tư duy: nhìn thị trường như Composite Operator

> Nguồn chính: B1 và slide B1. Buổi 1 dành riêng cho tư duy vì nếu không hiểu *vì sao* công cụ hoạt động, người học sẽ bỏ cuộc khi gặp tín hiệu sai (B1).

### 2.1 Vì sao tư duy phải đi trước công cụ

- **Vụ cá cược "The Turtles":** Richard Dennis cho rằng có thể dạy người bình thường thành trader giỏi; William Eckhardt cho rằng không. Hệ thống Turtles (theo xu hướng, cơ học) chứng minh là dạy được — nhưng vấn đề còn lại là **tâm lý thực thi**: vào lệnh "mù" theo tín hiệu thì dù backtest tốt đến đâu, người ta vẫn khó chịu nổi chuỗi cắt lỗ (Slide B1, B1).
- KT06 đã cải tiến bằng Ichimoku; KT07 đi tiếp một bước: **nhìn thấy "nước đi" của dòng tiền lớn**, hiểu ý nghĩa từng biến động giá → vào đúng lúc, giảm tỷ lệ thua, và giữ được lệnh đến cuối sóng (B1).
- Nếu không đóng vai Composite Man, **bạn mặc định là nạn nhân**: phân tích bằng tâm lý nhỏ lẻ thì luôn bị tin tức và đường giá đánh lừa (Slide B1).

### 2.2 Thị trường có ngẫu nhiên không?

- Thuyết "bước đi ngẫu nhiên" có thể gần đúng với thị trường cực lớn như các cặp tiền chính, nhưng **không đúng với từng cổ phiếu riêng lẻ** (B1).
- Manh mối đầu tiên: nếu thị trường ngẫu nhiên, vì sao phần lớn nhà đầu tư nhỏ lẻ thua cho một số ít tổ chức? (Slide B1).
- "Tay to" có đủ nguồn lực để điều khiển giá một cách tinh vi (gom hết hàng nổi, phối hợp với tin tức), không chỉ kiểu thô thiển như làm giá hay tài khoản ảo (B1).

### 2.3 Ba thành phần cốt lõi của thị trường

| Thành phần | Vai trò | Hệ quả |
|---|---|---|
| **Khớp lệnh** | Động cơ vận hành | Hiểu quá trình khớp lệnh thì không cần phụ thuộc chỉ báo |
| **Thanh khoản** | Nhiên liệu của mọi chuyển động giá | Giá chủ động di chuyển để "ăn" các vùng có nhiều lệnh chờ |
| **Giá** | Kết quả cuối cùng của khớp lệnh | Chỉ báo (MA, RSI, MACD…) tính từ giá nên **luôn đi sau**, yếu ở thị trường đi ngang |

> "Thị trường không chạy bằng toán học — nó chạy bằng lệnh mua và bán thực sự" (Slide B1).

### 2.4 Lệnh chủ động và lệnh thụ động

| | Lệnh Limit (giới hạn) | Lệnh Market (thị trường) |
|---|---|---|
| Lực lượng | **Thụ động** — chờ ở một mức giá cố định | **Chủ động** — khớp ngay với giá tốt nhất đang có |
| Tâm lý | Kiên nhẫn | Sốt ruột, muốn vào/ra ngay |
| Tác động lên giá | Tạo "bức tường phòng thủ"; **hấp thụ** lệnh đối diện mà không làm giá chạy | **Quét** các lệnh Limit đang chờ — đây là thứ làm giá chạy |
| Ai hay dùng | Tổ chức dùng Limit khổng lồ để gom/xả | Đám đông hoảng loạn; tổ chức cũng dùng khi muốn chủ động "dồn" giá |

- **Giá chỉ di chuyển khi phe chủ động quét hết lệnh của phe thụ động** ở mức giá đó. Không có bên chủ động thì giá đứng yên (B1).
- Ví dụ: giá khớp 72,30 thay vì 72,40 → có người **bán chủ động**, chấp nhận bán ở giá thấp hơn mức đang chào (B1).
- **Giá di chuyển để tìm thanh khoản:** CO muốn mua lượng lớn ở vùng A, mua hết hàng ở A thì buộc phải nâng giá lên vùng B (nơi còn người bán) để mua tiếp → giá tăng. Chiều bán ngược lại (B5).
- Câu hỏi tư duy: *khi tin xấu ra, đám đông ấn nút Market Sell — ai đang hứng trọn bằng lệnh mua Limit khổng lồ?* (Slide B1).

### 2.5 Composite Operator (CO) — "bàn tay vô hình"

- **Composite Man / Composite Operator** là khái niệm của Richard Wyckoff: hãy coi mọi biến động do **một người duy nhất** tạo ra, và bạn có thể đọc được kế hoạch của người đó (B1, Slide B1).
- **CO truyền thống** (Wyckoff, thập niên 1930): tổng hợp các quỹ, ngân hàng lớn — hành động có chủ đích.
- **CO hiện đại ("CO 4.0")**: các siêu máy tính chạy thuật toán "gom hàng" tự động — không cảm xúc, chẻ nhỏ lệnh để che giấu. Nhưng **bản chất không đổi**: vẫn vận hành theo cung–cầu và khai thác tâm lý bầy đàn, nên **vẫn để lại dấu vết** trên volume và spread (Slide B1).
- Vì sao thuật toán không xóa được dấu vết: CO vẫn cần **đối tác là nhà đầu tư nhỏ lẻ**. Nếu quét sạch tất cả, nhỏ lẻ bỏ chạy và CO mất người để giao dịch. Nên thuật toán vẫn phải tạo ra các nhịp, các vùng giá tác động lên tâm lý (B1).
- **Tư duy "cửa hàng bán buôn":** mua **sỉ** khi đám đông hoảng loạn (tích lũy), bán **lẻ** khi đám đông hưng phấn (phân phối) — vòng lặp vĩnh cửu (B1, Slide B1).
- **CO lên kế hoạch theo năm**, dựa trên chu kỳ doanh nghiệp và vĩ mô; họ nắm giữ xuyên qua các nhịp điều chỉnh (ví dụ ACB vượt qua cả khủng hoảng 2015). Nhỏ lẻ nhìn từng cây nến, CO chạy chiến dịch theo năm tháng (B1).

#### Cơ chế "Hành động & Kiểm tra" (Action & Test)

CO không bao giờ giao dịch mù quáng (Slide B1):
- **Hành động (Action):** đẩy giá hoặc tung tin để tạo xu hướng, kích hoạt phản ứng của đám đông và tạo thanh khoản.
- **Kiểm tra (Test):** đo mức "hưởng ứng" của đám đông — còn lực đối nghịch nào đang chờ không.
- Mục đích: đảm bảo không còn lực đối lập lớn cản đường **trước khi tung toàn lực**. Nếu còn nguồn cung lớn treo lơ lửng, CO phải tốn rất nhiều tiền hấp thụ — nên phải Test trước. Đây là gốc rễ của mọi nhịp "Test" trong Wyckoff và VSA.

#### Các "vở kịch cực đại" (Climax events)

| Vở kịch | Diễn biến | CO làm gì |
|---|---|---|
| **Cao trào bán (Selling Climax)** | Nỗi sợ đạt đỉnh, khối lượng bùng nổ, đám đông cắt lỗ đúng đáy | Gom hàng rẻ nhất |
| **Cao trào mua (Buying Climax)** | Lòng tham đạt đỉnh, tin cực tốt tràn ngập, đám đông mua đuổi đúng đỉnh | Xả hàng |
| **Vở kịch phân phối** | CO tung tin lạc quan, tự đẩy giá lên đỉnh mới (Action) → kích FOMO → khi đám đông mua giá cao, CO xả toàn bộ lấy tiền mặt | Phân phối |

(Slide B1)

### 2.6 Strong hand và Weak hand — chất lượng dòng tiền

- **Hiểu lầm:** "Có người mua thì có người bán, nên giao dịch là trung tính." Đúng về số học, sai về bản chất (B1).
- Điều quan trọng là **cổ phiếu đang chuyển từ tay ai sang tay ai**:
  - **Weak hand → Strong hand** (ở vùng giá thấp) → cổ phiếu "cô đặc", nguồn cung trôi nổi giảm → chỉ cần lực cầu nhỏ giá cũng tăng mạnh.
  - **Strong hand → Weak hand** (ở vùng giá cao) → tiền đề cho giảm mạnh (B1, B2).
- "10 triệu cổ phiếu từ tay nhỏ lẻ sang tay tổ chức = đảo chiều xu hướng. Khối lượng bằng nhau về con số, nhưng **ai nắm giữ** mới quyết định hướng đi" (Slide B1).
- Một vùng đi ngang **không phải lúc nào cũng là tích lũy**: nếu chỉ là nhỏ lẻ bán qua lại cho nhau thì đó là tái phân phối. Tích lũy thực sự là Strong hand mua vào và **khóa lại, không bán ra** (B2).

### 2.7 Tin tức là "màn khói"

- Tin đến tay nhà đầu tư nhỏ lẻ là **khâu cuối cùng**; nhiều người đã biết trước và định vị sẵn (B1).
- Smart Money cần **tin sốc** vì chỉ tin sốc mới tạo ra lượng lệnh hoảng loạn đủ lớn để khớp với khối lượng khổng lồ của họ (Slide B1):
  - **Tin cực xấu** → sợ hãi → đám đông bán tháo → thanh khoản để CO **gom hàng** giá rẻ.
  - **Tin cực tốt** → tham lam → đám đông tranh mua → thanh khoản để CO **xả hàng** giá đắt.
- **Đổi câu hỏi:** không hỏi "tin này tốt hay xấu?", mà hỏi **"tin này đánh vào tâm lý ai, khiến đám đông làm gì, và ai hưởng lợi?"** (B1).
- **Quy tắc vàng:** đừng giao dịch bằng TAI; hãy giao dịch bằng MẮT — nhìn volume và spread (Slide B1).
- Nghịch lý: TV giảm giá 50% thì xếp hàng mua, cổ phiếu giảm 50% thì bỏ chạy — "hàng giảm giá 50% nhưng không ai mua" (B1, Slide B1).

### 2.8 Cơ chế chiết khấu — thị trường đi trước kinh tế 6–9 tháng

- Thị trường chứng khoán tạo đáy và phục hồi **trước** nền kinh tế thực khoảng 6–9 tháng; và tạo đỉnh, đi ngang phân phối khi kinh tế đang nóng nhất, tin tốt nhất (B1, Slide B1).
- Hệ quả:
  - **Đáy cổ phiếu thường xuất hiện lúc tin tức tồi tệ nhất** — giá đã chiết khấu xong rủi ro.
  - Chờ báo cáo kinh tế tốt mới mua = mua ở đỉnh, cung cấp thanh khoản cho tổ chức chốt lời.
  - "Khi chuyên gia trên TV tuyên bố suy thoái đã kết thúc — giá cổ phiếu đang ở giai đoạn nào?" → thường là đang tạo đỉnh/phân phối (Slide B1).
- **Báo đài phản ánh quá khứ; biểu đồ phản ánh tương lai.** Chỉ hành động dựa trên chu kỳ giá và khối lượng (Slide B1).

### 2.9 Chu kỳ thị trường 4 (5) pha

| Pha | Diễn biến | CO làm gì |
|---|---|---|
| 1. **Tích lũy** (Accumulation) | Giá ngừng giảm, đi ngang ở đáy | Hấp thụ lượng bán, gom hàng |
| 2. **Đẩy giá** (Markup) | Giá tăng mạnh, ít nhịp hồi | Đẩy giá khi hàng lỏng đã được hấp thụ hết |
| 3. **Phân phối** (Distribution) | Giá đi ngang ở đỉnh | Chốt lời, hấp thụ lực mua của đám đông |
| 4. **Đạp giá** (Markdown) | Giá giảm mạnh | Lực mua cạn, CO tiếp tục bán |
| 5. *"Ngủ đông / chết hẳn"* | Không phải cổ phiếu nào cũng quay lại pha 1 | — (lời cảnh tỉnh cho người thích bắt đáy mù quáng) |

(B1, B3)

- Vùng tích lũy và phân phối là nơi quan trọng nhất vì đó là lúc xu hướng chuẩn bị đổi chiều; trong xu hướng mạnh chỉ có các nhịp điều chỉnh ngắn (B3).
- **Thách thức lớn nhất:** phân biệt vùng đi ngang giữa xu hướng tăng là **tái tích lũy** (để tăng tiếp) hay **phân phối** (để giảm). Sai là hoặc bán non, hoặc ôm hàng đang bị xả (B1). Quy tắc vàng đầu tiên (Slide B1):
  - **Giá giảm + volume cạn = tái tích lũy** (nguồn cung cạn, không ai muốn bán rẻ nữa).
  - **Giá giảm + volume nổ lớn = phân phối** (Smart Money đang bán quyết liệt).
  - Tiêu chí đầy đủ ở [mục 4.11](#c4-13).

### 2.10 Sai lầm tâm lý và hiểu lầm phổ biến

**Sai lầm của nhà đầu tư nhỏ lẻ (B1):**
1. Mua theo tin tốt khi giá đã ở đỉnh — đúng lúc CO đang phân phối.
2. Không hiểu chu kỳ → luôn trễ: thị trường tăng rồi mới mua, bắt đầu giảm mới bán.
3. Nhìn quá ngắn hạn: soi từng cây nến thay vì nhìn chiến dịch nhiều năm của CO (ACB tích lũy 3 năm rồi tăng một con sóng rất dài).
4. "Ăn non": mua được giá tốt nhưng bán khi mới lãi 20–30%.
5. Bắt dao rơi; FOMO.

**Hai hiểu lầm lớn (B1, Slide B1):**

| Hiểu lầm | Sự thật |
|---|---|
| Thuật toán (hộp đen) làm các phương pháp cũ hết tác dụng | Hộp đen vẫn chạy bằng cung–cầu và phải tác động lên tâm lý con người; dấu vết vẫn hiện qua volume và spread |
| Tin tốt thì mua, tin xấu thì bán; mua khi thị trường nóng, ngập tin tốt là an toàn | Đổi góc nhìn: "Nếu tôi là CO, tôi tung tin này ra để xả hàng!" — tin tốt nhất thường xuất hiện ở đỉnh phân phối |

> **Khối lượng luôn nói lên sự thật** về việc có "bàn tay lớn" đang hoạt động hay không — một cú tăng mạnh mà volume thấp cho thấy sự vắng mặt của dòng tiền lớn (B1).

### 2.11 Case study của buổi 1

| Case | Diễn biến | Bài học |
|---|---|---|
| **BP 2010** (tràn dầu vịnh Mexico) | Tin cực xấu, giá giảm hơn 50% trong vài tuần, **volume gấp ~3 lần bình quân** tại đáy; sau đó giá phục hồi gần gấp đôi | Nếu công ty sắp phá sản thật thì ai mua khối lượng khổng lồ đó? — Smart Money (B1, Slide B1) |
| **REE** (giai đoạn COVID) | Một quỹ lớn liên tục đăng ký mua nhưng không mua được cho tới khi giá giảm mạnh; đúng tuần đó khối lượng đột biến (~24 triệu cp), sau đó giá tăng liên tục | Tay to lợi dụng sự kiện để gom giá tốt (B1) |
| **AAPL 2008–2009** | Cuối 2008 kinh tế hoảng loạn, AAPL giảm sâu nhưng volume kỷ lục ở đáy; đầu 2009 kinh tế vẫn suy thoái nhưng AAPL đã tạo đáy và vào uptrend | Tin xấu nhất = cơ hội tốt nhất; thị trường chiết khấu trước (Slide B1) |
| **SSI** | Vùng đỉnh: giá tăng nhưng volume thấp, rồi 2 đỉnh (vol tăng ở đỉnh 1, yếu ở đỉnh 2); BCTC quý 3 xuất sắc công bố rầm rộ nhưng giá giảm liên tục | "Tin tốt" dùng để xả hàng (B1). Ví dụ tương tự: KQKD quý 3/2015 kỷ lục đúng lúc tay to phân phối mạnh nhất (Q&A) |
| **PNJ** | Volume lớn ở đỉnh (phân phối) *trước* sự kiện bất ngờ; sau đó có volume bắt đáy lớn ở vùng giảm sâu nhưng mới chỉ là stopping volume, chưa có tích lũy | Đừng bắt dao rơi: volume lớn ở đáy chỉ báo hiệu quá trình trao tay *bắt đầu*, còn cần thời gian (B1, B4) |
| **ACB** | Tích lũy khoảng 3 năm, sau đó tăng một con sóng rất lớn và dài | Sự kiên nhẫn của Strong hand (B1) |

### 2.12 Hỏi đáp buổi 1 đáng nhớ

- **Kết hợp KT06 (Ichimoku) được không?** Được. Ichimoku cho tín hiệu, KT07 cho bản chất phía sau tín hiệu → vững tâm lý hơn, tránh bị rũ ở vùng đi ngang (B1). Chi tiết ở [mục 7.8](#c7).
- **Quỹ phản ứng thế nào với khủng hoảng bất ngờ?** Họ cũng có thể bất ngờ, nhưng dùng logic tính xác suất và kịch bản xấu nhất chấp nhận được. Ví dụ một quỹ lớn vẫn mua khi thị trường giảm 30% trong khủng hoảng Biển Đông 2014 vì tin sự kiện rồi sẽ qua (B1).
- **Tổ chức không "mua hết, bán hết"** như cá nhân: họ tái cân bằng, giảm tỷ trọng khi thị trường cao và dòng tiền yếu, giữ tiền mặt/trái phiếu, chờ giảm sâu để mua lại (B1).

### 2.13 Bài thực hành của buổi 1 (slide)

**Tình huống 1 — Đọc vị đám đông:** tin xấu ra, giá rớt mạnh tạo đáy mới; nến rút chân, volume siêu cao; đám đông bán tháo bằng lệnh Market; Smart Money dùng Limit hấp thụ.
→ **Kết luận:** cạn cung, giá chuẩn bị đảo chiều (nhưng vẫn phải chờ cấu trúc tích lũy — xem Chương 4).

**Tình huống 2 — Đóng vai CO đọc bẫy thanh khoản đỉnh:** cổ phiếu đang uptrend mạnh; công bố lợi nhuận kỷ lục; mở cửa gap up lên đỉnh mới; cuối ngày rút râu mạnh xuống; volume siêu cao, nến đỏ.
→ **Phân tích:** CO dùng tin tốt kích FOMO để phân phối; cung của CO đã đè bẹp cầu. **Tuyệt đối không mua**; canh các nhịp test yếu để chốt lời (hoặc short nếu là phái sinh).

**Checklist ôn tập buổi 1 (slide):**
- Mục đích thật của tin tức cực tốt/cực xấu? → tạo thanh khoản, không phản ánh giá trị.
- Market vs Limit? → Market tạo giá; Limit hấp thụ; Smart Money dùng Limit để gom/xả.
- Tung tin tốt tột đỉnh tại vùng kháng cự phục vụ mục đích gì? → phân phối đỉnh.
- Action & Test nhằm kiểm tra gì? → đám đông có hưởng ứng không, còn lực đối nghịch không.

---

<a id="c3"></a>
## Chương 3 — Volume Profile: bản đồ không gian giá trị

> Nguồn chính: B2, slide B2; bổ sung từ B6, B7, Q&A và DC. Volume Profile là lớp tổng quan nhất: nó cho biết **tổ chức đã đổ tiền ở mức giá nào**.

### 3.1 Vì sao cần "lật ngang biểu đồ"

- Cột volume truyền thống (dưới biểu đồ) chỉ trả lời "**bao nhiêu** khối lượng trong một phiên", không trả lời "khớp ở **mức giá nào** trong cây nến". Với một cây nến D1 dài kèm volume kỷ lục, ta không biết cá mập khớp ở đỉnh, giữa hay đáy (B2, Slide B2).
- **Volume Profile (Volume at Price — VAP)** gom toàn bộ khối lượng trong một khoảng thời gian và sắp lại **theo mức giá** → thấy vùng giá được thị trường **chấp nhận** (giao dịch nhiều) và bị **từ chối** (giao dịch ít) (B2).
- Mục tiêu: biến người học thành "người vẽ bản đồ" — nhìn biểu đồ như **bản đồ nhiệt của tiền thật**, không phải các đường tự vẽ (Slide B2).
- Volume Profile **không thay thế** cột volume theo thời gian; hai thứ bổ trợ nhau — cột volume theo thời gian là trung tâm của Wyckoff và VSA (B2 Q&A).

### 3.2 Các thành phần

Ví dụ dễ nhớ (Slide B2): trong một cái chợ, 70% người mua bán đồng ý giá thịt gà từ 50k (VAL) đến 70k (VAH), và 60k (POC) là mức bán chạy nhất.

| Thành phần | Định nghĩa | Ý nghĩa giao dịch |
|---|---|---|
| **POC** (Point of Control) | Mức giá có tổng khối lượng lớn nhất trong phạm vi đã chọn (thanh ngang dài nhất) | Mức giá "công bằng" nhất; **nam châm hút giá**; sàn đấu chính của tổ chức. Nhỏ lẻ không đủ tiền tạo ra một POC — **POC luôn là vùng hoạt động của tổ chức** (B2 Q&A) |
| **Value Area (VA)** | Vùng quanh POC chứa 70–80% tổng khối lượng | "Vùng định giá hợp lý", nơi cung–cầu đồng thuận |
| **VAH** / **VAL** | Biên trên / biên dưới của VA | Kháng cự / hỗ trợ biên. Giá vượt lên trên VAH = mất cân bằng hướng tăng; phá xuống dưới VAL = áp lực bán mạnh |
| **HVN** (High Volume Node) | Vùng phình to, volume nổi bật so với xung quanh | "Thành trì", "kho hàng" của tổ chức; hỗ trợ/kháng cự cấu trúc mạnh; giá đi **chậm** qua vì phải hấp thụ lệnh |
| **LVN** (Low Volume Node) | Vùng lõm, thanh khoản mỏng | Một phe đã vỡ trận; không ai chặn → giá **trượt rất nhanh** (gap, chạy dốc). "Sa mạc", "khe núi" |
| **Naked POC (nPOC)** | POC của phiên/nhịp cũ mà giá **chưa quay lại chạm** | Chứa lệnh chờ chưa khớp của tổ chức, "quả mìn chôn sẵn"; lần chạm đầu tiên thường có phản ứng từ chối mạnh; đã bị test một lần thì mất tính "naked", sức mạnh giảm (Slide B2) |
| **POC/VA phát triển** (Developing POC/VA) | Đường thể hiện POC, VAH, VAL thay đổi theo thời gian | Thấy quá khứ → hiện tại giá đã tương tác với POC/VA thế nào (Slide B2). VAH và VAL **đi ngang song song trong thời gian dài** là dấu hiệu dòng tiền tổ chức đang tham gia vùng đó (DC 12/07, ví dụ DPM) |

### 3.3 Công cụ, cài đặt và cách chọn vùng để vẽ

**Hai công cụ trên TradingView (B2):**

| Công cụ | Cách hoạt động | Dùng khi |
|---|---|---|
| **VPVR** — Visible Range | Tính cho toàn bộ phần đang hiển thị trên màn hình; kéo/zoom thì tự cập nhật | Nhìn tổng quan nhanh |
| **VPFR** — Fixed Range | Tính cho khoảng thời gian do bạn neo hai điểm | Phân tích chính xác một con sóng, một giai đoạn, không bị dữ liệu cũ làm nhiễu |

**Cài đặt khuyến nghị (B2):** Rows ≈ 100 (profile mịn, chi tiết); Value Area **70% hoặc 80%** (bài giảng buổi 2 khuyên 80% để chỉ giữ phần lõi; slide B2 và buổi 7 dùng 70% — xem [Phụ lục E](#pe)).

**Màu xanh/vàng trên profile** (mua chủ động/bán chủ động) chỉ mang tính tham khảo, không thật chính xác; Footprint mới cho thông tin đúng (B2 Q&A). Tuy vậy giảng viên vẫn dùng màu này để chia vùng khi đọc nhanh (DC 15/07, ví dụ HPG).

**Chọn sóng nào để vẽ — tùy câu hỏi bạn muốn thị trường trả lời (B2 Q&A):**
- Muốn tìm điểm mua cho nhịp hồi sắp tới → vẽ trọn **con sóng tăng trước đó**.
- Muốn phân tích hành vi trong một đợt giảm để tìm vùng bắt đáy → vẽ trọn **con sóng giảm đó**.
- Muốn biết giá vốn của tổ chức → vẽ **Composite Profile** nhiều tháng/năm từ một điểm neo có ý nghĩa ([mục 3.8](#c3-8)).

**Đừng dùng Volume Profile để soi từng nhịp sóng nhỏ tìm điểm đi lệnh.** VP dùng để nhìn tổng quan các chu kỳ dài, các nhịp sóng lớn, để quan sát hành động của tổ chức (DC 13/07).

**Khung thời gian (TF) khác "cửa sổ bối cảnh"** (DC 22–23/08):
- **TF** = độ phân giải của dữ liệu (1M, 5M, 15M, 30M, 1H, 1D, 1W…).
- **Context window** = số nến đang hiển thị = tầm nhìn; thay đổi tùy điều bạn muốn quan sát.
- Các nền tảng thường giới hạn dữ liệu con để tránh lag (TF W có thể dùng dữ liệu nến D; TF D dùng dữ liệu M30/M15), nên **cùng một khoảng thời gian, VP trên TF W và TF D có thể khác nhau**. Muốn chính xác thì ưu tiên TF **D**; muốn nhìn rộng thì dùng TF **W**.

### 3.4 Hình dạng Profile — "dấu vân tay" của dòng tiền

Hình dạng không bao giờ đúng sách giáo khoa hoàn hảo; phải tập nhìn tương đối (B2).

| Hình dạng | Mô tả | Ý nghĩa | Chiến thuật |
|---|---|---|---|
| **Chữ D** — cân bằng | Phình to ở giữa, POC ở trung tâm, mỏng dần về hai phía | Hai phe đồng thuận giá trị; giá bị "nhốt"; tương đương **pha B** tích lũy/phân phối của Wyckoff | Đánh **reversion ở hai biên** VAH/VAL; **không giao dịch ở giữa** (vùng tổ chức chỉ gom, chưa đẩy; biên hẹp, giá giật) |
| **Chữ P** | Bụng phình ở nửa trên, eo mỏng ở dưới | Thường thấy cuối nhịp tăng (markup): tổ chức chốt lời/chuyển giao cho nhỏ lẻ ở giá cao → **cẩn trọng khi mua**; đôi khi là tái tích lũy | Không mua hào hứng ở "vai" chữ P |
| **Chữ b** | Bụng phình ở nửa dưới, eo mỏng ở trên | Giá rớt mạnh do bán tháo, tổ chức rải Limit Buy **hấp thụ** — hình ảnh phản chiếu của **Selling Climax**; bụng càng to, tổ chức hứng càng nhiều hàng → bệ đỡ vững | Tiềm năng mua, nhưng **không vội**: tích lũy có thể kéo dài nhiều năm → chờ tín hiệu xác nhận |
| **Phân phối kép** (Double Distribution) | Hai HVN ở hai đầu, ngăn bởi một eo LVN mỏng | Thị trường dịch chuyển từ vùng cân bằng cũ sang vùng cân bằng mới — xu hướng phá vỡ mạnh, dứt khoát. Rơi từ HVN trên thì trượt nhanh qua LVN và thường chỉ dừng ở HVN dưới | **Không đánh chặn đầu ở eo LVN** |

(B2, Slide B2)

**Hai cách đọc chữ P/b — phụ thuộc bối cảnh.** Slide B7 mô tả P/b cho một **range ngắn/một nhịp**: chữ P = nhịp tăng/short-covering, hỗ trợ lướt sóng thường ở LVN phía dưới (chờ pullback về eo mỏng); chữ b = nhịp giảm/thanh lý (liquidation), kháng cự cứng ở LVN phía trên. Cách đọc thống nhất *(ghi chú tổng hợp)*:
- Ở **vùng đỉnh sau một sóng tăng dài**, chữ P thường là **phân phối** (DC 13/07: chia trading range làm hai nửa, nửa trên vol lớn, nửa dưới vol nhỏ → chữ P → thường là phân phối hơn là tái tích lũy).
- Ở **vùng đáy sau cú sập**, chữ b thường là **hấp thụ/tích lũy**.
- Trong **một nhịp ngắn** giữa xu hướng, P/b cho biết phe nào vừa thắng nhịp đó và **vùng eo LVN** là chỗ chờ pullback.
- Luôn đọc hình dạng **cùng** vị trí trong chu kỳ Wyckoff và volume, không đọc riêng.

Ví dụ minh họa trên kênh lớp: **BCM** có profile chữ P "rất đúng sách giáo khoa", giá tụt khỏi VAL và không quay lại → người bắt đáy khó thành công (DC 13/07). **VND** giai đoạn 2020–nay có VA khoảng 11–22 và dạng chữ D → cổ phiếu được giao dịch theo kiểu range hai biên, CO coi là cổ phiếu chu kỳ; nhịp 2019–4/2022 có profile "triple" (phân phối kép ở trên) với vol ở trên tương đương vol ở chân sóng → CO đã phân phối xong lượng gom ở chân sóng (DC 12/07).

### 3.5 Hỗ trợ/kháng cự của tổ chức (Institutional S/R)

| S/R truyền thống | Institutional S/R |
|---|---|
| Đường nối đỉnh/đáy, chủ quan, mỏng manh | Vùng khối lượng lớn — **HVN, nPOC** — nơi Smart Money gom và bảo vệ vị thế |
| Một đáy cũ nằm giữa vùng LVN = "bức tường giấy" | Đường ngang trùng HVN/nPOC = "tường bê tông cốt thép" |

"Composite Man không bảo vệ một đường kẻ — họ bảo vệ **mức giá vốn** của họ" (Slide B2).

**Vì sao tổ chức có động lực "bảo vệ" vùng giá họ đã mua (B7):** quỹ có cổ đông và hội đồng quản trị; người quản lý danh mục có thể bị thay nếu hiệu suất quá kém; cổ đông rút vốn là cách "sa thải" đơn giản nhất. Khi giá về vùng họ đã tính là vùng đầu tư dài hạn, họ **buộc phải mua** để bảo vệ NAV — không phải lòng tốt, mà là **áp lực sinh tồn**. Vì thế các vùng VAL/POC/HVN thực sự có phản ứng.

### 3.6 Chiến lược 1 — Giao dịch bên trong Value Area (Mean Reversion / Quy tắc 80%)

**Cơ sở:** vùng ngoài VA (thường là LVN) ít người giao dịch; khi giá thò ra ngoài, nó hay bị từ chối và quay lại (B2).

**Quy tắc 80%** (Slide B2, B7): khi giá ra ngoài biên VA (VAH hoặc VAL) nhưng **đóng cửa lọt trở lại vào trong VA** (thường trong khoảng 2 nến), xác suất khoảng 80% giá sẽ đi xuyên qua VA về **biên đối diện**.

| Bước | Nội dung |
|---|---|
| Hoàn cảnh | Profile chữ D (cân bằng). Giá mở/đi ra ngoài VA nhưng nhanh chóng quay lại trong VA |
| Hành động | Vào lệnh theo hướng quay lại (reversion) **sau khi** thấy từ chối đã xảy ra |
| Stop-loss | Dưới đáy (hoặc trên đỉnh) râu nến từ chối |
| Chốt lời | TP1 tại POC; TP2 tại biên đối diện (VAH hoặc VAL) |
| Kích thước lệnh | Theo tỷ lệ rủi ro ([Chương 9](#c9)) |

- **Nguyên tắc sống còn:** chỉ hành động khi **đã nhìn thấy sự từ chối**; tuyệt đối không mua/bán khi giá mới chạm biên — đó là dự đoán (B2).
- Tránh giao dịch **ngay tại POC** trong profile chữ D: biên hẹp, giá dễ giật (Slide B2).
- Với cổ phiếu cơ sở (không bán khống được), phía "bán" hiểu là **chốt lời/bán bớt** vị thế đang có; phía "mua" là mua ở biên dưới. Đây là nền tảng của trading hạ giá vốn ([Chương 8](#c8)).
- **Ví dụ thực chiến (Slide B2):** giá giảm, xuyên nPOC cũ và xuống dưới VAL, bị từ chối (râu dài) và đóng cửa lọt vào lại trong VA → Long khi nến đóng trong VA; TP1 POC, TP2 VAH; SL dưới đáy râu nến từ chối.

### 3.7 Chiến lược 2 — Breakout & Retest

- Khi giá phá ra khỏi VA: **không FOMO mua đuổi**, vì vùng giá đang chạy qua thường là LVN mỏng, dễ trượt và giá thường quay lại **retest** ranh giới vừa phá (B2).
- **Hành động:** chờ giá quay về ranh giới VAH/VAL cũ (nay là hỗ trợ/kháng cự mới), thấy bật lên xác nhận rồi mới vào lệnh thuận xu hướng (B2).
- Lợi ích: giá vào gần như giá breakout nhưng an toàn hơn nhiều; tránh fake breakout (B2).
- Liên hệ Wyckoff: retest tương đương nhịp **Backup (BU/BUEC)** — "chờ test bờ lạch rồi lên tàu" (Slide B2).

<a id="c3-8"></a>
### 3.8 Composite Profile và điểm neo (Anchor)

- **Composite Profile** = gộp Volume-at-Price của **nhiều phiên liên tiếp** (3 tháng, 6 tháng, 1 năm, thậm chí nhiều năm) lên cùng một trục giá → các khối năng lượng thanh khoản (Heavy HVN, LVN, POC) hiện rõ, cho thấy **giá vốn của tổ chức** (B6, Slide B6).
- **Session Profile** (profile của một phiên) chứa nhiều nhiễu (lướt sóng, stop-hunt, bầy đàn) và chỉ hợp cho giao dịch ngắn hạn. Tổ chức hiếm khi giải ngân lớn trong một phiên; họ gom âm thầm qua nhiều tháng. "Bạn đang nhìn mặt nước, còn tôi muốn bạn nhìn hải lưu phía dưới" (Slide B6).
- Tư duy quản lý quỹ giúp: tìm "đại bản doanh" nơi tổ chức xây và bảo vệ vị thế; lọc bỏ phần lớn nhiễu hằng ngày; xác định ranh giới đặt stop-loss (Slide B6).

**Chọn điểm neo — bước then chốt, sai điểm neo là sai bản đồ** (B6, Slide B6):

| Loại mốc | Ví dụ |
|---|---|
| Đầu năm tài chính / đầu quý (khi quỹ tái phân bổ) | 01/01, đầu Q2… |
| Sự kiện vĩ mô đảo chiều | Quyết định của FED, chính sách thuế quan |
| Đáy/đỉnh của cơn hoảng loạn/hưng phấn | Selling Climax, Buying Climax |
| Điểm bắt đầu vùng đi ngang sau một xu hướng giảm | Đầu trading range |

**Ba bước thiết lập (Slide B6):** ① chọn mốc vĩ mô/đáy lịch sử/đầu vùng tích lũy → ② kéo VP Fixed Range từ mốc đến hiện tại → ③ đánh giá HVN/LVN/POC và điều chỉnh chu kỳ cho phù hợp chiến lược.

**Đọc "đại bản doanh" (Slide B6):**

| Thành phần | Vai trò |
|---|---|
| **Heavy HVN** | Khu vực gom hàng lớn — hỗ trợ/kháng cự mạnh |
| **POC** | Giá vốn trung bình đã phát triển — tâm điểm tổ chức bảo vệ; "mức Cá mập thấy an toàn nhất — tôn trọng nó khi đặt entry/stop" |
| **LVN** | Hành lang thanh khoản mỏng — cửa ngõ để xu hướng kích hoạt, hoặc nơi giá bị dội lại |

Giá có xu hướng bị hút về POC; bứt phá xuyên LVN thường dẫn đến sóng mạnh **nếu có Delta xác nhận** (Slide B6).

**Case SAB (B6, Slide B6):** sau Selling Climax, đặt Anchor ở đáy hoảng loạn, kéo Composite khoảng 6 tháng → Heavy HVN xuất hiện ở nửa dưới trading range, POC hình thành rồi đi ngang → tổ chức đã hấp thụ nguồn cung. Bài học: **đừng bắt dao rơi; để thị trường tạo đáy, rồi neo đúng chỗ và bám theo giá vốn tổ chức.**

### 3.9 Dịch chuyển Value Area và D-POC (Value Migration)

- Trong xu hướng tăng lành mạnh, **POC và VA của từng phiên (D-POC) phải dịch lên** theo giá — dấu hiệu Smart Money chấp nhận mức giá mới. Trong nhịp giảm, D-POC tụt xuống = tổ chức chấp nhận giá thấp hơn để xả (B6, Slide B6).
- **Giá tăng mà POC/VA không tăng theo** (đi ngang hoặc đi xuống) = suy yếu (B6).
- **"Giá chạy nhưng giá trị ở lại"** (Slide B6): giá vượt đỉnh rõ nhưng Composite POC/D-POC vẫn nằm sâu trong vùng tích lũy cũ → không có dòng tiền lớn đỡ → breakout rỗng ruột, dễ thành **bull trap/upthrust**, giá bị "hút" ngược về POC như sợi dây thun.
- **Quản trị vị thế bằng migration** (B6): thấy POC/VA không còn được nâng lên khi giá ở vùng cao → bán bớt 1/2 hoặc 1/3 vị thế; giá tăng tiếp vẫn còn hàng, giá giảm thì đã chốt được một phần.
- Có thể theo dõi D-POC trên khung nhỏ (15 phút) để thấy chi tiết (B6). Cách dùng D-POC xác nhận breakout ở [mục 6.17](#c6).

### 3.10 Bóc tách Volume Profile theo từng nhịp sóng

- Để hiểu sâu một trading range, chia nó thành các nhịp (legs) tăng/giảm và vẽ VP **riêng cho từng nhịp** (B7).
- Ví dụ VN-Index (B7): volume của các nhịp tăng (sóng 1, 3) tập trung ở **phía trên** (phân phối); các nhịp giảm (sóng 2, 4) cũng tập trung ở trên, còn khi xuống dưới thì volume rất thấp (LVN) → **lực mua ở dưới không đáng kể**. Khi tất cả nhịp tăng có volume dồn ở đỉnh và tất cả nhịp giảm có volume thấp ở đáy → tín hiệu **phân phối nhất quán**.
- Việc bóc tách tránh được nhiễu khi chỉ nhìn một profile tổng thể của vùng lớn (B7).
- Có thể dùng màu delta trên profile để chia vùng (DC 15/07, HPG): vùng mà **mua chủ động (xanh) nằm ở nửa dưới range** là tái tích lũy (lực mua hấp thụ hàng trôi nổi bị bán); vùng bị **bán chủ động nhiều ở cả đỉnh và đáy range**, có mua chủ động kẹp giữa (nhỏ lẻ FOMO bị limit sell hấp thụ) là phân phối. So sánh hai đỉnh: khối lượng như nhau, đỉnh sau thấp hơn, bán chủ động ở đỉnh sau nhiều hơn → lực mua đã suy yếu, khả năng giá rơi về các HVN trước đó để CO tích lũy lại.

### 3.11 Đọc hành vi giá quanh POC (tổng hợp từ các trả lời trên kênh lớp)

> "Đọc VP là để đọc hành động của CO — họ **đang làm gì** — không phải để đoán trước họ **sẽ làm gì**. Không có chuyện 'giá giảm phải khớp với POC'. Câu hỏi đúng là: nếu giá tôn trọng POC thì nghĩa là gì? Nếu không tôn trọng thì nghĩa là gì?" (DC 13/07)

| Quan sát | Hàm ý | Nguồn |
|---|---|---|
| Giá về POC/HVN có phản ứng bật lên (có thể chữ V) | CO **chưa phân phối**, còn muốn đánh lên — POC là nơi họ gom mạnh trở lại | DC 12/07, 14/07 |
| Giá **xuyên qua POC dễ dàng** | CO đã xả xong, không có ý định đẩy tiếp; sẽ để giá rơi về vùng thấp rồi mới gom lại cho chiến dịch sau (thường chỉ đánh ngắn một sóng). Nhiều mã như vậy: DBC, DGC, HPG… | DC 12/07 (VND) |
| Giá về POC phản ứng chữ V rồi **thủng POC ngay** | CO không có ý định đẩy giá ngay → còn tích lũy tiếp; vùng tích lũy khả năng nằm gần VAL | DC 13/07 (VIX) |
| **Đã phân phối xong** | Muốn lên lại phải trải qua tích lũy từ đầu, khá lâu; có thể không lên lại nữa | DC 14/07 (D2D) |
| Giá **không còn phản ứng với POC** | POC chuyển từ vai trò hỗ trợ/kháng cự sang **trung tâm** — giá dao động quanh POC, mất xu hướng, sideway biên rộng. VAL/VAH của vùng rộng và vùng gần trùng nhau → cổ phiếu trở thành loại **chu kỳ** | DC 15/07 (SCS) |
| Không thấy vùng chữ b ở dưới | Có thể tích lũy đã xảy ra **trước khi cổ phiếu lên sàn** (hay gặp ở cổ phiếu mới niêm yết) | DC 15/07 (HPG) |
| CO tích lũy nhiều lần, lần sau cao hơn | Có thể đã tích lũy xong, nhưng vẫn cần **cơ hội thuận lợi và đủ tin tốt ở vùng cao để phân phối**; chưa hội tụ thì CO vẫn ôm hàng chờ | DC 13/07 (VIX) |

Và một nguyên tắc về cách đặt câu hỏi (DC 13/07): câu "mã X có chữ b không?" là **câu hỏi sai**. Câu đúng: *"Nếu có chữ b thì ta làm gì? Nếu không có thì ta làm gì?"*

**Case MWG (B5 Q&A):** cổ phiếu chu kỳ cao; toàn bộ vùng giao dịch lớn nhất (fair value) nằm ở dưới thấp; cổ phiếu "thích đi lại" trong vùng giá trị, vượt lên quá cao sẽ nhanh chóng quay về; ở vùng giá cao lực bán chủ động rất lớn rồi sập. → **Mua ở vùng giá trị khi có tích lũy trở lại; không mua đuổi ở vùng mở rộng.** "Mèo nhỏ bắt chuột con, mèo to bắt chuột lớn": cổ phiếu vốn hóa lớn cần biên độ rộng để tay to đủ lợi nhuận phân phối.

**Case MBS (DC 13/07):** vùng khối lượng lớn quanh 21 trước đỉnh 18/8/2025 dễ bị nhầm là tái tích lũy (vì sau đó giá tăng tiếp), nhưng chia range làm hai nửa thì thấy **chữ P** → thường là phân phối. Việc đang phân phối mà có tin tốt nên CO đẩy giá lên để phân phối tiếp là bình thường; nhưng lên 33 thì lượng mua quá ít, không phân phối được, giá tụt về lại vùng 21.

### 3.12 Lỗi thường gặp với Volume Profile

| Lỗi | Vì sao sai | Sửa |
|---|---|---|
| **"Chặn tàu" ở LVN** — bắt đáy/bắt đỉnh hoặc bình quân giá giữa vùng LVN | Không có thanh khoản đối ứng; giá có thể gap/trượt qua, quét stop hàng loạt | Đợi giá xuyên qua LVN và dừng ở HVN/POC rồi mới xem xét (B2, Slide B2) |
| **Nhầm hỗ trợ kỹ thuật với hỗ trợ dòng tiền** — đỉnh/đáy cũ đẹp nhưng nằm chơ vơ trong LVN | "Bức tường giấy" | Mọi ngưỡng S/R phải được Volume Profile "bảo lãnh" (HVN/nPOC) (B2, Slide B2) |
| **Mua đúng vùng nhưng sai thời điểm** — vào vùng chữ b khi tích lũy chưa xong | Vốn bị chôn nhiều tháng/năm | Mua muộn hơn một chút nhưng có lãi ngay còn hơn mua đúng đáy rồi chôn vốn (B2) |
| **Vẽ trendline cảm tính / Price action không volume** | Trendline là "sợi chỉ mỏng"; không có HVN đỡ thì giá xuyên nhanh | Ưu tiên HVN, D-POC, Value Area (B6, Slide B6) |
| **Dùng VP soi sóng nhỏ để tìm điểm vào** | VP là công cụ tổng quan | Dùng VP cho chu kỳ dài; tìm điểm vào bằng Wyckoff/VSA/Footprint (DC 13/07) |
| **Đoán trước** "giá sẽ bật ở POC" | CO làm bất cứ điều gì họ muốn | Đọc phản ứng thực tế rồi mới kết luận (DC 13/07) |

### 3.13 Checklist ôn tập Volume Profile (slide B2)

- POC/VA đại diện cho vùng giá được chấp nhận — nơi tổ chức tập trung vị thế.
- HVN: giá chạy chậm, có thanh khoản và bệ đỡ. LVN: thanh khoản mỏng, giá trượt nhanh.
- Chữ P thường báo chốt lời/đẩy giá (distribution); chữ b báo hấp thụ hoảng loạn/bắt đáy của tổ chức (accumulation).
- Institutional S/R được xác định bởi nPOC & HVN.
- Quy tắc 80%: giá ra ngoài biên VA nhưng đóng cửa lọt vào trong VA (thường trong 2 nến) → kích hoạt reversion.
- Không chặn đầu ở LVN.

---

<a id="c4"></a>
## Chương 4 — Wyckoff: giải phẫu Trading Range

> Nguồn chính: B3, phần đầu B4, slide B3–B4; bổ sung rất nhiều từ các trả lời của giảng viên trên kênh lớp. Wyckoff là lớp "kịch bản": trong một vùng giá, CO đang **làm gì**.

### 4.1 Ba quy luật của Wyckoff

| Quy luật | Nội dung | Dùng để |
|---|---|---|
| **1. Cung – Cầu** | Cầu > cung thì giá tăng, cung > cầu thì giá giảm. Khối lượng cho biết bên nào đang thắng | Đọc hướng đi |
| **2. Nhân – Quả** (Cause & Effect) | "Nguyên nhân" = thời gian/độ lớn tích lũy (hay phân phối) trong trading range; "kết quả" = độ dài của xu hướng sau đó. **Nén càng chặt, bung càng mạnh.** Thiếu tích lũy thì sóng tăng thường không bền | Ước lượng tiềm năng; ưu tiên cổ phiếu có nền dài |
| **3. Nỗ lực – Kết quả** (Effort vs Result) | Nỗ lực (volume) phải tương xứng với kết quả (biên độ giá). Không tương xứng → bất thường → có thể có bàn tay của dòng tiền lớn | Trái tim của VSA/VPA ([Chương 5](#c5)) |

(B3, B4, Slide B4)

Ví dụ Nhân–Quả (B3): **BMP** có 3 vùng tích lũy, mỗi vùng 2–3 năm, sau đó bứt phá tăng liên tục nhiều năm (từ vùng 30.000 lên khoảng 160.000). Một cổ phiếu đi ngang 1 năm có sức bật lớn hơn nhiều so với cổ phiếu đi ngang 1 tuần (Slide B3).

### 4.2 Đừng tìm đáy chữ V — hãy tìm "cái hộp"

- Nhiều trader chỉ săn đáy chữ V (hay đỉnh chữ A). Đa số dao động thị trường không như vậy, và **ngay cả khi có đáy V, thị trường vẫn cần một vùng tích lũy sau đó** — hiếm khi tăng thẳng bền vững mà không có quá trình trao tay (B3).
- Vì sao tích lũy gần như bắt buộc: cổ phiếu phải chuyển từ Weak hand (bán khi có lãi nhỏ) sang Strong hand (giữ dài) thì mới "cô đặc" và đi xa được (B3).
- CO cần **rất nhiều thời gian** để gom số lượng khổng lồ, nên thị trường bước vào trading range, giá giật lên xuống trong hộp, nhà đầu tư nhỏ lẻ gục ngã vì mệt mỏi (Slide B3).
- Câu hỏi của slide: *"Bao nhiêu người từng bắt đúng đáy, nhưng giá lình xình 3 tháng – 3 năm không tăng khiến bạn chán nản bán hòa vốn — và vừa bán xong thì giá bay?"*
- **80% thời gian thị trường là đi ngang.** Giao dịch liên tục trong pha B sẽ bị bào mòn trước khi xu hướng thật diễn ra (Slide B3).
- **Thời gian tích lũy:** nhanh khoảng 3 tháng, chậm có thể 3 năm, thậm chí rất lâu hơn (ví dụ Apple tích lũy nhiều năm ở vùng giá rất thấp trước khi tăng mạnh) (B3). Sau Selling Climax, thị trường thường trải qua tích lũy **3–6 tháng** (Slide B6).
- Wyckoff không đảm bảo 100%: chiến dịch của CO vẫn có thể thất bại (B3).

### 4.3 Trading range trong chu kỳ và "range trong range"

- Trading range (TR) là vùng đi ngang giữa hai xu hướng: **tích lũy** (sau giảm) hoặc **phân phối** (sau tăng). TR có thể nằm ngang, hơi dốc lên hoặc dốc xuống. Nhiệm vụ: tìm TR, rồi phân tích xem nó là tích lũy hay phân phối (B3).
- **Range-in-range:** một TR lớn có thể chứa các TR nhỏ bên trong (ví dụ KBC — B4). Một TR nhỏ thường **nằm trong** một TR lớn hơn ở khung W và chịu ảnh hưởng của lực mua bán dài hạn trên khung W; giá thoát khỏi range nhỏ nghĩa là nó đang đi về một vùng lớn hơn của TR lớn (DC 29/07, VNM).
- Vùng Backup (BU) của một TR lớn **bản thân nó cũng là một TR nhỏ** — sau khi hình thành vùng BU, giá phải tiếp tục tạo pha C/D của chính vùng BU đó (DC 23/08). Ví dụ MWG: TR bé về bản chất là vùng BU của TR lớn (DC 27/07).
- **Đa khung có thể cho hai câu trả lời khác nhau:** ví dụ vàng (DC 06/08) — trên H4 có range Wyckoff có vẻ đang vào phase D, nhưng trên W vẫn chỉ loanh quanh phase B → chưa nên kỳ vọng nhiều, vì phase B thường đi rất khó chịu.

### 4.4 Wyckoff là khung tư duy, không phải hệ thống tín hiệu

**Hai lỗi kinh điển (B3, Slide B3):**

| Lỗi | Biểu hiện | Sửa |
|---|---|---|
| **Xem schematic như hệ thống tín hiệu** | Nghĩ các sự kiện sẽ xuất hiện đủ và đúng thứ tự, đến điểm nào đó thì bấm nút | Tập trung đánh giá **CO đang hoạt động ở phase nào**, không săn từng event |
| **Quá chú ý events để "bắt đáy"** | Thấy vài tín hiệu đầu đúng sách → tin phần sau cũng đúng → mua sớm để có giá tốt nhất | Quan sát tổng thể trước khi kết luận đây là event gì |

- Thực tế các sự kiện thường **không xảy ra đầy đủ, không đúng trật tự**, có nhiều biến thể. Wyckoff là **khung tư duy (framework)** để quan sát và đánh giá lợi thế nghiêng về phía nào; chỉ hành động khi xác suất nghiêng hẳn về mình (B3).
- Giảng viên áp dụng **80/20**: tập trung vào 20% kiến thức Wyckoff cốt lõi mang lại 80% kết quả — Nhân–Quả, **Change of Character**, Spring, JAC, Backup — thay vì thuộc hết thuật ngữ (B3).
- **Không gán nhãn event chỉ vì "trông nó giống".** Một nến đỏ dài chưa chắc là Selling Climax nếu volume không thực sự lớn và không có dấu chân lực mua hấp thụ. Wyckoff là bộ xương; dòng tiền (Volume Profile, Footprint, Delta) là da thịt (B6). "Không nên quan sát vận động giá rồi nói nó là event này phase nọ — đây là lỗi rất phổ biến khi học Wyckoff. Bắt buộc phải đi kèm xác nhận" (DC 11/08).
- Nếu thị trường **không đi đúng sách giáo khoa** thì có hai lựa chọn: bỏ qua, hoặc triển khai theo phương pháp khác (DC 28/08).

### 4.5 Change of Character (CHoCH) — thứ quan trọng nhất

CHoCH là chuyển động ngược xu hướng mạnh và rõ đầu tiên sau một thời gian dài xu hướng chính chiếm ưu thế. Trong một chu kỳ, **CHoCH xảy ra hai lần** (B3, Slide B3):

| Lần | Chuyển từ → sang | Ở đâu | Hành động |
|---|---|---|---|
| **CHoCH #1** | Xu hướng (tăng/giảm) → đi ngang | Kết thúc Phase A | Ngừng giao dịch thuận xu hướng cũ; chốt lời hoặc kéo sát stop-loss nếu đang giữ; **không mở vị thế mới cùng chiều xu hướng cũ**. Cố "bắt thêm con sóng cuối" ở đây là sai lầm tốn kém nhất |
| **CHoCH #2** | Đi ngang → xu hướng mới | Phase D | Đây mới là lúc hành động |

Đừng quá bận tâm đếm các sự kiện nhỏ; hãy nhìn ra hai lần "bẻ lái" này (B3). Trên khung D, một CHoCH là **cả một vùng lớn**; muốn xem CHoCH của một vùng nhỏ thì phải xuống TF 30M (DC 27/08).

### 4.6 Cấu trúc TÍCH LŨY — 5 pha A đến E

```
Xu hướng giảm
     │
     ▼
┌────────────┐   ┌──────────────┐   ┌─────────────┐   ┌──────────────┐   ┌───────────┐
│  PHASE A   │ → │   PHASE B    │ → │   PHASE C   │ → │   PHASE D    │ → │  PHASE E  │
│ Dừng trend │   │ Xây nguyên   │   │ Kiểm định   │   │ Bứt phá      │   │ Markup    │
│            │   │ nhân (gom)   │   │ cung/bẫy    │   │ trong range  │   │ ngoài     │
│ PS, SC,    │   │ UA,          │   │ Spring /    │   │ SOS / JAC,   │   │ range     │
│ AR, ST     │   │ ST as SOW    │   │ Shakeout,   │   │ LPS, BUEC    │   │           │
│            │   │              │   │ Test        │   │              │   │           │
│ CHoCH #1   │   │ vol giảm dần │   │ vol cạn     │   │ CHoCH #2     │   │           │
└────────────┘   └──────────────┘   └─────────────┘   └──────────────┘   └───────────┘
  KHÔNG mua        KHÔNG giao dịch    POE #1 (sau Test)  POE #2, #3         Giữ, dời SL
```

*(Sơ đồ theo schematic #1 — có Spring. Thực tế các sự kiện không bao giờ xuất hiện đủ và đúng thứ tự như hình mẫu.)*

#### Phase A — Dừng xu hướng giảm

"Vết phanh gấp" trên biểu đồ: dấu hiệu đầu tiên cho thấy CO đã vào cuộc (Slide B3).

| Sự kiện | Mô tả | Tiêu chí nhận diện |
|---|---|---|
| **PS** — Preliminary Support (hỗ trợ sơ bộ) | Nỗ lực đỡ giá đầu tiên nhưng thất bại, giá vẫn rơi tiếp. Có thể có nhiều PS | Nhịp tăng đầu tiên phá đỉnh nến đỏ liền trước nhưng không giữ được (B3) |
| **SC** — Selling Climax (cao trào bán) | Đỉnh điểm bán tháo hoảng loạn, kết thúc downtrend | **Spread cực rộng bất thường + volume climax**; thường **đóng cửa xa đáy nến** (bấc dưới dài) — lực bán hoảng loạn bị smart money hấp thụ ngay trong phiên, không phải đóng cửa ở đáy (DC 27/07). Thường kèm **Stopping Volume** |
| **AR** — Automatic Rally/Reaction (phục hồi tự động) | Lực bán cạn → giá bật lên tự nhiên, không cần tin | **Đỉnh AR và đáy SC xác định biên trên/dưới sơ bộ của trading range** (DC 27/07). Nhịp này dễ gây FOMO nhưng chỉ để quan sát, không để mua (B3) |
| **ST** — Secondary Test (kiểm tra thứ cấp) | Giá quay lại test vùng SC | **Volume và spread thu hẹp hơn hẳn** → cung đã cạn ở vùng đó. Có thể có nhiều ST. Đáy ST cao hơn SC là tín hiệu tốt. **Nếu ST phá sâu dưới SC kèm volume lớn → nghi ngờ cấu trúc, có thể chưa phải đáy thật.** Xác nhận cạn cung chính xác nhất bằng footprint (DC 27/07, Slide B3) |

Kết thúc Phase A là hoàn thiện **CHoCH #1** → bước vào Phase B.

> **Không mua trong Phase A:** chưa biết range này là tích lũy hay chỉ là trạm dừng trước khi giảm tiếp. "Bắt đáy nếu trúng SC thì ăn được chút ít (nhịp AR) nhưng rủi ro cao, dễ dính những nến phản ứng vớ vẩn hoặc nhịp PS yếu (đôi khi có vài PS rồi mới đến SC thật). Nếu trúng nến pinbar hay marubozu 'giả' thì lãnh đủ. Nhất thiết chờ CHoCH, chờ sang phase B rồi làm gì thì làm" (DC 27/07).

#### Phase B — Xây dựng nguyên nhân (Building the Cause)

- **Mục đích duy nhất:** chuyển cổ phiếu từ tay yếu sang tay mạnh (thu gom). Pha B càng dài, xu hướng sau càng bền. CO không có ý định đẩy giá; họ chỉ muốn mua thật nhiều với giá rẻ (B3, Slide B3).
- **Diễn tiến (Slide B3):**
  - *Đầu pha B:* biến động lớn, giật mạnh lên xuống để rũ người yếu bóng vía; volume còn cao.
  - *Giữa pha B:* tổ chức tiếp tục hấp thụ; biên độ bắt đầu thu hẹp; volume giảm dần.
  - *Cuối pha B:* nguồn cung cạn kiệt; biến động rất nhỏ; volume teo tóp — hàng đã nằm gọn trong túi Smart Money.
- **Sự kiện trong pha B:**
  - **UA** — Upthrust Action: cú đẩy (nếu có) vượt đỉnh AR để kiểm tra nguồn cung, rồi rơi lại (Slide B3). Dùng footprint phân tích các UT nhỏ rất tốt (DC 27/07).
  - **ST as SOW** — Secondary Test dạng "dấu hiệu yếu": giá tạm phá hỗ trợ (đáy SC) rồi quay lại range — một phép thử tại vùng thấp (Slide B3).
  - UA và ST trong pha B khiến trader mất phương hướng vì phá vỡ cấu trúc đỉnh đáy thông thường (B3, ví dụ ACB, MBS).
- **Vì sao không giao dịch trong pha B (B3):** biên độ nhỏ, chi phí giao dịch lớn; nguồn cung cạn nên ai mua/bán nhiều một chút cũng tạo nến dài bất ngờ; rất dễ bị lừa bởi phá vỡ giả ở cả hai biên.
- **Hành động đúng:** kẻ ranh giới kháng cự (đỉnh AR — "creek") và hỗ trợ (đáy SC), rồi **chỉ quan sát**. "Phase B là lò xay thịt của những trader thiếu kiên nhẫn" (Slide B3).
- Dấu hiệu hấp thụ thành công trong pha B: **biên độ giá thu hẹp dần + khối lượng cạn kiệt** (Slide B3). Volume nhìn chung giảm dần dù giá dao động (DC 27/07).

#### Phase C — Thử nghiệm & giăng bẫy (Spring / Shakeout)

- **Bản chất:** CO không bao giờ chắc chắn mọi áp lực cung đã được hấp thụ, nên phải **kiểm định** (Slide B3):
  - *Kiểm định cung* (trong tích lũy): kéo giá giảm về khu vực từng bị bán mạnh; nếu volume thấp → còn rất ít người bán → chiến dịch tăng có thể bắt đầu.
  - *Kiểm định cầu* (trong phân phối): đẩy giá lên; nếu volume thấp → lực mua đã bị hấp thụ hết → giá sẽ giảm nhanh.
- **Spring** (lò xo) / **Shakeout**: giá **phá giả xuống dưới đáy range**, quét stop-loss phe mua và dụ phe bán khống, rồi nhanh chóng **rút lên trở lại vào trong range**. Ở phân phối, bẫy tương ứng là **UTAD** (Slide B3).
- "Sách giáo khoa: giá thủng hỗ trợ → bán. Wyckoff: giá thủng hỗ trợ rồi rút chân → tín hiệu mua mạnh nhất" — nhưng **chỉ khi giá xác nhận quay lại bên trong hộp** và có Test thành công (Slide B3).
- CO hay lợi dụng tin xấu bất ngờ (dịch bệnh, chiến tranh) để làm Spring, vì biết nỗi sợ sẽ sớm qua. Ví dụ **ACB 3/2020**: sau 2 năm tích lũy, tin Covid tạo cú sập mạnh (Spring), sau đó test lại, đi ngang rồi tăng mạnh (B3).
- Có thể có **nhiều lần rũ** (2–3 lần); không vội bắt ngay lần đầu (B3).

**Tiêu chuẩn một Spring "đạt" và cách xác nhận** (tổng hợp DC 11/08, 20/08, 21/08; B4):

| # | Tiêu chí | Ghi chú |
|---|---|---|
| 1 | Nhịp Spring/shakeout có **volume nhỏ** so với vùng trước đó (người bán đã thưa); hoặc có **stopping volume** hấp thụ cung rồi quay về trạng thái thanh khoản thấp (cạn cung) | Spring cũng có thể là cú sập mạnh do tin sốc (như ACB 3/2020); khi đó nhịp **Test** sau đó bắt buộc phải có volume thấp |
| 2 | Giá **rút lên, chui lại vào trong range**; khi bật lên volume **tăng nhẹ** tương ứng — có lực mua đỡ | Nếu giá xuống **quá sâu dưới range** và **chưa rút lên vào range** thì chưa thể gọi là Spring (DC 29/07, DGC) |
| 3 | Nhịp **Test** sau đó: volume nhẹ, thân nến hẹp; xuất hiện **nến cạn cung** | Test ít khi diễn ra trong một phiên |
| 4 | **Xác nhận chính thức:** nến xanh **vượt lên khỏi đỉnh cục bộ** — đỉnh xuất phát của nhịp Test — với mẫu nến đẹp và volume ổn; **thanh khoản quay trở lại** (người mua tham gia sôi động) | "Vạn sự cụ bị, chỉ khiếm Đông phong": các điều kiện trước đạt mà chưa có bước 4 thì vẫn **chưa** xác nhận (DC 21/08) |

**Tình huống giả định kinh điển** (Slide B3, B4): giá đi ngang 4 tháng; hôm nay thủng hỗ trợ rồi rút chân; 2 ngày sau giá rơi lại đúng vùng râu nến cũ nhưng volume cực nhỏ, thanh nến hẹp.
- Đáp án trên slide: đó là **Phase C — Test of Spring** thành công. POE: mua khi nến Test đóng cửa hoặc khi nến tiếp theo đảo chiều tăng. Stop-loss: **dưới mức thấp nhất của râu nến Spring**.
- Bổ sung của bài giảng B4 (thận trọng hơn): thủng rồi rút chân mới là **điều kiện cần**. Cần phân biệt đây là **ST trong Phase B** (giá chỉ dao động trong range, chưa có ý định bứt phá) hay **Test of Spring trong Phase C**. Chỉ khi giá **phá lên đỉnh của nhịp Test** mới đủ căn cứ coi đó là Spring và tìm điểm mua.

#### Phase D — Bứt phá trong phạm vi (SOS/JAC, LPS, BUEC)

- **Phase D là pha quan trọng nhất** vì nó xác nhận range là tích lũy và thị trường sắp vào xu hướng mới (B3).
- **SOS / JAC** (Sign of Strength / Jump Across the Creek): giá tăng mạnh về biên đối diện và **nhảy qua "con lạch"** (đường kháng cự) — nến dài, volume lớn. "Creek" là đường kháng cự/nguồn cung cản bước tăng (Slide B3).
- **LPS** (Last Point of Support): nhịp điều chỉnh nhỏ, volume thấp sau cú bứt phá đầu tiên — điểm kéo ngược an toàn.
- **BUEC / BU / BUA** (Backup to the Edge of the Creek / Backup / Backup Action): nhịp **điều chỉnh nhẹ về lại đường kháng cự vừa phá** (nay thành hỗ trợ) để **kiểm định lại nguồn cung**. Volume thấp = lực bán đã cạn, sẵn sàng tăng tiếp. Trên thực tế **BUEC có vai trò tương đương LPS** và hai thuật ngữ thường dùng thay nhau (Slide B3).
- **Ẩn dụ con lạch (Slide B3):** "Không ai nhảy qua con suối rộng mà không lùi lại lấy đà (Spring), và cũng không ai nhảy qua xong lại cắm đầu chạy tiếp mà không thở dốc (Backup)." Một cú tăng "không biết mệt", không có nhịp nghỉ là đáng ngờ.
- **Đóng vai CO (Slide B3):** ① Spring — "quét stop-loss nào!" → ② Test — "còn ai bán không?" (volume cạn = hết hàng) → ③ SOS — "bơm tiền qua lạch thôi!" (dùng một phần nhỏ tiền đẩy giá vọt qua kháng cự với nỗ lực lớn) → ④ BUEC — "kiểm tra trước khi dốc toàn lực" (ngừng mua xem có ai chốt lời không). BUEC thành công → chính thức vào Phase E.
- **BUEC thất bại** (volume còn cao, giá rơi lại vào range) → CO sẽ **làm lại hoặc hủy chiến dịch**; thị trường quay lại sideway hoặc tệ hơn (B3, Slide B3).
- Điều kiện Backup thành công (B3): **volume thấp**, giá **giữ vững trên vùng hỗ trợ mới**, và sau đó **tiếp tục được đẩy lên**.

#### Phase E — Xu hướng ngoài phạm vi (Markup)

- Giá phá vỡ hoàn toàn trading range, vượt kháng cự, vào uptrend dài hạn; di chuyển thanh thoát vì mọi chướng ngại đã được dọn ở Phase C (Slide B3).
- Trong Phase E có thể hình thành các vùng **tái tích lũy** nhỏ (grid) và backup liên tiếp. Ví dụ Apple: rất nhiều lần tích lũy nhỏ và backup trong suốt quá trình tăng, **tất cả các lần backup thành công đều có volume kiệt** — tính phân dạng (fractal), áp dụng được từ khung ngày đến khung tuần (B3).
- Từ Phase E có thể hình thành một trading range mới — tái tích lũy hoặc phân phối (B3).

### 4.7 Schematic #1 và Schematic #2

| | Schematic #1 | Schematic #2 |
|---|---|---|
| Đặc điểm | **Có Spring**: cú phá giả xuống dưới đáy pha A/B trước khi đảo chiều (mô hình "3 đáy", đáy 3 thấp hơn đáy 1–2) | **Không có Spring**: nhịp test ở Phase C **không chạm tới mức thấp nhất** của cấu trúc — thường vì cầu mạnh, các nhà giao dịch lớn mua mạnh nên giá không giảm thêm được (Slide B4); bài giảng mô tả: giá chỉ đi ngang trong pha C rồi bật lên — dạng này **khá thường gặp, khoảng 40%** (B3) |
| Độ khó | Dễ nhận diện hơn | **Khó hơn:** không đánh giá được hành động rũ bỏ → mất một điểm tự tin; mua ở LPS thì luôn nghi ngờ giá có quay lại tạo Spring không; dấu hiệu sức mạnh đầu tiên thường bị bỏ lỡ |
| Điểm mua | POE #1 sau Test of Spring; POE #2, #3 như bảng ở mục 4.8 | **Cơ hội mua khả thi duy nhất là ở BUEC** (Slide B4); tức là chờ giá phá hẳn lên trên các đỉnh cũ của range, tạo vùng backup và xác nhận breakout thành công — giá cao hơn nhưng an toàn hơn nhiều (B4) |
| Rủi ro nếu mua sớm | — | Mua khi giá mới nhích lên trong range: nếu sau đó giá giảm tạo Spring thật thì bị kẹt trong vị thế lỗ "tiến thoái lưỡng nan" — cắt cũng dở mà giữ cũng dở (B4) |

**Biến thể mô hình đáy** (B8 Q&A, Q&A 06/08): 2 đáy (double bottom, hai đáy gần ngang nhau — ứng với schematic #2), 3 đáy (đáy 3 là Spring — schematic #1), 3 đáy thấp dần kiểu nêm giảm (three-drive) rồi phá nêm, vai-đầu-vai ngược. **Điều quan trọng là hành vi giá và volume tại các đáy** (volume vừa phải, cạn dần ở các lần test), không phải độ chính xác hình học: "linh hoạt trong hình dạng, cứng nhắc trong logic cung–cầu". Cấu trúc chuẩn bị của Ichimoku (KT06) ứng với cả hai schematic (DC 28/08) — xem [mục 7.8](#c7).

### 4.8 Điểm vào lệnh (POE) trong cấu trúc tích lũy — bảng thống nhất

Các buổi mô tả POE hơi khác nhau về cách gọi; bảng dưới gộp lại *(ghi chú tổng hợp)*:

| POE | Vị trí | Điều kiện | Stop-loss ban đầu | Tỷ trọng gợi ý |
|---|---|---|---|---|
| **#1** | Phase C — sau **Test of Spring** thành công | Test volume thấp; giá **vượt đỉnh của nhịp Test** (kháng cự nhỏ của cú test) | Dưới đáy Spring (thấp hơn một chút, không đặt sát) | 30–40% vị thế dự kiến |
| **#2** | Đầu/giữa Phase D — **LPS / pullback về vùng Backup** | Giá đã vượt kháng cự cũ (JAC), điều chỉnh về với volume thấp và giữ được; vị thế #1 **đang có lãi** | Kéo toàn bộ stop lên dưới đáy mới nhất của Phase D (đáy LPS) | 30–40% |
| **#3** | Cuối Phase D — **bứt khỏi vùng Backup** | Sau backup, giá đi ngang dạng nêm/chữ nhật với **volume cạn dần** rồi phá lên; nên kiểm tra footprint vượt tường sell limit tốt, không bị bán chặn đầu (DC 10/08) | Kéo toàn bộ stop lên dưới vùng backup (hoặc hòa vốn/mức có lãi) | Phần còn lại |

(B3, B4, B8, Slide B8, DC)

**Ba nguyên tắc chốt của Wyckoff** (B3): **không mua ở Spring** (bắt đáy); **không mua ngay nến breakout đầu tiên**; **ưu tiên Backup thành công với volume thấp**. Theo buổi 6: **"bắt đáy Test, không bắt đáy Spring"** — bắt đáy Test có stop-loss rất logic (dưới đáy nến Test), còn bắt đáy Spring là "mò kim đáy bể", không biết cắt lỗ ở đâu (B6).

**Đánh đổi giữa chờ và vào sớm** (DC 21/08): chờ giá vượt đỉnh theo đúng Wyckoff thì tỷ lệ thất bại thấp nhưng stop-loss xa hơn; dùng footprint bắt đáy nhịp Test thì stop-loss gần hơn nhưng tỷ lệ thất bại cao hơn. Mức rủi ro còn phụ thuộc thị trường chung đang tốt hay xấu.

Ví dụ trả lời trên kênh lớp:
- Học viên đã lỡ các điểm vào phía dưới (VNM): chờ điểm break tiếp theo (BUEC); nếu vẫn muốn mua ngay thì chỉ mua thử khối lượng nhỏ, thất bại là thoát ngay. Một khi đã bứt phá trên khung lớn như W thì giá chạy rất mạnh, **đừng vội mua ở điểm không an toàn chỉ để rẻ được vài giá** (DC 29/07).
- Gia tăng SAB/VNM sau khi vượt đỉnh: cần **vài phiên BU để hấp thụ**; chỉ gia tăng khi giá breakout lên khỏi vùng BU (POE #3) (DC 08/08, 10/08).

### 4.9 Ví dụ phân tích thực tế trong buổi 3–4

| Mã | Quan sát | Kết luận lúc đó |
|---|---|---|
| **TCH** | Nhịp giảm nhanh, rồi nhịp hồi mạnh hơn các nhịp hồi trước kèm volume tăng — có thể là AR | Chưa có Spring, JAC, backup → chỉ quan sát (B4) |
| **KBC** | TR lớn chứa các TR nhỏ bên trong | Chưa có Spring rõ; chờ thêm (B4) |
| **NVL** | Phân phối kéo dài nhiều năm; các cú breakout gần đây bị bán ngược xuống | Chưa có tín hiệu mua (B4) |
| **VND** | Vài nến dạng spring nhưng thiếu test | Chưa nên vào (B4) |
| **SSI** | Nến rút chân giống spring nhưng chưa rút lại vào range | Chưa đủ điều kiện (B4) |
| **PNJ** | Sự kiện bất ngờ; mới chỉ có stopping volume, chưa có tích lũy | Không nên tham gia (B4) |
| **SAB** | Volume tập trung ở đáy, profile chữ D (hấp thụ); có CHoCH, spring, retest nhưng nhịp đẩy đầu tiên thất bại vì volume bán còn lớn; đang hình thành vùng hấp thụ mới | Điểm mua #1 nếu breakout khỏi vùng hấp thụ mới; #2 nếu breakout đỉnh range rộng hơn (B4) |
| **Apple 2008–09** | SC → AR → ST → nhiều tháng đi ngang, biên độ hẹp dần, volume cạn | Minh họa trọn Phase A–B (Slide B3) |

### 4.10 Cấu trúc PHÂN PHỐI — hình ảnh phản chiếu

| Tích lũy | Phân phối (tương ứng) | Ý nghĩa trong phân phối |
|---|---|---|
| PS | **PSY** — Preliminary Supply | Lực cung đầu tiên xuất hiện sau sóng tăng dài |
| SC | **BC** — Buying Climax | Đám đông mua cuồng nhiệt nhất; nến tăng spread rộng, volume đột biến (thường kèm tin tốt) |
| AR | **AR** — Automatic Reaction | Nhịp giảm tự động sau BC, xác định biên dưới sơ bộ |
| ST | **ST** | Test lại vùng BC |
| UA (pha B) | **UT** — Upthrust | Cú tăng phá đỉnh thất bại, đóng cửa thấp |
| Spring (pha C) | **UTAD** — Upthrust After Distribution | Phá giả lên trên đỉnh range, hy vọng cuối cùng trước khi sập — dụ đám đông FOMO mua đuổi |
| SOS / JAC | **SOW** — Sign of Weakness | Nhịp giảm mạnh xuyên xuống biên dưới |
| LPS / BUEC | **LPSY** — Last Point of Supply | Nhịp hồi yếu, volume thấp về vùng vừa bị phá — điểm bán cuối |
| Creek | **Ice** — "lớp băng mỏng" | Ngưỡng hỗ trợ mà thị trường từng tôn trọng |

**Lưu ý thuật ngữ:** ở phân phối không dùng JAC và BUEC mà dùng **SOW, LPSY** — ý nghĩa tương đồng, một bên cho accumulation, một bên cho distribution (DC 27/07).

**Break the Ice** (DC 27/07, B7): nến **xuyên phá mạnh qua lớp băng** (ngưỡng hỗ trợ cứng) và **phải được xác nhận bởi volume lớn** — ví dụ nến đỏ dài có volume **gấp đôi SMA20**. Break the Ice thành công xác nhận chuyển sang xu hướng giảm. Người không phân tích được Wyckoff thấy "băng mỏng" lại tưởng là "hỗ trợ cứng" và bắt đáy — thường đi rất xa.

**Phân phối không phải lúc nào cũng có UTAD.** Ví dụ VN-Index cuối 2022 (B3): có BC, AR, UTAD rồi giảm mạnh; áp dụng cứng nhắc "chờ UTAD" có thể khiến bán quá muộn — đôi khi phân phối xong là sập luôn. Vì vậy **cảnh giác với volume cực lớn ở vùng đỉnh** là tối quan trọng.

**Các case phân phối trong khóa học:**

| Mã | Dấu hiệu phân phối | Nguồn |
|---|---|---|
| **IMP** | Nhiều nến xanh dài vượt kháng cự với volume 3–4 lần trung bình (tưởng breakout) → thực chất là BC → AR → chuỗi UTAD thất bại → giá lao dốc; hình dạng còn giống cốc-tay cầm nhưng là bẫy | B4 |
| **DGC** | CHoCH từ tăng sang giảm; profile phân phối kép; các nỗ lực tăng (UT) thất bại, volume tập trung ở vùng cao; giá bị POC đẩy xuống liên tục; **Break the Ice** bằng nến đỏ mạnh volume lớn; các nhịp hồi sau chỉ là **tái phân phối** (volume ở trên, không tích lũy ở dưới) → vùng cấm bắt đáy | B7 |
| **FPT** | Volume lớn ở nửa trên vùng đi ngang; các pha phá giả lên trên VAH thất bại; lúc đầu giá ở trên VAH rất lâu, về sau **thời gian dưới VAL ngày càng dài** → lực bán mạnh dần | B7 |
| **HPG** | Phân phối kéo dài với khối lượng lớn, có Break the Ice rõ ràng → mở vị thế Core mới rất nguy hiểm | B7 |
| **MWG** | Phá range đồng loạt cả TR lớn và TR bé (TR bé là vùng BU của TR lớn); nến đỏ dài xuyên ngưỡng 75 với volume gấp đôi SMA20 = Break the Ice; đã vào phase E markdown → đừng nghĩ đến bắt đáy, chờ CHoCH trở lại | DC 27/07 |
| **SHS** | Sau nhịp giảm có nhịp phục hồi nhưng **không có stopping volume ở đáy**; các nến tăng có volume rất lớn tập trung ở vùng giá cao của nhịp hồi → phân phối, **không phải Spring** | Q&A |
| **VHM** | Vùng đỉnh lịch sử; nhiều nến stopping volume; nến tăng đóng cửa thấp với volume lớn; footprint cho thấy bán chủ động rất lớn ở đỉnh | Q&A |
| **VCB, KLB** | Nến tăng volume cực lớn ở đỉnh (tái phân phối); **người bán sốt ruột**, không chờ giá lên lại đỉnh cũ mà sẵn sàng bán thấp hơn ngay khi giá vừa hồi | Q&A |
| **BID** | Trong TR 2024–2026 có 3 sóng tăng lớn với volume rất lớn (CO tận dụng hưng phấn để phân phối); phân phối xong rớt mạnh với volume thấp (tay to rời bỏ); nhịp hồi hiện tại volume nhỏ, không tích lũy; nếu tiếp cận đáy range lần nữa với volume yếu rồi thủng đáy thì khả năng sập sâu rất cao | DC 11/08 |

<a id="c4-13"></a>
### 4.11 Bài toán khó nhất: TÁI TÍCH LŨY hay PHÂN PHỐI?

Đây là "chén thánh" của Wyckoff; ngay cả người học lâu năm vẫn nhầm (B1, B3). Giai đoạn đầu (CHoCH, Phase A, B) của một range phân phối và một range tái tích lũy **rất giống nhau**; khác biệt nằm ở phần sau (Phase C–D–E) (DC 08/08). Người lạc quan sẽ đọc ra Spring/Test/Phase D; người bi quan sẽ đọc ra UTAD — chỉ người **đọc đúng volume đi kèm biến động giá** mới đúng, và đây là lúc VSA/VPA phát huy tác dụng (DC 23/08).

| Tiêu chí | Nghiêng về TÁI TÍCH LŨY | Nghiêng về PHÂN PHỐI | Nguồn |
|---|---|---|---|
| Volume khi giá rơi về hỗ trợ / nhịp điều chỉnh | **Giảm dần, cạn kiệt** (hấp thụ) | **Tăng, nổ lớn** | Slide B1, Slide B3, B5 |
| Biên độ nhịp điều chỉnh | Hẹp | Rơi biên độ lớn | Slide B1 |
| Kiểu giảm | Từ tốn, "kiểu creek" | Giảm mạnh, dứt khoát | DC 08/08 |
| Hình dạng VP của range | Volume dồn **nửa dưới** (b) | Volume dồn **nửa trên** (P) | B2, DC 13/07 |
| Delta/màu profile | Mua chủ động nằm ở nửa dưới range | Bán chủ động nhiều ở đỉnh (và đáy) range | DC 15/07 |
| Hành vi phe bán | Bình tĩnh; người mua gom ở vùng thấp, không vội đẩy giá | **Sốt ruột**, chấp nhận bán thấp hơn ngay khi giá vừa hồi | Q&A (KLB, VCB) |
| Nến tăng volume đột biến kèm tin tốt ở đỉnh | Không có | Có — "bình phong" để xả | B1, Q&A |
| Sự kiện ở pha C–D | Spring, Test volume thấp, SOS/JAC, BUEC | UTAD, SOW, LPSY, Break the Ice | B3, B7 |
| D-POC / Value Area | Dời lên theo giá | Không dời theo, hoặc tụt; thời gian dưới VAL tăng dần | B6, B7 |
| Đáy nhịp giảm | Có stopping volume/hấp thụ | Không có stopping volume | Q&A (SHS) |
| Ví dụ trong khóa | STB (B5): nhịp điều chỉnh biên độ và thời gian lớn hơn các nhịp trước nhưng **volume rất nhỏ** (chưa phải Buying Climax), phía trên chưa có volume phân phối → nghiêng về tái tích lũy | TCB (DC 08/08): các nhịp giảm mạnh chứ không kiểu creek, VP phía sau "ghê ghê", giá ở dưới Kumo cả W và D → đánh giá 40/60 | |

**Không vẽ dự báo một chiều.** Với STB (B5 Q&A), giảng viên đưa 3 kịch bản: (1) giảm tạo Spring rồi tăng; (2) hấp thụ tại chỗ rồi backup đi lên; (3) tạo Upthrust trước rồi mới giảm tạo Spring hoặc backup. "Có 3 kịch bản A, B, C; chờ thêm manh mối để xem kịch bản nào xảy ra, rồi lên kế hoạch tương ứng."

### 4.12 Mục tiêu giá và thời điểm thoát

- Cách cổ điển là dùng **Point & Figure** để đo chiều dài vùng tích lũy (nguyên nhân) rồi chiếu lên (kết quả). Giảng viên cho rằng độ chính xác không cao nên **không khuyến khích** (B5 Q&A).
- Thay vào đó: **chừng nào chưa thấy phân phối thì cứ giữ; khi thấy vùng phân phối (volume lớn, giá chững lại) thì mới thoát.** "Xu hướng tiếp diễn cho đến khi có bằng chứng ngược lại rõ ràng" (B5).
- Cổ phiếu tích lũy và tăng kéo dài hàng năm thì nếu phân phối cũng phải diễn ra **hàng tháng**, không thể trong vài ngày → nhà đầu tư nhỏ lẻ có đủ thời gian quan sát để thoát mà không cần đoán đỉnh (B5, ví dụ STB).
- "Đánh theo Wyckoff thì đừng nhìn mấy nhịp lên xuống vài phiên, vài tuần. Tích lũy/phân phối xảy ra trong nhiều năm tháng. Một khi đã xảy ra thì đừng tiếc nuối — đi tìm những mã đang tích lũy dài hạn, khả năng ăn bằng lần. Đừng tham mấy phần trăm bèo bọt, rủi ro cao, lợi nhuận thấp" (DC 11/08).

### 4.13 Checklist ôn tập Wyckoff (slide B3)

- 4 sự kiện cốt lõi của Phase A? → **PS → SC → AR → ST**.
- Dấu hiệu hấp thụ thành công ở Phase B? → **biên độ giá thu hẹp dần + khối lượng cạn kiệt**.
- Không vào lệnh ở đâu? → ngay nến đâm thủng đáy (Spring — chưa có xác nhận); ngay nến breakout vượt kháng cự (chưa có Backup).
- Điểm bóp cò an toàn nhất? → Phase C: chờ **Test of Spring** với volume cạn; Phase D: chờ **Back-up (BU/LPS)** với volume thấp.
- "Smart Money không bao giờ đẩy giá mù quáng. Họ luôn kiểm định lại nguồn cung trước khi khai hỏa."

---

<a id="c5"></a>
## Chương 5 — VSA/VPA: đọc từng dấu vết khối lượng

> Nguồn chính: B4, slide B4, Q&A 06/08; bổ sung từ B5 và DC. "Chúng ta đã nhìn khu rừng. Bây giờ ta soi từng chiếc lá" (Slide B4). Khối lượng là yếu tố **không thể thiếu** để xác nhận các sự kiện và pha của Wyckoff (B4).

### 5.1 Ba trường phái và chữ "spread"

| | VSA — Volume Spread Analysis | VPA — Volume Price Analysis |
|---|---|---|
| Tác giả | Tom Williams, Gavin Holmes (TradeGuider) | Anna Coulling |
| Loại biểu đồ | Bar chart **HLC** (không có giá mở cửa) | **Nến Nhật** OHLC |
| "Spread" nghĩa là | Cả thanh, từ High đến Low | **Thân nến** (Close − Open); cả cây gọi là range |
| Ưu điểm | Gọn | Tách được thân và bóng → giàu thông tin hơn; giảng viên ưa dùng hơn |

Cả ba đều phát triển từ Wyckoff theo hướng đi sâu vào nến. **Quan trọng là hiểu bản chất, đừng bám tên gọi** (B4, Slide B4).

### 5.2 Giải phẫu cây nến

- Nến Nhật có **7 thành phần**: Mở, Cao, Thấp, Đóng, bóng trên, bóng dưới, thân (spread) (Slide B4).
- Hình dung nến là **trận kéo co**: điểm bắt đầu là giá mở, điểm kết thúc là giá đóng; quãng giằng co tạo ra bóng; bên nào kéo được giá đóng về phía mình thì thắng phiên (B4).
- **Thân nến** cho biết ai thắng tạm thời; **khối lượng** cho biết chiến thắng đó có bền không (Slide B4). Thân rộng = tâm lý áp đảo (cần volume xác nhận); thân hẹp = thiếu quyết đoán.
- **Bóng dưới dài** (thân nhỏ ở trên): áp lực bán ban đầu bị lực mua hấp thụ — "vết sẹo" của phe bán cạn kiệt; kèm volume tăng thì có trọng lượng đảo chiều (Slide B4).
- **Bóng trên dài** (shooting star): phe mua đẩy lên nhưng không giữ được, phe bán tràn vào. Bóng trên + volume lớn = áp lực bán mạnh; không có volume thì tín hiệu yếu hơn. "Nếu bóng dưới là hy vọng, bóng trên là cảnh báo" (Slide B4).

### 5.3 Khối lượng luôn là tương đối

- **Không có con số tuyệt đối** nào gọi là volume cao hay thấp; phải so sánh theo ngữ cảnh, và backtest/điều chỉnh cho từng thị trường, từng mã (Slide B4, Q&A).
- **Cách so:** liếc sang trái — so nến hiện tại với **5–20 nến trước đó** trong cùng khung thời gian là đủ; đánh giá bằng mắt thường nhanh hơn mọi chỉ báo (Slide B4).
- **SMA20 của volume** là cái neo tham khảo: ví dụ vượt **khoảng 2 lần SMA20** thì gọi là volume cao (Q&A). Nếu thị trường đang "ngủ đông" (volume nền rất thấp) thì chỉ cần nhỉnh lên đã là bất thường.
- Ba mức thực dụng: **nhỏ** (bé hẳn so với xung quanh) · **trung bình** (bằng xung quanh) · **lớn** (vọt hẳn lên) (Q&A).
- **Chỉ báo volume nhiều màu** (VSA): chỉ tô màu cột volume để dễ thấy bất thường — tím (cao nhất) → đỏ → cam → xanh lam → xám (thấp nhất). Màu tím không tự động nghĩa là tốt hay xấu; nó chỉ báo "**có chuyện bất thường**", việc của bạn là điều tra đó là sức mạnh hay suy yếu (Q&A).
- Vì sao volume quan trọng: như một phiên đấu giá — ít người tham gia thì giá dễ bị thao túng, kém tin cậy ("đấu giá trong căn phòng trống"); nhiều người tham gia thì giá phản ánh đúng cung cầu. "Khối lượng là **máy phát hiện nói dối**" — dòng tiền thông minh tạo được sóng giá ngắn hạn nhưng không giấu được khối lượng lớn họ tạo ra (B4, Slide B4).

### 5.4 Ma trận Nỗ lực – Kết quả: Xác nhận hay Bất thường

Trong VPA chỉ tìm **hai trạng thái**: **Xác nhận** (Validation — nỗ lực tương xứng kết quả) hoặc **Bất thường** (Anomaly — nỗ lực và kết quả mâu thuẫn) (Slide B4).

| | **Volume thấp** (nỗ lực nhỏ) | **Volume cao** (nỗ lực lớn) |
|---|---|---|
| **Nến rộng** (kết quả lớn) | ⚠️ **BẤT THƯỜNG — "kết quả lớn từ nỗ lực nhỏ"** · Chuyển động thiếu thực chất, không được dòng tiền xác nhận; dễ là **fakeout** để dụ người mua (hoặc bán) rồi quay đầu quét stop · Ở vùng đỉnh: cú tăng "hụt hơi", đám đông còn đẩy nhưng tay to đã đứng ngoài · Footprint thường cho thấy vùng giá cao gần như không có giao dịch lớn (Slide B4, Q&A) | ✅ **XÁC NHẬN** · Dòng tiền lớn tham gia, xu hướng có "nhiên liệu", có thể giữ lệnh · ⚠️ Ngoại lệ: nến tăng dài với volume **quá lớn** (gấp nhiều lần SMA20) **ở vùng đỉnh** → Buying Climax/phân phối (mục 5.5) |
| **Nến hẹp** (kết quả nhỏ) | ✅ **XÁC NHẬN (yếu)** · Thiếu quan tâm tự nhiên, chuyển động yếu không do dòng tiền lớn · Sau một nhịp di chuyển mạnh: **cạn cung / cạn cầu** (mục 5.7) | ⚠️ **BẤT THƯỜNG — "nỗ lực lớn, kết quả nhỏ"** · Có một **bức tường** hấp thụ toàn bộ lực đối diện: ở đỉnh là tường bán (phân phối), ở đáy là tường mua (tích lũy) · Chính là **Stopping Volume** (đáy) hoặc **Climax** (đỉnh) · Thời thuật toán: bức tường có thể là rất nhiều lệnh nhỏ liên tục, không nhất thiết một lệnh khổng lồ (B4, Q&A) |

"Xem thị trường như vụ án pháp y: nỗ lực ≠ kết quả → có điều gì mâu thuẫn → cần điều tra" (Slide B4). Khi volume và spread "cãi nhau", thường volume nói thật (B4).

**Bài thực hành (Slide B4):** nến thân hẹp (đóng gần mở, ở nửa trên), bóng dưới rất sâu, khối lượng cực cao. → (1) Phe bán bị áp đảo, phe mua xuất hiện đỡ giá; (2) thân hẹp + volume khổng lồ là **bất thường** — dấu hiệu hấp thụ; (3) Smart Money đang **gom** lực bán của đám đông.

### 5.5 Nghịch lý màu nến — Sức mạnh nằm trong nến giảm, điểm yếu nằm trong nến tăng

| Định kiến đám đông | Sự thật theo Wyckoff/VSA |
|---|---|
| Nến xanh dài, volume cực lớn = tốt → mua | **Ở vùng đỉnh**: tổ chức lợi dụng hưng phấn (thường kèm tin tốt) để **phân phối** → **SOW** (điểm yếu) ẩn trong nến tăng |
| Nến đỏ dài, volume cực lớn = xấu → bán | **Ở vùng đáy**: tổ chức lợi dụng hoảng loạn (thường kèm tin xấu) để **gom** → **SOS** (sức mạnh) ẩn trong nến giảm |

**Lý do:** tổ chức nắm khối lượng quá lớn, không thể mua/bán trong thị trường èo uột; họ cần đám đông giao dịch sôi động để "giấu" lệnh. Một lượng mua đẩy giá lên không thể tự sinh ra khối lượng khổng lồ nếu không có lượng bán tương ứng — ai đủ sức bán ra hàng chục triệu cổ phiếu trong một nhịp tăng? Chỉ có tay to (B4, B5 Q&A, Slide B4).

**Công thức kiểm tra nhanh** (B4): *volume đột biến + đỉnh cũ = nghi phân phối; volume đột biến + đáy cũ = nghi tích lũy.* Đừng mua đuổi nến xanh khổng lồ mà trước đó không có tích lũy nền. Ví dụ IMP ở [mục 4.10](#c4).

**Volume tăng lành mạnh vs bất thường** (B5 Q&A): tăng lành mạnh là volume nhích lên vừa phải so với lúc cạn (phe mua vẫn hấp thụ tốt, CO chưa xả); tăng bất thường là volume vọt quá lớn so với mặt bằng (ví dụ một nến xanh rất đẹp với khoảng 20 triệu cổ phiếu) — thường là lúc tay to tranh thủ tin tốt để xả.

### 5.6 Stopping Volume và Climax

- **Stopping Volume (SV)** — định nghĩa chuẩn của giảng viên (DC 08/08): sự kiện xảy ra **sau một nhịp dài** (tăng hoặc giảm) đang chạy đều đều với volume trung bình, **đột nhiên có volume lớn nhảy vào** ngược chiều — một lực lượng lớn vào cuộc chặn xu hướng. Ở đáy xu hướng giảm: nến volume rất lớn, thường biên độ hẹp hoặc rút chân → cầu hấp thụ. Ở vùng đỉnh: nến xanh dài kèm volume gấp nhiều lần SMA20 → cung được tung ra ồ ạt hấp thụ lực mua hưng phấn — **rất nguy hiểm**, tuyệt đối không mua đuổi, nghĩ đến chốt lời dần (Q&A). Sau SV, xu hướng thường chững lại hoặc đảo chiều.
- **Phân biệt:** một cây nến **bứt phá lên khỏi trading range** với volume lớn thì **không gọi là SV**. Việc cần làm là quan sát sau nến breakout có vùng nến hấp thụ trên đỉnh range không, có duy trì được không (không bị đánh tụt vào trong range, nến breakout không bị "kill") (DC 08/08, VNM).
- **Selling Climax / Buying Climax:** nến biên độ rộng, volume đột biến, đánh dấu kết thúc xu hướng — xem bảng sự kiện ở [Chương 4](#c4).
- **Hai cách gọi cao trào (B4):** Wyckoff gọi vùng đỉnh là *Buying Climax* (nhìn từ phía đám đông đang mua cuồng nhiệt), vùng đáy là *Selling Climax*. Anna Coulling gọi ngược lại theo góc nhìn dòng tiền lớn (ở đỉnh người bán lớn đang bán dồn dập; ở đáy người mua lớn đang hấp thụ). Hai cách chỉ là hai góc nhìn của **cùng một hiện tượng**; điều quan trọng là **ai đang chuyển giao cổ phiếu cho ai**.

### 5.7 Cạn cung và cạn cầu

| | Cạn cung (No Supply) | Cạn cầu (No Demand) |
|---|---|---|
| Bối cảnh | Nhịp điều chỉnh trong xu hướng tăng, hoặc cuối một đợt điều chỉnh/Test ở hỗ trợ | Nhịp hồi trong xu hướng giảm, hoặc vùng kháng cự |
| Hình dạng | Nến giảm **thân ngắn** (doji, spinning top) + **volume cực nhỏ** | Nến tăng **thân ngắn** + **volume rất nhỏ** |
| Ý nghĩa | Người bán không còn muốn bán — cung đã cạn → cơ hội tham gia cùng xu hướng chính | Người mua không còn hứng thú mua lên — cầu đã cạn → phe bán sắp trở lại |

- Tín hiệu cốt lõi là **nến thân ngắn + volume thấp**; **màu nến không quan trọng, vị trí xuất hiện mới quan trọng** (Q&A).
- Nhắc lại trên kênh lớp: sau khi test cạn cung, sự kiện xác nhận là **nến xanh vượt lên khỏi đỉnh cục bộ** (đỉnh xuất phát của nhịp test) (DC 20/08, TCX).

### 5.8 "Giá giảm + volume thấp" có hai nghĩa ngược nhau

Một học viên thắc mắc Quy luật Cung–Cầu và VPA có mâu thuẫn không; giảng viên xác nhận cách giải thích sau là đúng (DC 19–20/07):

| Tình huống | Chẩn đoán | Hệ quả |
|---|---|---|
| **Spread rộng** + volume thấp + **chưa có CHoCH** (đang trên đường giảm) | **Không có cầu / cầu rỗng**: bên mua rút lui, bên bán chỉ cần khối lượng nhỏ đã đẩy giá giảm mạnh | **Xấu — xu hướng giảm tiếp diễn.** Cung–cầu và VPA đồng thuận |
| **Spread hẹp / rút chân** + volume thấp **tại hỗ trợ của trading range** + **đã có CHoCH** | **Cung cạn**: CO mang một ít hàng ra test (đủ để giá "nháy bảng" cho nhỏ lẻ bán theo); ai đẩy xuống tiếp sẽ gặp người mua nhảy vào → rút chân | **Tốt — bài Test thành công**, chuẩn bị tăng |

Nguyên tắc phân biệt: **đã có CHoCH chưa?** CO chỉ Test khi giá đã đi ngang trong trading range (từ Phase C trở đi); không ai test trên đường giảm.

### 5.9 Sức khỏe xu hướng qua chuỗi nến

| Chuỗi nến | Đọc là |
|---|---|
| Uptrend: nến xanh rộng dần, **volume tăng dần**, đỉnh sau cao hơn | Khỏe — nỗ lực và kết quả song hành |
| Downtrend: nến đỏ rộng dần, **volume tăng dần**, đáy sau thấp hơn | Giảm khỏe — cung mạnh |
| Giá tạo đỉnh cao hơn nhưng **volume giảm dần** | Phân kỳ âm — lực cầu cạn, cảnh báo suy yếu |
| Giá tạo đáy thấp hơn nhưng **volume giảm dần** | Áp lực bán yếu đi, có thể chuẩn bị đảo chiều |
| **Volume tăng nhưng biên độ nến hẹp dần** | Lực đối kháng lớn đang chặn |

(B4, Slide B4.) Phân kỳ volume–spread là cảnh báo sớm; hãy kết hợp đa khung trước khi quyết định. Ví dụ VN30F1M (DC 14/08): sau 2 nến có volume gấp 2 lần MA20 là một nhịp lao mạnh với volume tăng dần — "đúng sách giáo khoa".

### 5.10 Quy trình 3 bước phân tích VPA

VPA làm ngược với top-down thông thường: bắt đầu từ cái ngay trước mắt rồi lùi ra (B4, Slide B4):

| Bước | Tầm nhìn | Câu hỏi |
|---|---|---|
| **1. Vi mô (Micro)** | 1 nến + nến liền trước | Nến này là xác nhận hay bất thường? |
| **2. Vĩ mô (Macro)** | Cụm 4–8 nến | Tín hiệu nhỏ hay biểu hiện của điểm dừng xu hướng? Đang hồi kỹ thuật hay phân phối? |
| **3. Toàn cục (Global)** | Toàn bộ khung thời gian | Vị trí so với hỗ trợ/kháng cự, trading range, cấu trúc thị trường |

Ví dụ (B4): sau nhịp giảm dài, nến cuối là nến xanh volume đột biến — nhưng nếu **chưa có tích lũy** thì vẫn chưa mua; chờ range hình thành, có Spring, Test rồi mới vào.

> Lưu ý thứ tự: quy trình VPA 3 bước là cách *đọc một biểu đồ*; còn thứ tự *dùng công cụ* của cả hệ thống vẫn là bối cảnh lớn trước (VP, Wyckoff) rồi mới đến VSA và Footprint *(ghi chú tổng hợp)*.

### 5.11 Nhịp Test và khái niệm "Kill"

- Sau Spring, giá rút lên rồi **phải có nhịp Test lại vùng đáy với volume thấp**. Test volume thấp, giá không thủng đáy cũ → thành công → có thể vào khi giá **vượt đỉnh của nhịp Test** (B4).
- Sau breakout khỏi trading range, phe mạnh cũng test lại kháng cự cũ (nay là hỗ trợ). Test volume thấp → an toàn; **test volume lớn → thất bại**, phe mạnh phải tái tích lũy hoặc hủy chiến dịch (B4).
- **Tiêu chí một phiên/nhịp Test (DC 21/07):** (1) volume nhỏ so với cú giảm trước đó; (2) giá bật lên lại, **vượt qua đỉnh kháng cự ngắn hạn/cục bộ vừa hình thành**. Quá trình test ít khi diễn ra trong một phiên.
- **"Kill" (B5 Q&A):** để một nhịp hồi thành sóng tăng thật, phải có nến **"giết chết" (vượt qua) đỉnh của cây nến đỏ phát động** — cây nến lao mạnh xuống vùng hỗ trợ. Không vượt được thì chỉ là hồi kỹ thuật (người bắt đáy vào nhưng lực yếu) → **bull trap**. Ví dụ VN-Index: các nhịp hồi ngày 2/7, 8/7, 16/7 đều không vượt nổi các nến đỏ giảm trước đó (DC 21/07).
- Nếu giá xuyên đáy nhưng rút chân lên ngay, vẫn có khả năng là phá vỡ giả và giá sẽ hồi lên để test lại (B5 Q&A).
- Hãy tập thói quen: sau bất kỳ Spring hay Breakout nào, tự hỏi **"Đã có Test chưa? Test volume ra sao?"** (B4).

### 5.12 Tổng kết chu kỳ theo lăng kính VPA

VPA mô tả 4 pha tương tự Wyckoff; trong mỗi pha, **bất thường giữa volume và spread** cảnh báo chuyển pha: đang giảm mạnh mà xuất hiện nến hẹp volume cao → có thể chuyển sang đi ngang; đang đi ngang mà xuất hiện bất thường → có thể bắt đầu xu hướng mới (B4).

### 5.13 Nhận diện bán giải chấp (call margin)

Biểu hiện thường thấy (DC 20/07): đầu phiên tương đối bình thường, volume vừa phải; **cuối phiên, thường từ khoảng 14h, đột nhiên bị bán sàn rất nhiều**. Tổ chức nếu phân phối sẽ làm từ từ, không dại bán sàn quyết liệt vì chính họ chịu thiệt; hiện tượng này thường do công ty chứng khoán bán giải chấp cho khách hàng — họ chỉ quan tâm thu hồi vốn. Khi nghi ngờ, cần xem cả bộ nến và footprint (DC 22/07).

### 5.14 Ví dụ trọn vẹn: VN30F1M khung 30 phút (B4)

1. Xuất hiện **Stopping Volume** (volume lớn, nến hẹp) → **SC** (bán tháo) → **AR** → **ST** thành công (thấp hơn SC nhưng volume thấp) → hình thành trading range nhỏ.
2. **Spring** rút vào trong range → **JAC** rất rõ → **backup volume thấp**.
3. **Điểm mua #1:** khi giá phá đỉnh của nhịp test/backup (cũng là LPS). **Điểm mua #2:** khi giá phá đỉnh AR của toàn range (breakout thật).
4. **Stop-loss:** ban đầu dưới đáy test; sau đó dời lên dưới đáy LPS.
5. **Bối cảnh:** khung tuần có dấu hiệu phân phối → nhịp tăng này chỉ là sóng hồi trong phân phối — cơ hội cho người đánh phái sinh, không phải để giữ dài. → *Khung lớn xác định bối cảnh, khung nhỏ căn điểm vào.*

### 5.15 Lỗi thường gặp khi dùng VPA

| Lỗi | Sửa |
|---|---|
| **Phụ thuộc robot/phần mềm quét nến** | Máy tìm được nến bất thường nhưng không hiểu bối cảnh; chỉ dùng để sàng lọc, quyết định cuối do người phân tích (B4, Slide B4) |
| **Săn con số tuyệt đối** ("volume > XX% mới là cao") | VPA là so sánh tương đối với các nến bên trái (B4) |
| **Hành động ngay khi thấy pin bar hay Upthrust** | Đó chỉ là cảnh báo sớm; cần nến xác nhận tiếp theo và cấu trúc Wyckoff; "một nến chưa tạo nên xu hướng" (B4) |
| **Thiếu kiên nhẫn, all-in ở tín hiệu đầu tiên** | Chờ các nến xác nhận; phân tích đủ 3 bước (Slide B4) |
| **Để màu sắc quyết định** (nến xanh = tốt, nến đỏ = xấu; cột volume tím = tín hiệu) | Luôn hỏi "câu chuyện đằng sau cây nến này là gì?" (Q&A) |

---

<a id="c6"></a>
## Chương 6 — Order Flow: Footprint, Delta, Cumulative Delta

> Nguồn chính: B5, B6, B7 và slide; bổ sung nhiều ví dụ số liệu từ DC. Footprint là "phim X-quang" của cây nến: nhìn bên ngoài là một người khỏe mạnh, phim chụp cho thấy xương có thể đang gãy (B5).

### 6.1 Vì sao cần Footprint

- Nến Nhật chỉ cho biết O, H, L, C và tổng volume. Ta có thể phán đoán qua spread và volume nhưng rất dễ nhầm — một nến xanh dài volume lớn vẫn có thể là điểm yếu (B5).
- **Footprint** giữ cây nến ở giữa, kèm các con số hai bên cho biết **khối lượng bán chủ động và mua chủ động tại từng mức giá** trong cây nến đó (B5).
- Lượng thông tin gấp hàng chục nghìn lần biểu đồ thường — đó là lý do các nền tảng phải giới hạn số mã theo dõi hoặc số nến tính toán (B6, DC 22/08).

### 6.2 Thứ tự bất biến — Footprint luôn là bước CUỐI

| Buổi | Lớp | Tầm nhìn |
|---|---|---|
| B2 | Volume Profile | Cả khu rừng, cả chu kỳ dài |
| B3 | Wyckoff | Một vùng trading range: tích lũy hay phân phối? |
| B4 | VSA/VPA | Vài cây nến trong vùng đó |
| B5 | Footprint | Bên trong một cây nến |

- **Tuyệt đối không đảo thứ tự** (B5). Một tín hiệu mua cực đẹp trên footprint vô nghĩa nếu nó nằm trong vùng phân phối khung lớn. "Nếu không có góc nhìn vĩ mô, Footprint chỉ giúp bạn **chết chính xác hơn**" (B5).
- **Nến M30 luôn là bước cuối cùng** — để kích hoạt lệnh sau khi mọi tiêu chí khác đã đạt; phân tích W và D trước. Nếu khung lớn không phù hợp để mua (ví dụ giá đã ở vùng cao, lợi thế R:R kém) thì phân tích M30 "không có giá trị gì cả" (DC 10/08, 16/09).
- Không lạm dụng footprint để bắt đáy cổ phiếu cơ sở; tín hiệu ngắn hạn này rất tốt cho **phái sinh** hoặc để **trading hạ giá vốn** (B5).

### 6.3 Giá đảo chiều khi nào — ba nguyên nhân

| Giá **tăng** cho đến khi… | Giá **giảm** cho đến khi… |
|---|---|
| 1. Người mua không còn muốn mua → **cạn cầu** | 1. Người bán không muốn bán ở giá thấp nữa → **cạn cung** |
| 2. Người mua hết sức mua → **cạn cầu** | 2. Người bán đã bán hết hàng → **cạn cung** |
| 3. Người mua bị người bán lấn át → **tường Sell Limit hấp thụ cầu** | 3. Người bán bị người mua lấn át → **tường Buy Limit hấp thụ cung** |

(Slide B5.) Trường hợp 1–2 (**cạn kiệt**) và trường hợp 3 (**tường chặn**) cho ra cùng một kết quả trên nến — giá không đi tiếp — nhưng **hàm ý giao dịch khác hẳn**. Footprint giúp phân biệt ([mục 6.13](#c6-12)).

### 6.4 Chủ động và thụ động trên sổ lệnh

- **Người mua chủ động** trả đúng giá người bán đang chào (ask); **người bán chủ động** bán ở giá người mua đang đặt (bid). Họ muốn vào/ra vị thế **ngay**, không muốn chờ (Slide B5).
- **Mỗi giao dịch có đúng một bên chủ động và một bên thụ động.** Ví dụ bên trái có 1.433 lô bán chủ động nghĩa là ở mức giá đó có 1.433 lô mua thụ động đã đặt sẵn (B5).
- **Người tham gia thụ động thường là tổ chức**: giá quá rẻ thì họ bước vào mua mọi thứ, giá quá cao thì bán càng nhiều càng tốt. **Con số khổng lồ bên bán chủ động ở mức giá thấp, hoặc bên mua chủ động ở mức giá cao**, thường là dấu hiệu tổ chức đang đứng phía thụ động (Slide B5).
- "Bạn không tham gia một buổi học về giao dịch. Bạn đang tham gia một buổi học về **tâm lý**" (Slide B5).

### 6.5 Đọc một thanh Footprint

```
        BÁN CHỦ ĐỘNG │ GIÁ  │ MUA CHỦ ĐỘNG
        (Bid, trái)  │      │ (Ask, phải)
       ──────────────┼──────┼──────────────
                 120 │ 20.9 │ 45
                 310 │ 20.8 │ 980   ← đọc chéo: Ask 20.8 (980) so với Bid 20.7 (240)
                 240 │ 20.7 │ 1100     980 ≥ 3 × 240 → mất cân bằng MUA
                 600 │ 20.6 │ 850
                1433 │ 20.5 │ 0     ← mua chủ động = 0 ở đáy: tường Buy Limit chưa thủng
       ──────────────┴──────┴──────────────
       (số liệu minh họa, đơn vị lô)
```

| Quy ước | Nội dung | Nguồn |
|---|---|---|
| **Bên trái** | Khối lượng **bán chủ động** (khớp ở giá Bid) tại mỗi mức giá — "tiền của phe gấu đang tấn công" | B5, Slide B7 |
| **Bên phải** | Khối lượng **mua chủ động** (khớp ở giá Ask) — "tiền của phe bò đang tấn công" | B5, Slide B7 |
| **Màu** | Xanh = mất cân bằng nghiêng về mua; đỏ = nghiêng về bán | B5 |
| **Vệt vàng** | **COT** — mức giá có tổng khối lượng lớn nhất trong nến | B5 |
| **Đơn vị** | Số **lô**; với cổ phiếu Việt Nam phải **nhân 100** để ra số cổ phiếu (ví dụ 77k lô = 7,7 triệu cp) | DC 27/07 |
| **Đọc chéo** (diagonal) | So **Bid của dòng dưới** với **Ask của dòng trên** để đo độ hung hãn của phe mua so với phe bán; đo mức chênh để đánh giá sức đẩy | Slide B7 |
| **Imbalance** | Khối lượng một bên **vượt trội ≥ 300%** so với bên đối ứng (theo đọc chéo) | Slide B7 |
| **Stacked Imbalance** | **Từ 3 mức giá liên tiếp** trở lên cùng mất cân bằng về một phía | B5, Slide B5, Slide B7 |

> ⚠️ Bản tóm tắt buổi 7 (`bai7.md`) ghi ngược: "Bid (trái) = người mua chủ động". Slide buổi 5 và buổi 7 đều ghi **cột trái (Bid) = lệnh bán chủ động đã khớp; cột phải (Ask) = lệnh mua chủ động đã khớp**. Tài liệu này theo slide (xem [Phụ lục E](#pe)).

### 6.6 Delta

- **Delta = Tổng mua chủ động − Tổng bán chủ động** trong một cây nến (B5).
- Delta dương lớn: phe mua áp đảo; âm lớn: phe bán áp đảo; gần 0: cân bằng, giằng co (B5).
- Delta giúp thấy "ẩn số" bên trong nến: một nến trông cân bằng (doji) nhưng delta âm lớn → lực bán chủ động đang mạnh, khả năng giảm cao hơn. Delta dự báo ổn định hơn chỉ nhìn thân nến (B6).
- **Bất thường cần chú ý** (Slide B5, DC 17/09):
  - Giá tăng gặp kháng cự nhưng **delta âm** → bất thường.
  - **Delta dương rất lớn mà giá không vượt lên được** → **cung hấp thụ** (Limit Sell chặn ngọn).
  - **Delta âm lớn (bán chủ động ép xuống) mà giá vẫn giữ được vùng cao** → **cầu hấp thụ** (Limit Buy kê đỡ quyết liệt).
- Theo dõi **sự biến đổi** của delta qua các nến (lớn → nhỏ → đảo dấu) để thấy tâm lý đám đông thay đổi (B5).

### 6.7 COT (Commitment of Traders — mức giá cam kết nhiều nhất)

COT là mức giá trong nến mà khối lượng giao dịch của cả hai bên nhiều nhất — "bản doanh" của trận chiến trong nến đó (B5, Slide B5).

| Vị trí COT | Giá đóng cửa | Đọc là |
|---|---|---|
| **Gần đáy nến** | Đóng cao | Người mua **thụ động** vào mạnh ở giá thấp, sẵn sàng mua mọi nguồn cung — **tường Buy Limit** → sức mạnh |
| **Gần đỉnh nến** | Đóng thấp | Người bán thụ động mạnh ở giá cao hấp thụ lực mua rồi đẩy giá xuống — **tường Sell Limit** → điểm yếu |
| **Ở giữa nến**, hai đầu volume nhỏ | — | **Cân bằng**/hấp thụ |

Ví dụ VN30F1M (B5, Slide B5): phiên 6/7 COT nằm trên cao nhưng nến đóng thấp, delta chuyển từ dương mạnh sang âm → áp lực bán, vùng tường sell từ khoảng 2012 trở lên; ba phiên 7–8–9/7 thể hiện cân bằng (COT giữa nến, hai đầu volume nhỏ và cân bằng); khi giá đi xuống, khối lượng giảm và lượng bán thụ động giảm → người bán không còn muốn bán mạnh. Nhiều nến có đặc điểm "COT cao + delta âm + đóng thấp" ở vùng đỉnh → khả năng tạo đỉnh và điều chỉnh cao.

### 6.8 Điểm yếu trong nến tăng, sức mạnh trong nến giảm — nhìn bằng footprint

- **SOW trong nến tăng** (người bán thụ động): nến xanh kéo lên đỉnh, phía trên **mua chủ động dày đặc nhưng giá không lên nữa** → vô số lệnh bán thụ động (tổ chức) đã treo sẵn, hấp thụ toàn bộ lực mua của đám đông → phân phối, thường ở đỉnh (B5).
- **SOS trong nến giảm** (người mua thụ động): nến đỏ giảm mạnh, ở vùng thấp nhất **bán chủ động rất dày nhưng giá không giảm được nữa** → lực mua thụ động mạnh (Buy Limit của tổ chức) hấp thụ bán tháo → tích lũy. Đây là cơ chế của Spring được phơi bày chi tiết nhất (B5).

### 6.9 Tường Buy Limit, số 0 và "người cuối cùng"

- **Người mua bước vào (tường Buy Limit):** con số **bán chủ động ở dòng dưới cùng lớn hơn con số bên trên nó** → người bán vẫn bán chủ động nhưng người mua đã đặt mua nhiều ở đáy. Bình thường trong xu hướng giảm, số bán chủ động ở đáy nến nhỏ (chưa có người mua mạnh, hoặc người bán không muốn bán thấp) (Slide B5).
- **Số 0 bên mua chủ động ở mức giá thấp nhất** (ví dụ Vinamilk ở 20.5): chỉ có bán chủ động khớp, không hề có mua chủ động → giá bán Limit chưa bao giờ xuống được mức đó → **tường Buy Limit chưa thủng**, "bức tường tuyệt đối" (B5, Slide B5).
- **Con số lớn bất thường ở mức thấp** = hoạt động mua của tổ chức sẵn sàng hấp thụ mọi nguồn cung → thường chặn đà giảm ít nhất trong ngắn hạn; khi giá quay lại test mức thấp đó và không phá được → sức mạnh (Slide B5).
- **Con số nhỏ ở cực trị** (nhất là sau các con số lớn) = **người mua cuối cùng (ở đỉnh) hoặc người bán cuối cùng (ở đáy) đã bỏ cuộc** → thị trường hết lực và quay đầu (Slide B5).

### 6.10 Mất cân bằng xếp chồng (Stacked Imbalance)

- Hình thành khi giá lao đi rất nhanh qua 3 mức giá trở lên, một phía áp đảo hoàn toàn — những người muốn giao dịch ở đó **không kịp khớp** (B5).
- Khi giá quay lại đúng vùng đó, những người "lỡ tàu" nhảy vào để hoàn tất giao dịch dang dở → vùng trở thành **hỗ trợ/kháng cự**. Thông thường giá quay lại vùng stacked imbalance **trước khi tiếp tục hướng cũ**; vị trí test thường nằm ngay vùng đó (B5, Slide B5).
- Ứng dụng: dùng làm vùng đặt lệnh chờ khi giá hồi về; làm mốc đặt stop-loss vi mô; khi thấy 3 dòng footprint xanh đậm xếp chồng kèm volume lớn → ưu tiên setup mua theo xu hướng — "họ nuốt hết lệnh cản, đó là vùng họ bảo vệ" (B5, B7, Slide B7).

### 6.11 Trapped Traders (người bị mắc kẹt)

- Là người mua gần đỉnh (FOMO) hoặc bán gần đáy (hoảng loạn), rồi thị trường đảo chiều và họ bị lỗ; thường là người mua/bán **cuối cùng** của một đợt di chuyển (Slide B5).
- Khi quyết định chấp nhận lỗ, họ phải thoát bằng **lệnh Market** (không thể thong thả chờ Limit) → hành động cắt lỗ của họ trở thành **nhiên liệu** đẩy giá đi xa hơn theo hướng ngược lại. Xu hướng có thể bắt đầu khi trader bị kẹt bị rung lắc hất ra (B5, Slide B5).
- Dấu hiệu kỹ thuật (Slide B7): **cụm volume cực lớn ngay tại râu nến**, nến sau đó rút chân/đuôi và đóng sát thân — đám đông bị bỏ lại. Đừng vội theo đám đông; quan sát phản ứng giá đóng cửa.
- Tìm được trapped traders thường có cơ hội giao dịch ngắn hạn tốt; nó không nhất thiết báo hiệu kết thúc xu hướng dài hạn nhưng xác định được bước ngoặt ngắn hạn (Slide B5). Ví dụ phái sinh: thị trường phá qua hỗ trợ, người mua trước đó bị kẹt hoảng loạn Market Sell → cơ hội Short (B5).

### 6.12 Vùng hấp thụ (Absorption)

- Tổ chức có tiền lớn và tầm nhìn dài thường **không** vào bằng lệnh Market; họ xây vị thế ở nơi khối lượng lớn được giao dịch mà thị trường không bị ảnh hưởng nhiều — **mức hấp thụ** (Slide B5).
- Nhận diện: **COT gần ngang nhau giữa các nến**, **delta nhỏ** dao động quanh 0, volume lớn tập trung giữa và nhỏ dần về hai đầu (giống chữ D) (B5, Slide B5).
- Các xu hướng chính không bắt đầu ngay; chúng thường xuất hiện **sau một thời gian hấp thụ**. Khi sự hấp thụ cạn kiệt, giá di chuyển tự do theo hướng người chủ động (Slide B5).
- **Khó biết ai hấp thụ ai khi nó đang diễn ra.** Chỉ kết luận khi thấy tín hiệu ở rìa (Spring/Upthrust) và dấu hiệu **một bên cạn kiệt** — như hai đô vật ghì nhau, chân ai bắt đầu run thì người đó sắp thua (B5).
- Để di chuyển thị trường ra khỏi một vùng giá trị cần lệnh khối lượng lớn — nhỏ lẻ không đủ tài chính để làm điều đó trong thời gian dài (Slide B5).

<a id="c6-12"></a>
### 6.13 CẠN KIỆT hay TƯỜNG CHẶN — phân biệt để hành động đúng

| | **Cạn cầu** (bị từ chối) | **Tường Sell Limit** (bị chặn) |
|---|---|---|
| Footprint ở vùng giá cao | Khối lượng **rất ít**, đặc biệt mua chủ động nhỏ; delta từ dương lớn về 0 hoặc âm nhỏ; các bước giá volume thấp trên đỉnh | Mua chủ động **vẫn rất lớn** nhưng giá bị đẩy lui; volume lớn mà giá đứng im hoặc đi lên rất chậm |
| Bản chất | Không còn người FOMO mua lên; giá chạy không vướng nhưng thiếu cầu. CO **chưa** cung mạnh — đang chờ tin | **CO quyết định ra hàng**: người mua FOMO nhiều nhưng bị tường sell cản |
| Hàm ý | Có thể giảm nhẹ về vùng dưới để tái tích lũy cho nhịp sau | Cần thời gian hấp thụ; nếu hấp thụ không nổi và bên bán tăng áp lực, chấp nhận bán thấp (bán chủ động với imbalance đỏ xếp chồng) → khả năng giảm sâu. Phe mua vẫn đông nên thường có **cú phản công test lại** |
| Hành động (người đang giữ hàng) | **Giảm nhẹ tỷ trọng**, chờ giá về vùng tái tích lũy thì mua lại = trading hạ giá vốn | Cân nhắc **thoát vị thế / giảm mạnh tỷ trọng** nếu tường không bị hấp thụ |
| Hành động (người muốn short phái sinh) | Có thể short ngay — đối thủ đã hết xăng | Cẩn trọng; chờ cú phản công lên, **chỉ short khi cú phản công thất bại** (biến thành cạn cầu) |

(B5, DC 10/08, DC 18/09.) Chiều ngược lại tương tự: **cạn cung** vs **tường Buy Limit**.

**Tường thủng = cơ hội.** Khi quan sát thấy tường sell bị xuyên thủng (giá bật lên khỏi tường, đóng cửa cao) → người muốn bán đã bán xong → cơ hội mua (DC 19/08, VNM vùng 63).

**Ví dụ tương phản (DC 10/08):** SAB và VNM cùng tiếp cận kháng cự đỉnh range, nhìn nến Nhật thì giống nhau. Footprint cho thấy **VNM bị bán chặn ở vùng 63** (tường sell limit → cần thời gian hấp thụ), còn **SAB bị từ chối** (không ai chịu mua cao hơn dù người bán không chặn mạnh → cầu đẩy yếu, cần thấy cầu vào mạnh).

**Nến rút chân "đẹp" nhưng nguy hiểm (DC 16–17/09, DGW):** nến rút chân (hanging man) có delta âm lớn và **volume phình to ở đuôi nến** (lượng bán rất lớn), nhưng khi giá rút lên đỉnh thì **volume teo tóp** → phe mua chỉ kê lệnh giá thấp để đỡ/cover tạm thời, không sẵn sàng trả giá cao hơn. Khi phía trên bị từ chối do cạn cầu, bên bán sẽ ép xuống retest vùng cầu; nếu limit buy ở dưới không còn thì đáy bị xuyên thủng nhanh. → **Hấp thụ ở đáy chỉ là điều kiện cần; muốn đi lên bền phải có cầu chủ động tiếp diễn.** Nhìn mẫu nến Nhật thì dễ bị lừa; nhìn footprint thì thấy rõ.

### 6.14 Unfinished Business (giao dịch chưa hoàn tất)

- **Định nghĩa trên slide (B7):** cả Bid và Ask đều có khớp lệnh tại **đỉnh (hoặc đáy)** của nến → cuộc đấu giá chưa hoàn tất, thị trường có xu hướng quay lại "sửa lỗi".
- **Diễn giải trong bài (B7) và trên kênh lớp (DC 16/09):** vùng đang giao dịch rất sôi động (volume lớn) thì bị gián đoạn đột ngột — ví dụ người bán ngừng bán đột ngột vì nhận ra có tường Buy Limit — nên giá thường quay lại vùng đó để "hoàn thành nốt công việc".
- **Ứng dụng:**
  - Làm **mục tiêu chốt lời** ngắn hạn cho lệnh lướt sóng — đặt TP trước khi thị trường quay lại trám vùng dang dở (Slide B7).
  - **Không mở vị thế mới ngay dưới chân** một vùng Unfinished Business — rủi ro bị hút về rất cao (Slide B7).
  - Đừng bắt đáy ngay nhịp đầu; thường có nhịp **retest vùng đó để cạn cung**, đó mới là điểm vào an toàn hơn (volume ở đáy 2 thấp hơn hẳn đáy 1) (B7).
- **Ví dụ MBB (DC 17/09):** vùng 1 — Unfinished Business, hấp thụ cung nhưng chưa xong; vùng 2 — giá retest vùng 1 và cạn cung → bật lên; vùng 3 — Unfinished Business, hấp thụ cầu chưa xong; vùng 4 — retest vùng 3 bị từ chối, cạn cầu → điều chỉnh về retest vùng 1; vùng 5 — đang diễn ra, chưa có kết luận.
- **Ví dụ VN30F1M khung D (DC 16/09):** ngày 14/8 bị từ chối gần 1860 với volume khá cạn (717 bán chủ động / 363 mua chủ động); lần retest volume gần như cạn kiệt (100/79) → cạn cung; ngày 14/9 vùng bị từ chối vẫn còn volume rất lớn (5661/2719) → Unfinished Business; ngày 16/9 vùng bị từ chối phía mua (138/1189). Hai kịch bản: (A) giá về test vùng 14/9 và bị từ chối lần nữa với cạn cung → khả năng sóng tăng rất cao; (B) retest vùng 16/9 cạn cầu, rồi về vùng 14/9 và phá qua với volume lớn → khả năng sóng giảm cao. "Chúng ta không phải thầy bói."

### 6.15 Trật tự thường thấy khi giá đảo chiều (checklist 4 bước)

| Bước | Dấu hiệu footprint | Ý nghĩa |
|---|---|---|
| 1 | Người mua lớn xuất hiện với lệnh mua **thụ động** lớn ở giá thấp → **khối lượng bán chủ động tăng vọt ngay đáy nến** | Dòng tiền lớn lộ diện |
| 2 | Lượng bán chủ động ở các nến sau **suy giảm** | Cung bị hấp thụ hết (cạn cung) |
| 3 | Mua chủ động tăng, đẩy giá nhanh → **imbalance / stacked imbalance** | Phe mua mạnh lên |
| 4 | Giá quay lại **kiểm định vùng mất cân bằng** với khối lượng bán chủ động nhỏ | Cạn cung — **điểm vào lệnh** |

(Slide B5, B5 case STB.) Chiều bán ngược lại. Và luôn kết hợp Wyckoff để biết đây là cú hồi trong xu hướng lớn hay chỉ là một nhịp ngắn (B5). **Tình huống vào lệnh mua điển hình** (Slide B5): lệnh bán chủ động rất thấp, lẻ loi ở đáy nến, tiếp theo là lượng mua chủ động tăng mạnh gây mất cân bằng xếp chồng.

### 6.16 Bar Delta và Cumulative Delta (CVD)

| | Bar Delta | Cumulative Delta |
|---|---|---|
| Định nghĩa | Delta của một cây nến | Delta **cộng dồn** qua nhiều nến |
| Tính chất | Nhiều nhiễu, phản ánh biến động cục bộ ("sóng vỗ bờ") | Mượt, cho thấy dòng chảy bền bỉ của Smart Money ("dòng hải lưu") |

(B6, Slide B6.)

**Cài đặt trên TradingView (Q&A):** tìm chỉ báo **"CVD - Cumulative Volume Delta"**, đặt **Anchor Period = Week** (cộng dồn delta theo tuần).

**Hai cách quan sát (B6):**
1. **Bar delta trên khung ngày:** tìm phân kỳ — giá tạo đáy thấp hơn nhưng delta âm của ngày đó nhỏ hơn.
2. **Cumulative delta theo tuần:** làm mượt dữ liệu, phân kỳ rõ hơn — ví dụ tuần giảm mạnh có delta âm rất lớn, tuần giảm sau đó delta âm rất nhỏ → lực bán suy yếu.

**Phân kỳ CVD — "radar phát hiện hấp thụ" (Slide B6, Slide B7):** giá tạo **đáy thấp hơn** (hoảng loạn, Market Sell) nhưng CVD tạo **đáy cao hơn** → lực mua thụ động đang hấp thụ; khi lực bán cạn, giá bật mạnh.

**Cảnh báo quan trọng:**
- **Phân kỳ delta "lơ lửng giữa không trung" là nhiễu.** Thấy phân kỳ giữa Value Area (không có LVN/D-POC/hỗ trợ cứng) mà bấm mua → giá xuyên thủng, stop bị quét. Chỉ dùng khi giá **chạm ranh giới vĩ mô** (LVN, hỗ trợ cứng) và phân kỳ xuất hiện (Slide B6).
- **Không dùng phân kỳ delta ở vùng giá cao** để bắt đáy (B6).
- Khi thấy phân kỳ ở ranh LVN: **giảm kích thước vị thế** bắt đáy, chờ xác nhận hấp thụ qua footprint/CVD, sau đó mới mở vị thế có quản trị rủi ro chặt (Slide B6).

### 6.17 D-POC xác nhận breakout

- **D-POC (Daily POC)** là mức giá có giao dịch lớn nhất trong phiên (B8 Q&A).
- Khi giá breakout lên: **D-POC giữ nguyên hoặc dịch lên cao** → áp lực bán ở vùng cao không lớn, lực mua vẫn áp đảo → tốt. **D-POC tụt xuống dưới** (vùng volume lớn nằm thấp) → lực mua yếu, có thể chỉ là upthrust (B8 Q&A).
- Kết hợp **stacked imbalance** để tăng độ tin cậy (B8 Q&A).
- Ví dụ IDC (DC 17/09): quan sát cách D-POC di chuyển lên phía trên và các vùng giá bị từ chối. Ví dụ VN30F1M (DC 08/09): vùng 1995 bị từ chối, D-POC rơi từ vùng 1990 về 1960, delta âm mạnh hơn trong 3 phiên liên tiếp → người bán chủ động ép xuống → tâm lý nghiêng về bi quan.

### 6.18 Phái sinh VN30F1M, chỉ số và basis

- **VN-Index và VN30 là chỉ số tổng hợp**, không có dữ liệu mua/bán chủ động như mã thật nên **không có footprint**; trader quan sát **hợp đồng tương lai VN30F1M** thay cho chỉ số (DC 27/07). VN30F1M thể hiện **trạng thái tâm lý của thị trường chung** (DC 14/08).
- VN-Index hiện bị méo do tỷ trọng vốn hóa lớn của một nhóm cổ phiếu, nên xem chỉ số chỉ mang tính tham khảo; quan trọng nhất là view chính xác từng mã (DC 31/07).
- **Basis dương trong nhịp giảm không có nghĩa là "không đáng ngại"** (DC 12/09). Hai trường hợp khác hẳn nhau:
  1. *Cơ sở rơi nhanh hơn phái sinh (bẫy trễ nhịp):* cơ sở bị bán tháo đột ngột, phái sinh chưa kịp chiết khấu; ngay sau đó phái sinh thường "rơi bù" về sát cơ sở → ai ôm long dễ bị quét.
  2. *Dòng tiền lớn kỳ vọng hồi phục:* chỉ khi thị trường giảm về vùng hỗ trợ quan trọng, cơ sở ngừng bán tháo và phái sinh có dòng tiền chủ động mua kê đỡ (tường buy limit, delta dương, hấp thụ hết lệnh short) thì basis dương mới mang ý nghĩa tích cực.
  - Basis luôn có xu hướng bị kéo về 0, nhất là gần ngày đáo hạn. Phải soi cùng **order flow/delta** và **cấu trúc thị trường (xu hướng nến ngày, D-POC)**.

### 6.19 Ví dụ đọc footprint bằng số liệu (DC 17/09, MBB khung M30)

- Bối cảnh (khung D): MBB điều chỉnh về tiếp cận vùng mây Kumo (khoảng 19.5) sau nhịp tăng phá mây với tín hiệu Sanyaku Kouten; chưa ai biết giá sẽ retest thành công hay thủng mây → đặt kịch bản.
- Chi tiết (M30), 5 vùng: vùng 1–2–3 lực bán còn mạnh (các con số bên trái còn lớn). So cặp chéo vùng 4 và 5: tại mức **19.65** có **14.548 lô bán chủ động** (≈1.454.800 cp), trong khi tại **19.6** chỉ còn **54 lô** (5.400 cp) → một **tường Buy Limit** rất lớn ở 19.65 bị thủng nhẹ, giá tụt qua được rất ít rồi lập tức có lệnh mua lớn khác đẩy ngược lên; sau đó giá không quay lại 19.6 nữa và đóng cửa ở vùng cao.
- Hai cách tìm điểm vào ở bước chi tiết: nến M30 (nhanh nhưng dễ xác định nhầm, sớm quá) và nến D (chính xác hơn).

### 6.20 Công cụ

| Công cụ | Ghi chú |
|---|---|
| **VNOrderFlow** | Website footprint do giảng viên và nhóm phát triển, cấp miễn phí cho học viên; ban đầu ~68 mã, kế hoạch mở rộng 178 mã thanh khoản tốt; có **Scanner** quét nến bất thường/mẫu hình VSA trên nhiều mã (chọn khung, ngày; "View on chart"); mỗi tài khoản chỉ dùng 1 thiết bị; đang phát triển scanner phân kỳ MACD (B5, B6, Q&A, DC) |
| **NinjaTrader** + add-on | Nền tảng nước ngoài xem footprint (Forex, vàng…); setup phức tạp (B5) |
| **stockmap.vn** | Học viên có dùng chỉ báo footprint ở đây (DC 01/08) |
| **TradingView** | Volume Profile (VPVR, VPFR), chỉ báo CVD |

**Cách dùng Scanner đúng:** chỉ là "radar"/"máy dò kim loại" để khoanh vùng — dùng **sau cùng**, khi bối cảnh vĩ mô (Volume Profile, Wyckoff) đã được xác nhận; ưu tiên quét khung lớn (Daily, 30 phút) để giảm nhiễu; tín hiệu trên khung D thường mạnh hơn (B6, Q&A, DC 03/08). Nếu cổ phiếu đã ở vùng tăng mạnh, tín hiệu mua M30 chỉ có nghĩa là "**chưa cần vội bán**" (DC 16/09).

### 6.21 Case study Order Flow

| Case | Diễn biến | Bài học |
|---|---|---|
| **Vinamilk** (B5) | Đáy nhịp giảm: COT sát đáy; ở giá thấp nhất có bán chủ động lớn mà mua chủ động = 0 (tường Buy Limit cuối cùng); các nến sau bán chủ động teo dần, giá nhích lên, delta xanh | Chuỗi cạn cung kinh điển → đảo chiều |
| **Hòa Phát** (B5) | Có tín hiệu hấp thụ ở đáy (delta âm lớn đột biến, có người mua) nhưng giá vẫn giảm tiếp | Thiếu **vùng tích lũy thật**; mua chỉ trong 2–3 nến là "bắt dao rơi", những người mua đó thành trapped traders. **Không bao giờ dùng footprint đơn độc** |
| **STB** (B5) | Quy trình 4 bước tìm điểm mua bằng footprint; nhưng bối cảnh ở vùng đỉnh | Dù tín hiệu đẹp, bối cảnh là đỉnh thì đánh ngắn, chốt nhanh khi tường sell xuất hiện |
| **MWG** (DC 27/07) | Nến break the ice 22/7: vùng đáy nến 20/7 volume dày, rút chân lưng chừng, delta −27k (cung ≫ cầu) = "băng mỏng"; vùng break có imbalance xếp chồng, bên phải nhỏ hơn nhiều bên trái (bán hoảng loạn); đáy nến 22/7 volume dày nhưng chưa cạn cung | Footprint xác nhận Break the Ice |
| **VNM** (DC 27/07) | Khung 15M: mua chủ động tốt, delta xanh suốt ngày; nến cuối bán chủ động gần cạn (16 lô so với 64 lô mua) | Footprint hấp dẫn nhất trong ngày |
| **SSI** (DC 11/09, 16/09) | 11/09: bán mạnh, delta âm nặng, POC dồn về đáy nến ngày → chỉ quan sát; 16/09 khung 30M: delta chuyển dương → ví dụ tốt để mua | Chờ delta đảo chiều tại vùng hợp lý |

---

<a id="c7"></a>
## Chương 7 — Hệ thống tích hợp: thiết kế điểm Khai hỏa

> Nguồn chính: B6 và slide B6, slide B7; bổ sung Q&A và DC. "Các buổi trước là tiền đề. Buổi này là lúc ráp thành vũ khí hoàn chỉnh — nhìn thị trường như một nhà quản lý quỹ thực thụ" (Slide B6).

### 7.1 Ba bánh răng

| Bánh răng | Vai trò | Cho ta |
|---|---|---|
| **Wyckoff** | Bản đồ — kịch bản hành vi giá | Đang ở pha nào của chu kỳ; ưu tiên tìm Phase C → D |
| **Composite Profile / Volume Profile** | Tọa độ — giá vốn tổ chức | LVN, D-POC, HVN, vùng hỗ trợ/kháng cự cứng |
| **Order Flow** (Footprint, Delta, CVD) | Cò súng — xác nhận vi mô | Ai đang chặn lệnh, có tường Limit không, lực bán có đang bị hấp thụ không |

"Wyckoff = Bản đồ. Composite Profile = Tọa độ. Order Flow = Cò súng. Hội tụ 3 yếu tố tạo hệ thống mạnh mẽ" (Slide B6). Triết lý: **không đoán mò ý đồ của tay to, mà đọc hành động của họ qua dữ liệu** — "không đoán mò, phải nhìn thấy" (B6).

### 7.2 Quy trình Khai hỏa 3 bước

Các nguồn trình bày quy trình này theo ba cách hơi khác nhau; bảng dưới gộp lại:

| Bước | Nội dung | Câu hỏi kiểm tra | Thiếu bước này thì… |
|---|---|---|---|
| **1. Bối cảnh vĩ mô** | Xác định pha Wyckoff trên khung lớn (ưu tiên **Phase C → D**) và vị trí giá trong Composite Profile; đánh dấu ranh giới LVN, VAL/VAH, D-POC, HVN | Giá có đang ở gần giá vốn tổ chức / ranh giới vĩ mô không? Có trading range tích lũy rõ không? | **Bắt dao rơi** |
| **2. Chờ quét thanh khoản** | Tuyệt đối không mua ngay khi giá chạm vùng. Chờ **Spring** (cú đâm thủng tạo hoảng loạn, rũ weak hand) hoặc **Test** (kiểm tra lại đáy) | Đã có cú quét và nhịp Test với volume cạn chưa? | **Bị quét sớm** |
| **3. Xác nhận vi mô bằng Order Flow** | **Bắt đáy Test, không bắt đáy Spring.** Tìm: phân kỳ Cumulative Delta, dấu hiệu bẫy vị thế (trapped sellers), stacked imbalance hướng lên, tường Buy Limit cứng, delta chuyển dương, COT ở đáy | Footprint/Delta có xác nhận phe mua đã thắng không? | **Giao dịch như con bạc** |

**Hành động:** kích hoạt lệnh; stop-loss đặt **dưới râu nến Test** (hoặc ẩn sau cụm nến có trapped sellers / stacked imbalance). **Nếu cả 3 yếu tố khớp → bật lệnh; thiếu 1 yếu tố → không vào.** Kỷ luật là yếu tố quyết định kết quả dài hạn (B6, Slide B6, Slide B7; brochure KT07: "Xác định bối cảnh TR → Chờ quét thanh khoản → Bật Footprint tìm Imbalance/Absorption để khai hỏa").

> Ví von của bài giảng (B6): Bước 1 nhìn bản đồ để biết mình đang ở đâu; Bước 2 chờ đèn xanh (Test thành công), đừng vượt đèn đỏ (mua lúc đang Spring); Bước 3 nhìn gương chiếu hậu (Footprint, Delta) trước khi chuyển làn.

### 7.3 Khi nào được giao dịch breakout

Nhiều breakout thất bại vì chỉ dựa vào đường kẻ ngang, không xét POC/HVN/LVN, không có xác nhận Delta và Footprint — Upthrust của Composite Man chính là dùng breakout để hút thanh khoản rồi đảo chiều (Slide B6). **Chỉ trade breakout khi** (Slide B6):

- [ ] Đột phá vượt LVN với **POC hỗ trợ phía trong** (giá trị đã dịch lên).
- [ ] **Cumulative Delta xác nhận** lực mua bền vững.
- [ ] **Footprint** thể hiện mất cân bằng tốt và **không có tường Sell Limit ở trên**.
- [ ] **Entry sau retest** vùng thanh khoản lớn (HVN) với stop hợp lý.

Một breakout vượt vùng thanh khoản thấp mà **không có xác nhận của khối lượng và Delta** thường là false breakout (B6).

### 7.4 Bảng "Nếu… thì…" — viết sẵn trước mỗi phiên

Viết kịch bản "Nếu → Thì" trước mỗi phiên để não không phải ra quyết định khi đang căng thẳng (Slide B7).

| NẾU (tình huống) | THÌ (hành động) | Nguồn |
|---|---|---|
| Giá phá đỉnh nhưng **D-POC vẫn kẹt ở đáy** ("giá chạy, giá trị ở lại") | Bán lướt vị thế (đề phòng upthrust); giảm tỷ lệ long, kéo sát stop | Slide B7 |
| Giá thủng đáy cũ nhưng **Cumulative Delta phân kỳ dốc lên** | Tìm tín hiệu hấp thụ (absorption) và setup mua theo tổ chức | Slide B7 |
| Vị thế lướt **vi phạm ranh LVN** bảo vệ | Cắt lỗ ngay, không gộp lệnh; reset và chờ setup hợp lệ khác | Slide B7 |
| Giá lên vùng cao, **POC/VA không dời lên** theo | Bán bớt 1/2 hoặc 1/3 vị thế | B6 |
| Tiếp cận kháng cự, footprint cho thấy **cạn cầu** | Giảm nhẹ tỷ trọng; chờ về vùng tái tích lũy mua lại | DC 10/08 |
| Tiếp cận kháng cự, gặp **tường Sell Limit**, bên bán tăng áp lực với imbalance đỏ xếp chồng | Thoát/giảm mạnh tỷ trọng | DC 10/08 |
| **Tường Sell Limit bị thủng**, nến đóng cao | Cơ hội mua (người muốn bán đã bán xong) | DC 19/08 |
| Nến breakout khỏi range bị **đánh tụt vào lại range** hoặc bị **"kill"** | Tín hiệu thất bại — không gia tăng, xem xét thoát | DC 08/08 |
| Xuất hiện **phân kỳ giảm trên M30** ở chỉ số và nhiều mã | Thận trọng; có thể xuống bớt hàng, chờ nhịp điều chỉnh kết thúc rồi mua lại phần đã bán | DC 03/09 |
| Ở vùng cao xuất hiện **SV, BC, SOW, UT volume lớn** | Chốt lời từng phần | Slide B8 |

### 7.5 Nguyên tắc đặt stop-loss

| Loại | Vị trí | Ghi chú |
|---|---|---|
| **SL theo giá vốn tổ chức** | Ngay **dưới vùng HVN** (vùng giá vốn tổ chức) | Không đặt quá sát, dễ bị quét bởi nhiễu. Tổ chức "đóng đô" ở HVN; giá thủng HVN nghĩa là chiến dịch có vấn đề (B6) |
| **SL theo nến Test** | Dưới đáy nến Test | Rất logic — lý do "bắt đáy Test chứ không bắt đáy Spring" (B6) |
| **SL theo Spring** | Dưới đáy nến Spring, **thấp hơn một chút** | Không đặt sát râu (B8) |
| **SL vi mô** | Ẩn ngay sau vùng **Trapped Traders** hoặc **Stacked Imbalance** | Ngắn nhưng có cơ sở "bê tông"; phá vỡ cấu trúc vi mô = lý do hủy setup (Slide B7) |
| **Trailing** | Dời theo LPS/Backup | Chi tiết ở [mục 9.7](#c9) |

**Quy tắc hành vi:** rủi ro tối đa cho vị thế lướt 1–2% tổng vốn; không mù quáng tăng lệnh khi stop bị chọc; bị phá cấu trúc thì chấp nhận mất phần nhỏ và rời lệnh ngay (Slide B7).

### 7.6 Case tổng hợp: VNM từ khung tuần xuống footprint (B6, DC)

1. **Khung tuần (vĩ mô):** VNM trong một trading range rộng nhiều năm; các sóng điều chỉnh **chồng lấn** (overlapping) cho thấy lực cầu mạnh dần — khác với cấu trúc sóng đẩy của downtrend mạnh; giá ở nửa dưới range, sát POC → vùng quan sát mua (B6).
2. **Khung ngày (trung mô):** hình thành vùng tích lũy Wyckoff rõ; chuỗi sự kiện: nến giảm volume cao (lực mua hấp thụ) → nến giảm volume thấp (cạn cung) → **Test thành công với volume cực thấp** (B6).
3. **Footprint (vi mô):** COT ở đáy (tường buy limit); **delta chuyển từ âm mạnh sang cân bằng rồi dương** → tâm lý đã đổi (B6).
4. Sự đồng thuận giữa khung lớn (VP, Wyckoff) và tín hiệu vi mô (Footprint, Delta) cho phép vào lệnh với xác suất cao.
5. Diễn biến sau đó trên kênh lớp: nhịp tăng nhiều khả năng thuộc phase D, nhưng TR này là TR nhỏ trong TR lớn khung W (DC 29/07); nến breakout 7/8 volume lớn với vùng mua bán chủ động lớn ở đỉnh → footprint thấy có cản cứng (tường sell), không gọi là SV; Ichimoku có tín hiệu KJ2 và KM1 gần như trùng nhau → khả năng tăng cao, đồng thuận cao, nhưng muốn gia tăng thì theo **POE #3** (breakout khỏi vùng BU) và lưu ý khung W còn vùng volume lớn ở 68–70 (DC 08/08); vùng 63 có tường sell limit (DC 10/08, 14/08) và tường thủng ngày 19/08 (DC 19/08); sau đó dời SL lên đáy nến xanh dài (DC 21/09).

**Quy trình 3 bước phân tích một mã** — giảng viên minh họa bằng VNM (DC 23/08):

| Bước | Độ phân giải (TF) | Cửa sổ bối cảnh | Việc cần làm |
|---|---|---|---|
| 1. Toàn cảnh | 1W hoặc 1D | Toàn bộ các chu kỳ lớn | Hiểu bối cảnh lớn |
| 2. Giai đoạn hiện tại | 1D | Chu kỳ hiện tại | Xác định thị trường đang ở giai đoạn nào; vùng sideway lưng chừng có thể là **tái tích lũy hoặc tái phân phối** → phân tích VP, VSA/VPA để ước lượng khả năng và rủi ro. (Với VNM: khả năng tích lũy cao hơn tái phân phối) |
| 3. Nhịp sóng gần nhất | 1D và 30M/1H | Trong phạm vi TR nhỏ | Giai đoạn hiện tại đã sắp xong chưa, đã sang giai đoạn kế chưa |

Và các điều kiện để xu hướng tăng duy trì (DC 23/08): (1) giá đi lên vùng mục tiêu với volume ổn định, không quá cao, không quá thấp; (2) đến vùng kháng cự lớn sẽ có rung lắc nhưng **không được thành distribution range**; (3) sau khi hình thành vùng BU của TR lớn, giá phải tiếp tục tạo phase C/D của vùng BU; (4) có dấu hiệu nguy hiểm (phân phối mạnh, nến upthrust volume rất lớn) → giảm tỷ trọng, theo dõi; (5) ổn định lại, tiếp tục BU, có phase C/D → mua lại phần đã chốt; (6) hình thành xu hướng giảm → đóng dần vị thế.

> "Không bị thiên kiến vào bất kỳ quan điểm nào. Không tiên đoán nó sẽ đi như này như kia. Luôn quan sát diễn biến và tái đánh giá theo diễn biến mới nhất" (DC 23/08).

### 7.7 Hiểu đúng vai trò của phân tích kỹ thuật

- PTKT hiểu đúng là công cụ **đánh giá tình hình hiện tại**, rồi dựa vào dữ liệu quá khứ để **ước lượng khả năng tăng/giảm, xác suất thắng thua, mức rủi ro** — tạo lợi thế dài hạn để về lâu dài xác suất đứng về phía mình. Nó **không** phải chuyện "phán như thánh" mã này tăng mấy lần hay giảm mấy lần (DC 23/08).
- Tồn tại những phương pháp **thua nhiều hơn thắng** mà cuối cùng vẫn kiếm được rất nhiều (tinh thần KT06) (DC 23/08).
- Chốt lại câu chuyện (DC 08/08): CO nghĩ gì — ta không biết và không cần biết; ta nghĩ gì — thị trường không quan tâm; **CO làm gì — quan trọng, và may mắn là nhìn thấy được trên biểu đồ** nếu kiên nhẫn quan sát đủ lâu.

### 7.8 Kết hợp với Ichimoku (KT06), MACD và phân tích cơ bản

**Ichimoku + Wyckoff (Q&A, DC):**

| | Ichimoku | Wyckoff (KT07) |
|---|---|---|
| Bản chất | Hệ thống theo xu hướng; cho góc nhìn trực quan | Phân tích cấu trúc và hành vi dòng tiền |
| Điểm mạnh | Bắt xu hướng lớn; xác nhận xu hướng đã thực sự bắt đầu | Phát hiện **sớm** tích lũy/phân phối, cho nguyên nhân |
| Điểm yếu | Tín hiệu trễ (Tenkan cắt Kijun, Chikou cắt giá, giá vượt Kumo) | Cần kỹ năng đọc; khó khi không đúng sách giáo khoa |
| Ví von | Hệ thống dẫn đường | **Radar** phát hiện chướng ngại từ xa |

- **Cách phối hợp:** dùng Wyckoff để phát hiện sớm thay đổi hành vi và tìm vùng giá hấp dẫn; dùng tín hiệu Ichimoku để **bóp cò** — xác nhận xu hướng đã đổi (Q&A). Khi cả hai cùng kết luận (ví dụ SHB: phân phối ở đỉnh, giá dưới Kumo, Tenkan dưới Kijun, chưa có tích lũy → chưa mua), độ tin cậy rất cao (Q&A).
- Các tín hiệu Ichimoku được nhắc trong các ví dụ (theo quy ước KT06): **Sanyaku Kouten** (breakout lên khỏi Kumo), **KJ2** (retest Kijun phía trên Kumo), **KM2** (giá vượt Kumo lần đầu rồi retest Kumo và bật lên) (DC 16/09, 21/09).
- **Cấu trúc chuẩn bị** của Ichimoku (sóng N, cấu trúc Sakata, 3 đáy) ứng với cả schematic #1 và #2 của Wyckoff — Spring không bắt buộc, CO chủ động việc đó (DC 28/08).
- Nếu phải chọn một trong hai khóa: KT07, vì cho **nguyên nhân** vì sao tăng/giảm; Ichimoku cho **thấy** tăng hay giảm (DC 04/08).
- **Ichimoku cho Forex** (DC 05/08): Daily để nhìn hướng và hỗ trợ/kháng cự; H4 để phân tích cận cảnh các vùng sideway chuyển xu hướng; H1 để vào lệnh. Phân tích đúng thứ tự D → H4 → H1; D và H4 không có xu hướng thì bỏ qua, đừng xuống H1 kẻo bị thiên kiến. Dưới H1 hay nhiễu.
- **Đơn giản, tập trung:** không ôm đồm; ví dụ dùng Ichimoku và MACD là đủ, nhiều quá sẽ loạn (DC 17/09). Với cổ phiếu đã tăng mạnh (ví dụ BVH), hai vùng mua phù hợp là: khi có **phân kỳ tăng (bullish regular divergence)**, hoặc khi có tín hiệu **KM2** — rồi mới xuống M30 tìm nến tín hiệu (DC 16/09).

**Phân tích cơ bản / định giá:**
- Wyckoff phân tích **độc lập** với cơ bản: nếu hai bên đồng thuận thì rất ổn; nếu không đồng thuận, CO có thể đang tận dụng tin tốt để phân phối, hoặc tin xấu để tích lũy (DC 06/08).
- Định giá cho biết **rẻ hay đắt**, không cho điểm mua/bán — "rẻ có thể rẻ hơn, đắt có thể đắt hơn". Định giá là câu chuyện vài năm; Wyckoff nói chuyện **ngay bây giờ**. Kết hợp lại: **"Rẻ và có thể rẻ hơn"** (DC 08/08).
- Dùng định giá như **bộ lọc an toàn**: loại khỏi watchlist mã có tích lũy nhưng cơ bản quá rủi ro; mã đạt thì chờ điểm mua Wyckoff và luôn có điểm cắt lỗ (DC 08/08). Chi tiết ở [mục 9.3](#c9).
- Kỹ thuật cho điểm vào; cơ bản cho niềm tin để nắm giữ (B7, ví dụ SAB với câu chuyện cổ đông chiến lược).
- Khối ngoại: chỉ tham khảo — "Tây to khác Tây nhỏ"; lúc khối ngoại giao dịch lớn thì họ kéo thị trường, lúc èo uột thì dòng tiền nội dẫn dắt. Điều quan trọng nhất là **hành động của tay to** (bất kể ta hay Tây, tổ chức hay cá nhân lớn) đều hiện trên biểu đồ (DC 10/08).

---

<a id="c8"></a>
## Chương 8 — Quản lý vị thế & Trading hạ giá vốn

> Nguồn chính: B7 và slide B7; bổ sung B6, B8 và DC. Mục tiêu: chuyển từ người **gồng lỗ bị động** thành **nhà quản lý vị thế chuyên nghiệp** (B7).

### 8.1 Rebalancing khác Trading hạ giá vốn

| | Rebalancing (tái cân bằng) | Trading hạ giá vốn (Cost Basis Reduction) |
|---|---|---|
| Làm gì | Đưa **tỷ trọng các tài sản** trong danh mục về mục tiêu (ví dụ 50% cổ phiếu A / 50% trái phiếu B; A tăng mạnh làm lệch tỷ trọng thì bán bớt A, mua thêm B) | **Mua đi bán lại trên cùng một mã** để kéo giá vốn xuống mà không đổi số lượng nắm giữ |
| Ví dụ | — | Giá vốn 50.000; bán bớt ở nhịp tăng lên kháng cự; mua lại khi điều chỉnh về hỗ trợ → số lượng không đổi, giá vốn còn ~45.000 |
| Tính chất | Thường thụ động, theo chu kỳ | Chủ động, cần phân tích kỹ thuật để tìm điểm mua/bán |

(B7.) Dùng từ nào không quan trọng bằng hiểu đúng bản chất. Ở cấp danh mục, rebalance còn bao gồm luân chuyển giữa các ngành ([mục 9.9](#c9)).

### 8.2 Không gồng lỗ, không bình quân giá xuống

- **"Khi bạn phát hiện mình đang ở dưới hố, việc đầu tiên là ngừng đào"** (Warren Buffett, dẫn trong B7).
- **Bình quân giá xuống (DCA down)** — mua thêm khi giá đang giảm để kéo giá vốn — là **bẫy tâm lý**: cố biến thua thành thắng bằng sức tiền chứ không phải bằng thông tin. Phân tích đã sai mà mua thêm thì chỉ làm lỗ lớn hơn (B7, Slide B7).
- **Nguy hiểm hơn:** bình quân giá xuống thành công vài lần tạo **thói quen**, rồi đến một sự kiện "thiên nga đen" thì cháy tài khoản (B7).
- **Case (B7):** một doanh nhân nổi tiếng dùng đòn bẩy lớn bán khống vàng khi giá vàng tăng, giá tiếp tục tăng thì bán khống thêm (chính là "bình quân" ngược chiều) → thua lỗ không xoay sở được; một mã giảm từ vùng 76–80 về gần 8 (mất ~90%) kéo dài 2023–2026 chưa hồi phục; HDC có những nhịp tăng tạo niềm tin rồi lại sập, chỉ còn khoảng 1/3 so với đỉnh. → Thị trường không quan tâm bạn là ai; sai lầm trong quản trị rủi ro dẫn tới hậu quả như nhau với tất cả.
- **Quy tắc thay thế — Scaling in:** **chỉ nhồi lệnh khi vị thế cũ đã có lãi** (bình quân giá lên), khi thị trường xác nhận xu hướng — đi theo Smart Money (B7, Slide B7).
- Cắt lỗ là **chi phí kinh doanh** như tiền thuê mặt bằng — cần thiết để tồn tại lâu dài (B7).

### 8.3 Cấu trúc vị thế: Core và Trading

| | **Core** — vị thế gốc, dài hạn | **Trading / Satellite** — vị thế linh hoạt |
|---|---|---|
| Tỷ trọng gợi ý | **~70%** (tùy khẩu vị 60–80%; có nơi dùng 50%) | **~30%** (20–30%; hoặc 50%) |
| Xây ở đâu | **Chỉ ở vùng nền giá** (tích lũy dài, pha B–C–D của Wyckoff) | Trên đường đi của cổ phiếu, tại các ranh giới thanh khoản thật |
| Hành vi | Giữ lâu, không bị chi phối bởi dao động ngắn hạn; **không bao giờ bình quân giá xuống**; không dùng để "đu đỉnh" | Mua ở hỗ trợ, bán ở kháng cự để hạ giá vốn; **stop-loss cứng** |
| Không được | — | Dùng Trading để "cứu" Core hay bù lỗ vô thời hạn |

(B7, Slide B7, B8.) Ví von: đội quân chủ lực (Core) đóng giữ thành trì, đội du kích (Trading) ra vào tập kích — du kích có thua cũng không ảnh hưởng thành trì.

**Nguyên tắc "chỉ đánh Core ở vùng nền giá" (B7):**
- Tuyệt đối không phân bổ Core khi cổ phiếu đang ở vùng giá cao. Chỉ cổ phiếu có nền tích lũy kéo dài (nhiều tháng, nhiều năm) mới đi xa khi bứt phá.
- Cảnh giác đáy chữ V — thường không bền; đáy càng dài tiềm năng càng lớn.
- **Ở vùng giá cao chỉ nên trading**; cổ phiếu không có nền thì kiên quyết không phân bổ Core; trading bị lỗ thì cắt ngay.
- Nếu chưa có vị thế, không phân bổ Core vào các trading range "rập rình" nguy hiểm (B7).

**Giữ Core khi thị trường tăng tiếp (B8 Q&A):** Core luôn giữ dài hạn — kể cả khi sau này thị trường phân phối rồi đi xuống, vì giá mua đã quá tốt và cổ tức đủ bù đắp. Nếu vừa bán 30% satellite mà giá vẫn tăng tiếp, **không mua lại ngay** vì sẽ mất lợi thế giá vốn; cứ để Core chạy. Đừng biến Core thành satellite chỉ vì tiếc một nhịp tăng.

### 8.4 Hành động trong trading range để hạ giá vốn

1. **Xác định trading range** với VAH/VAL rõ; vẽ VP theo từng nhịp sóng để hiểu bản chất range (B7).
2. **Quan sát phản ứng** tại POC, VAH, VAL: bị từ chối mạnh ở VAH/POC phía trên → có thể là điểm bán (bớt); bị từ chối ở VAL/POC phía dưới và bật lên → có thể là điểm mua (lại). Tư duy **phản ứng**, không dự đoán (B7).
3. **Chờ tín hiệu** kiểu quy tắc 80%: giá chọc thủng VAL một chút rồi bật lên (spring/shakeout) hoặc vượt VAH rồi sập xuống (upthrust) (B7).
4. **Vào khung nhỏ (M30)** để tìm điểm vào cụ thể (B7); dùng footprint xác nhận ([Chương 6](#c6)).
5. Luôn có **kế hoạch A/B** và **stop-loss** ([mục 8.8](#c8)).

**Ví dụ VN-Index (B7):** giá bị POC từ chối và không vượt qua → dấu hiệu suy yếu; cảnh báo giá có thể giảm nhanh qua vùng LVN phía dưới vì không có lực cản. Đang có hàng thì tận dụng nhịp lên xuống để hạ giá vốn; chưa có hàng thì không phân bổ Core vào vùng này.

### 8.5 Xây Core từng bước — so sánh VNM và SAB (B7)

| | **VNM** (lúc đó) | **SAB** (lúc đó) |
|---|---|---|
| Giai đoạn | Mới chuyển hành vi sau thời gian dài giảm — chuyển từ Phase A sang đầu Phase B; "cuộc chiến còn kéo dài" | Tích lũy khoảng 2 năm, profile chữ D; giá tôn trọng các biên VA; đã có **Spring** (phá đáy cũ với volume thấp rồi bật lên) và **tái tích lũy** ở phía trên |
| Tín hiệu | Volume lớn dần hình thành ở vùng đáy; nhịp hồi volume thấp; giá bắt đầu phản ứng ở VAL, POC | Volume lớn tập trung nửa dưới range; giá liên tục bị từ chối và bật lên khi chạm VAL, kể cả khi xuyên POC |
| Hành động | Vào **dần dần, số lượng nhỏ** ở dưới range; chủ động trading hạ giá vốn (bán biên trên, mua biên dưới). "Mua nhiều" chỉ khi nền đã rõ hơn | Vùng rất tốt để **bắt đầu phân bổ Core nghiêm túc (70%)**; câu chuyện cơ bản (cổ đông chiến lược) củng cố niềm tin |

### 8.6 Kịch bản hạ giá vốn khi đang giữ hàng trong xu hướng xấu — HPG (B7)

Bối cảnh: HPG đang trong pha phân phối kéo dài với khối lượng lớn, có Break the Ice rõ → **mua mới (mở Core) rất nguy hiểm**. Dành cho người **đã có hàng từ vùng giá thấp (đang lãi lớn)**:

1. Dùng phần **Trading** để tận dụng các nhịp hồi kỹ thuật: mua ở đáy nhỏ, bán ở kháng cự (POC, VAH cũ).
2. **Điều kiện vào:** trên Volume Profile thấy **cạn cung ở đáy 2** (volume thấp hơn đáy 1); vào khung **M30** và dùng footprint tìm **stacked imbalance hướng lên** sau khi cung đã cạn.
3. **Stop-loss:** ngay dưới đáy nhịp hồi. Nếu giá sập xuống dưới đó, **bán ngay toàn bộ phần vừa mua — dùng chính cổ phiếu Core đang nắm để bán**.
4. Kết quả: kiếm thêm lợi nhuận và hạ giá vốn cho phần Core, luôn ở thế chủ động.

*(Ghi chú tổng hợp: trên thị trường cơ sở Việt Nam, cổ phiếu vừa mua chưa về tài khoản ngay theo chu kỳ thanh toán, nên có sẵn hàng Core là điều kiện để cắt lỗ phần vừa mua kịp thời.)*

Tương tự với **DGC** (DC 29/07): chưa có hàng thì quan sát tiếp; đang có hàng thì có thể dùng nến M30 để trade nhanh (có stopping volume, sau đó retest đáy vừa tạo với volume thấp). Mã thanh khoản thấp thì nến M30 khó đọc hơn.

### 8.7 Khi nào giảm tỷ trọng, khi nào mua lại

| Tình huống | Hành động | Nguồn |
|---|---|---|
| Giá ở vùng cao, **POC/VA không còn được nâng lên** | Bán bớt 1/2 hoặc 1/3; giá tăng tiếp vẫn còn hàng, giá giảm đã chốt được một phần | B6 |
| **Cạn cầu** ở kháng cự | Giảm nhẹ tỷ trọng; chờ giá về vùng tái tích lũy thì mua lại | DC 10/08 |
| **Tường sell limit** + bên bán tăng áp lực (imbalance đỏ xếp chồng) | Thoát vị thế hoặc giảm mạnh tỷ trọng | DC 10/08 |
| Chạm kháng cự và **bị bán mạnh** | Không gia tăng; chốt hoặc chốt bớt 1/2 | DC 22/09 (IDC) |
| Vượt kháng cự mạnh mẽ rồi pullback; hoặc hấp thụ cung, hình thành vùng backup sát kháng cự | Mới gia tăng | DC 22/09 |
| **Phân kỳ giảm M30** xuất hiện đồng loạt | Xuống bớt hàng nếu đang nắm; chờ điều chỉnh kết thúc thì mua lại | DC 03/09 |
| Cổ phiếu bắt đầu **phân phối** | Chốt lời (không chờ mục tiêu giá cố định) | B8 |
| Cổ phiếu **tái tích lũy** | Tiếp tục giữ; có thể trading hạ giá vốn | B8 |

### 8.8 Đa kịch bản và kỷ luật cắt lỗ

- Đầu tư/trading là **xác suất**; luôn có khả năng sai. Trước mỗi quyết định phải có **ít nhất hai kịch bản**: giá lên thì làm gì, giá xuống thì làm gì (B7).
- Giá vi phạm ngưỡng kỹ thuật quan trọng đã xác định (ví dụ đáy nhịp hồi) — **dù chỉ một chút** — thì thoát ngay (B7).
- Đặt mình vào tình huống xấu nhất trước khi vào lệnh giúp quản lý kỳ vọng (B7).
- Đã lỡ mua ở vùng chưa rõ (ví dụ FPT sau break the ice, có 2 kịch bản phân phối/tích lũy): đặt cảnh báo nếu giá gãy cây nến xanh phá vỡ gần nhất; đừng gồng với hy vọng mơ hồ (Q&A).
- **Cơ hội luôn quay lại:** "Cơ hội để trading hạ giá vốn xảy ra thường xuyên, cơ hội này qua thì cơ hội khác lại đến" (DC 30/07). Và muốn trading hạ giá vốn thì phải bắt từ sớm ở vùng thấp — nếu giá đã lên cao thì không nên mua thêm (DC 30/07, HPG).

### 8.9 Ba trụ cột thành công (tổng kết B7)

1. **Tư duy như tổ chức:** phân bổ vốn rõ ràng (Core/Trading), không gồng lỗ, không bình quân giá xuống.
2. **Kiến thức kỹ thuật:** Volume Profile, Wyckoff, Footprint để đọc thị trường thành lợi thế.
3. **Thực hành liên tục:** luyện mắt và backtest **ít nhất 1 tháng**; **không học thêm chiến lược mới** trong giai đoạn luyện tập để tránh nhiễu (Slide B7).

---

<a id="c9"></a>
## Chương 9 — Quản trị danh mục chuẩn quỹ

> Nguồn chính: B8 và slide B8; bổ sung Q&A và DC. Chuyển từ "đánh lẻ từng con" sang **vận hành một hệ thống** theo quy trình top-down của QMV và khung giao dịch của Hank Pruden (học trò đời sau của Wyckoff) (B8).

### 9.1 "Nhìn lá đoán rừng" — vì sao nhỏ lẻ thất bại

| Hành vi phổ biến của nhỏ lẻ | Cách làm của quỹ |
|---|---|
| Chạy theo tin đồn, mở chart ngắn hạn và mua đuổi | Quan sát vĩ mô, xác định nhóm mạnh trước |
| Soi một mã rời rạc, bỏ qua bối cảnh | Chọn cổ phiếu trong khuôn khổ top-down, quản trị vị thế nghiêm ngặt |
| Bỏ qua rủi ro hệ thống | Tập trung vào xác suất, không phải chắc chắn tuyệt đối |

"Nhìn rừng trước, rồi soi lá" (Slide B8). Tránh sa đà vào nến M30, M15 mà quên bối cảnh vĩ mô và cấu trúc Wyckoff của cổ phiếu (B8).

### 9.2 Quy trình top-down 5 bước

| Bước | Nội dung | Công cụ | Câu hỏi |
|---|---|---|---|
| **1. Thị trường** | Thị trường chung ở pha nào: tích lũy, markup, phân phối, markdown | Wyckoff trên chỉ số; VN30F1M; phân tích vĩ mô | Thị trường ở đâu? |
| **2. Ngành** | Chọn 2–3 ngành mạnh hơn thị trường | Blackbox (so sánh ngành, beta) | Ngành nào mạnh? |
| **3. Cổ phiếu** | Trong ngành mạnh, chọn cổ phiếu dẫn dắt, đang ở vùng giá đầu tư | QMV Monitor (định giá, upside, rating) | Cổ phiếu nào mạnh và rẻ tương đối? |
| **4. Watchlist** | Review từng mã: Volume Profile, sự kiện Wyckoff, range — **nó đã tích lũy đủ để tạo sóng chưa?** | VP, Wyckoff | Đã đủ "nguyên nhân" chưa? Đã sẵn sàng bứt phá chưa? |
| **5. POE** | Tìm điểm vào bằng VSA/VPA/Footprint — **chỉ sau khi xong 4 bước trên** | VSA/VPA, Footprint | Khi nào là điểm vào an toàn? |

(B8, Slide B8.)

**Bước 1 — Thị trường:** khoảng **80% biến động cổ phiếu bị chi phối bởi xu hướng chung**; trong uptrend ~80% cổ phiếu tăng, trong downtrend rất ít mã đi ngược (B8). Không giao dịch chống xu hướng chung; phễu top-down loại các mã dễ bị ảnh hưởng khi thị trường quay đầu (Slide B8). VN-Index bị méo bởi tỷ trọng một nhóm vốn hóa lớn nên chỉ để tham khảo; VN30F1M phản ánh tâm lý chung (DC 31/07, 14/08). Phân tích vĩ mô chuyên sâu có ở các chương trình khác của QMV (B8).

**Bước 2 — Ngành (Blackbox):**
- Dùng mục "so sánh ngành" với nền là toàn thị trường; **ngành mạnh** là ngành nằm phía trên và có xu hướng vững hơn đường thị trường chung trong một chuỗi thời gian (B8).
- **Beta:** > 1 biến động mạnh hơn thị trường (tăng hay giảm đều mạnh hơn); = 1 bằng; < 1 yếu hơn. Ngành chứng khoán beta cao, tính chu kỳ cao — tăng thì tăng mạnh, giảm cũng giảm mạnh (B8, Slide B8).
- Ngành dẫn dắt tăng trước index và điều chỉnh ít hơn (Slide B8).
- Ví dụ tại thời điểm học: ngân hàng và bán lẻ tương đối mạnh; dầu khí và chứng khoán yếu hơn thị trường (B8, Slide B8).

<a id="c9-3"></a>
### 9.3 Chọn cổ phiếu (QMV Monitor) và vai trò của định giá

**Tiêu chí lọc (B8, Slide B8):**
- Thuộc ngành đã chọn.
- Nằm trong **vùng giá đầu tư** (vùng giá thấp mà nhà đầu tư giá trị và quỹ lớn hay gom).
- **Chênh lệch định giá (upside) lớn:** `Upside = (Định giá QMV − Thị giá) / Thị giá`.
- Rating cao (4–5 sao); P/E, P/B thấp **nhưng phải đi kèm chất lượng cơ bản** — tránh cổ phiếu cực rẻ vì có vấn đề nội tại.
- Có cấu trúc tích lũy Wyckoff, thanh khoản tốt, dấu hiệu quỹ.

**Dấu hiệu cổ phiếu dẫn dắt (Slide B8):** tạo **đáy cao hơn trong khi index tạo đáy thấp hơn** (outperformer); có **CHoCH** — bứt phá trong bối cảnh index yếu — thường là dấu hiệu quỹ đang gom. Cổ phiếu mạnh trong thị trường gấu thường phục hồi sớm hơn khi dòng tiền quay lại.

**Watchlist:** khoảng 15 mã (mỗi ngành ~5) để review kỹ (B8); bài tập của lớp: chọn 2–3 ngành mạnh, lọc 5–7 mã, phân loại theo ngành, giai đoạn Wyckoff và ghi chú POE / stop / mục tiêu (B8, Slide B8).

**Định giá dòng tiền (DCF) của QMV (B8 Q&A, DC 08/08):**
- Tính theo số liệu quý, chỉ cập nhật khi có biến động cơ bản lớn; con số upside thay đổi hằng ngày chủ yếu **do giá**, không phải do giá trị.
- Kiểm tra số liệu BCTC trên hệ thống đã là quý mới nhất chưa — nếu chưa, có thể đang so "thị giá hôm nay với định giá quý trước".
- Nhà đầu tư giá trị luôn giữ **biên an toàn (Margin of Safety — MoS)**; bao nhiêu là đủ tùy mỗi người (có người đòi rẻ hơn 50%, có người 20%). Thuật toán chỉ báo "thị giá < định giá", phần MoS bạn phải tự trừ thêm.
- Ngắn hạn thị trường là **cái máy bỏ phiếu**, dài hạn là **cái cân** (Ben Graham). Định giá nói chuyện dài hạn; Wyckoff nói chuyện hiện tại → "rẻ và có thể rẻ hơn".
- Người mua theo định giá chia vốn mua dần khi thấy "đủ rẻ", chấp nhận giá có thể giảm tiếp và chấp nhận mất vốn nếu định giá sai. **Người mua theo Wyckoff** dùng định giá làm **bộ lọc an toàn**, chờ điểm mua và luôn có cắt lỗ.
- Nhiều mã đang "dừng giảm, chuyển sang phase B" thì không phải là xấu, mà là **chưa đến điểm mua** theo Wyckoff và Order Flow (DC 08/08).

### 9.4 Quản trị vốn

**Những hành vi nguy hiểm (B8, Slide B8):** all-in một lệnh; **chia đều rồi mua hết một lúc** (cũng là all-in); bình quân giá xuống; không tôn trọng stop-loss vì "tin mình đúng".

**Hai "bức tường lửa" (B8):**
1. **Rủi ro mỗi lệnh ≤ 1–2% tổng vốn** (khóa học dùng 2% trong ví dụ).
2. **Tỷ trọng một mã ≤ 10% NAV.**

→ Khối lượng tối đa = **số nhỏ hơn** trong hai ràng buộc.

**Công thức:**

```
Rủi ro mỗi cổ phiếu     = Giá vào (POE) − Giá stop-loss
Khối lượng theo rủi ro  = (Vốn × % rủi ro) / Rủi ro mỗi cổ phiếu
Khối lượng theo tỷ trọng = (Vốn × 10%) / Giá vào
Khối lượng tối đa        = MIN(hai con số trên)   → làm tròn theo lô
```

**Ví dụ của bài (B8, Slide B8):**

| Bước | Tính | Kết quả |
|---|---|---|
| Vốn 1 tỷ, rủi ro 2% | 1.000.000.000 × 2% | 20.000.000 đ |
| POE 50.000, SL 46.000 | 50.000 − 46.000 | 4.000 đ/cp |
| Ràng buộc 1 (rủi ro) | 20.000.000 / 4.000 | 5.000 cp |
| Ràng buộc 2 (≤10% NAV) | 100.000.000 / 50.000 | 2.000 cp |
| **Chọn số nhỏ hơn** | | **2.000 cp = Core holding** |
| Chia 3 đợt 40–30–30 | 800 / 600 / 600 | |
| Satellite (thường 30–50% của Core) | 50% × 2.000 | 1.000 cp |

**Hai bài tập của buổi 8 (đáp án):**
- *Tài khoản 1 tỷ, mua giá 30.000, stop 28.000, rủi ro 2%:* theo rủi ro = 20.000.000 / 2.000 = **10.000 cp**; nhưng tỷ trọng 10% chỉ cho 100.000.000 / 30.000 ≈ 3.333 cp → khối lượng tối đa **≈3.300 cp** (làm tròn lô 100).
- *Tài khoản 500 triệu, mua 25.000, stop 23.000, rủi ro 2%, tỷ trọng 10%:* theo rủi ro = 10.000.000 / 2.000 = 5.000 cp; theo tỷ trọng = 50.000.000 / 25.000 = 2.000 cp → **2.000 cp**.

### 9.5 Giải ngân 3 đợt (Scaling in)

- **Chỉ giải ngân đợt 2 khi đợt 1 đã có lãi, đợt 3 khi đợt 2 có lãi** — tức chỉ trung bình giá lên (B8).
- Mỗi đợt có stop riêng; điều chỉnh kích thước sao cho **toàn bộ vị thế** vẫn nằm trong giới hạn rủi ro 1–2% (Slide B8).
- Các tỷ lệ đã được nêu trong khóa: 1/3–1/3–1/3; **40–30–30** (B8, dùng trong ví dụ); 30–30–40 (slide, "thăm dò → xác nhận → bứt phá"); 40–35–25 (slide, "kim tự tháp ngược"). Tài liệu này dùng **40–30–30 làm mặc định** vì khớp với ví dụ tính toán; điều quan trọng là **nguyên tắc chỉ thêm khi đang lãi**, không phải con số (xem [Phụ lục E](#pe)).
- Chia vốn vào lệnh 3 lần xuất phát từ **tư duy xác suất**: ta không bao giờ biết chắc đâu là đáy thật; mua ở đáy 2, đáy 3 và trong quá trình giá xác nhận tăng giúp tránh "all-in nhầm". Phương pháp này **không tối đa hóa lợi nhuận mà tối ưu xác suất sống sót** (Q&A).

### 9.6 Bảng POE — tỷ trọng — stop-loss thống nhất

| Đợt | Vị trí (Schematic #1) | Tỷ trọng | Stop-loss sau khi vào đợt này |
|---|---|---|---|
| **POE #1** | Phase C: Test of Spring thành công, giá bứt lên (vượt đỉnh test) | 30–40% | **Slot 1:** dưới đáy Spring (thấp hơn một chút) |
| **POE #2** | Phase D: giá vượt kháng cự cũ rồi pullback về vùng backup/LPS; đợt 1 đang lãi | 30–40% | **Slot 2:** kéo **toàn bộ** stop (lô 1 và 2) lên dưới đáy mới nhất trong Phase D (đáy LPS) |
| **POE #3** | Cuối Phase D: bứt qua vùng backup (sau nêm/chữ nhật volume cạn dần) | Phần còn lại | **Slot 3:** kéo toàn bộ stop lên dưới vùng backup (đáy nhịp điều chỉnh cuối Phase D); hoặc về hòa vốn/mức có lãi |

(B8, Slide B8.) Có thể dùng footprint để vào sớm hơn trong vùng Test (thấy cạn cung, mất cân bằng mua) → stop hẹp hơn, R:R tốt hơn (B8).

### 9.7 Trailing stop — dời stop theo cấu trúc

- Stop ban đầu đặt **theo cấu trúc** (đáy Spring), không theo tỷ lệ cố định.
- Khi Phase D xuất hiện LPS mới → kéo stop lên dưới đáy LPS — "ẩn nấp" sau lớp đệm cấu trúc.
- Khi BUEC hoàn tất → dời stop lên hòa vốn hoặc mức có lãi rõ → **rủi ro toàn vị thế về ~0**, giữ tâm lý lạnh khi giá tiếp tục chạy.
- Dời stop là nghệ thuật, không phải phản xạ cảm tính: căn cứ vào HL/LPS, **đừng đổi stop vì tiếng ồn ngắn hạn**.

(B8, Slide B8.) Thị trường không sai — nếu nó phá mốc kỹ thuật của bạn, hãy tôn trọng, dù lý do là gì (B8).

**Khi phân tích tích lũy bị sai (B8 Q&A):** mua xong giá không tăng mà sập → tôn trọng stop từng slot: slot 1 dính stop thì cắt; slot 2 đang hòa/lãi nên bảo toàn được phần lớn; tổng thể hòa hoặc lỗ nhẹ — chấp nhận. "Hệ thống 3 điểm vào + trailing stop là để 'chết' nhẹ nhàng nhất." Không gồng lỗ vì còn rất nhiều cơ hội khác.

### 9.8 Risk:Reward, drawdown và toán học phục hồi

- **R:R** là la bàn, không phải cái lồng: giảng viên **không** chốt lời cứng theo tỷ lệ R:R vì khó ước lượng chính xác reward (độ chính xác ~50%). Thay vào đó quan sát: cổ phiếu **bắt đầu phân phối thì chốt lời**; **tái tích lũy thì tiếp tục giữ**, có thể trading hạ giá vốn (B8).
- **Sống sót quan trọng hơn kiếm lợi nhuận.** Theo dõi **drawdown** (sụt giảm từ đỉnh tài khoản) cho **từng cổ phiếu và toàn danh mục** (B8).

**Toán học phục hồi:** lỗ L% cần lãi `L / (100 − L)` để hòa vốn.

| Sụt giảm | Cần tăng để hòa vốn |
|---|---|
| −10% | +11,1% |
| −20% | +25% |
| −30% | +42,9% |
| −50% | +100% |

**Tầng nấc rủi ro danh mục (Slide B8):**

| Drawdown danh mục | Hành động |
|---|---|
| **−5%** | Dừng mở vị thế Satellite mới; tập trung theo dõi Core; đánh giá khẩn |
| **−10%** | Giảm quy mô vị thế xuống 50% chuẩn; tổng cổ phiếu ≤ 50% NAV |
| **−15%** | **Chế độ bảo vệ vốn:** đóng vị thế ngắn hạn, tiền mặt ≥ 70% NAV, tạm dừng giao dịch 1–2 tuần để kiểm định hệ thống |

Checklist khi kích hoạt khẩn cấp: xác định nguyên nhân (vĩ mô hay nội tại), ưu tiên thanh khoản, ghi chép quyết định để rà soát sau (Slide B8).

### 9.9 Sức khỏe danh mục: Beta, Alpha, tương quan, rebalance

- **Beta danh mục** = bình quân beta các mã (theo tỷ trọng); đo mức nhạy của NAV so với VN-Index (B8).
  - Thị trường tăng mạnh: duy trì beta **1,2–1,5** (tăng tỷ trọng Satellite).
  - Thị trường tích lũy/rủi ro: giảm beta về **0,5–0,8** (tăng Core và tiền mặt) (Slide B8).
- **Alpha:** hiệu suất vượt trội so với chỉ số. NAV phải liên tục outperform; index đi ngang mà NAV giảm → cảnh báo "hàng yếu" cần rà soát (B8, Slide B8).
- **Độ tập trung & ma trận tương quan:** tránh rủi ro đồng pha (ví dụ nhiều cổ phiếu bất động sản biến động gần như đồng bộ) — phân tán thật, không chỉ là "nhiều mã" (Slide B8).
- **Rebalance ở cấp danh mục** không chỉ là trading hạ giá vốn mà còn là phân bổ lại tỷ trọng giữa các ngành, **thay mã yếu bằng mã mạnh**, luân chuyển từ ngành đang phân phối sang ngành đang tích lũy (B8):
  - **Theo thời gian** (tuần/tháng/quý): đánh giá Core vs Satellite theo kịch bản top-down; loại mã đã vi phạm cấu trúc; luân chuyển vốn từ ngành ở giai đoạn phân phối/markdown sang ngành đang tích lũy (Phase C/D) (Slide B8).
  - **Theo ngưỡng:** một cổ phiếu Satellite > **25% NAV** → bắt buộc gọt về **10–15%**; tiền thu về chuyển vào tiền mặt hoặc tái đầu tư vào Core có điểm LPS tốt; hạn chế đảo hàng liên tục (Slide B8).
- Luôn **giữ Core ở cổ phiếu cơ bản tốt**, kể cả khi thị trường điều chỉnh; chỉ chốt bớt Satellite (B8).

### 9.10 Review và kiểm toán định kỳ

| Hạng mục | Tần suất | Nội dung |
|---|---|---|
| **Weekly Portfolio Review** | Hằng tuần | Tỷ lệ thắng/thua, R:R thực tế, tuân thủ kỷ luật cắt lỗ, so hướng danh mục với kịch bản top-down |
| **Monthly System Audit** | Hằng tháng | Phân tích lãi/lỗ theo nguồn: **Alpha** (kỹ năng chọn mã) hay **Beta** (thị trường kéo); thống kê lỗi hệ thống vs lỗi cảm xúc (FOMO/sợ hãi) |
| **Post-Drawdown Review** | Khi cần | Báo cáo khẩn, nhật ký ra quyết định, bài học |
| **Update Filters & Rules** | Sau audit | Cập nhật bộ lọc cổ phiếu, ngưỡng rebalance, position sizing, trailing stop |

(Slide B8.)

### 9.11 Tâm lý và kỷ luật

**10 nhiệm vụ giao dịch của Hank Pruden (Slide B8, B8):**

| # | Nhiệm vụ | Giai đoạn |
|---|---|---|
| 1 | **Tự phân tích** — chuẩn bị watchlist và kịch bản | Trước lệnh |
| 2 | **Rèn luyện** — tâm lý và kịch bản mô phỏng | Trước lệnh |
| 3 | **Rình rập** — kiên nhẫn chờ POE | Trước lệnh |
| 4 | **Quan sát tín hiệu** — xác nhận footprint, imbalance | Trước lệnh |
| 5 | **Hành động** — bấm nút khi đủ điều kiện | Vào lệnh |
| 6 | **Quản lý rủi ro** — stop-loss và quy mô vị thế | Sau lệnh |
| 7 | **Quản lý vị thế** — dời stop, giải ngân tiếp | Sau lệnh |
| 8 | **Chốt lời đúng lúc** | Sau lệnh |
| 9 | **Hủy bỏ** khi kịch bản sai | Sau lệnh |
| 10 | **Đánh giá định kỳ** và cập nhật hệ thống | Định kỳ |

**Bốn vai (trạng thái tinh thần) cốt lõi (Slide B8):**
- **Rình rập (Stalking):** kiên nhẫn theo dõi vùng POE, không mua đuổi, giữ vốn cho cơ hội tốt.
- **Hành động (Action):** quyết đoán bấm lệnh khi tín hiệu xác nhận — không do dự vì đã chuẩn bị xong.
- **Chốt lãi (Take Profit):** chốt từng phần khi xuất hiện dấu hiệu nguy hiểm (SV, BC, SOW); gạt tham vọng ngắn hạn.
- **Hủy bỏ (Abort):** dũng cảm cắt lỗ khi kịch bản bị phá vỡ; học nhanh và quay về checklist.

**Những cạm bẫy tâm lý khác:**
- **Hội chứng tê liệt phân tích** (analysis paralysis): phân tích xong, POE tới nhưng không dám bấm nút → giá chạy mất → tiếc nuối → mua đuổi → lỗ lớn hơn. Chữa: chuẩn bị kịch bản, đặt lệnh sẵn nếu cần, tuân thủ quy tắc đã định (Slide B8).
- **Tách rời cái tôi:** mỗi lệnh là một thử nghiệm xác suất, không phải trận chiến danh dự. Checklist trước lệnh: *POE hợp lệ? Stop rõ ràng? Tỷ lệ rủi ro chấp nhận được?* (Slide B8).
- **Biết mình là ai — trader hay nhà đầu tư giá trị** (B8 Q&A): khóa học dành cho người "trading-tích lũy" có hỗ trợ phân tích cơ bản. Nhà đầu tư giá trị mua khi giá thấp hơn giá trị nội tại một biên an toàn, càng giảm càng mua, chỉ bán khi doanh nghiệp có vấn đề cơ bản. Mua vì kỹ thuật thì cắt lỗ theo kỹ thuật; nhầm lẫn hai tư duy là con đường nhanh nhất thành "cổ đông chiến lược bất đắc dĩ".
- **Lãi kép và kỳ vọng** (Q&A): trader xu hướng như Richard Dennis có thể đạt ~120%/năm trong 19 năm với quy mô vốn nhỏ; Warren Buffett "chỉ" ~23%/năm nhưng duy trì hơn 50 năm với quy mô khổng lồ. Sức mạnh lãi kép dài hạn quan trọng hơn hiệu suất cao ngắn hạn; lợi thế của nhà đầu tư nhỏ là **sự linh hoạt**. Hãy tìm phương pháp ổn định, hiệu suất hợp lý và **sống sót đủ lâu**.
- Lời kết của giảng viên (DC 31/07): lợi nhuận không nên phải đánh đổi bằng lo âu, mất ngủ; nó đến như hệ quả tất yếu của quản trị rủi ro chặt chẽ, trong sự bình thản trước sóng gió thị trường.

### 9.12 Nhật ký giao dịch

"Giao dịch không nhật ký = doanh nghiệp không sổ sách" — giao dịch bằng trí nhớ thì lặp lại sai lầm, không biết vì sao thắng/thua (Slide B8). **Các trường nên ghi** (B8, Slide B8):

| Nhóm | Trường |
|---|---|
| Nhận dạng | Ngày, mã, ngành, khung thời gian |
| Lý do vào | Pha Wyckoff, sự kiện (Spring/Test/LPS/BUEC…), vùng VP (POC/VAH/VAL/HVN/LVN), tín hiệu VSA, tín hiệu footprint/delta |
| Kế hoạch | POE, stop-loss, khối lượng (theo công thức), đợt giải ngân, kịch bản A/B |
| Kết quả | Giá ra, lãi/lỗ, R thực tế, thời gian nắm giữ |
| **Tâm lý** (bắt buộc) | Trạng thái cảm xúc khi vào/ra; có vi phạm quy tắc nào không |
| Rút kinh nghiệm | Đúng ở đâu, sai ở đâu, lần sau làm gì khác |

Mục đích ghi cảm xúc: để biết thua lỗ là **do hệ thống** hay **do vi phạm kỷ luật cá nhân** (Slide B8). Có thể dùng file Excel mẫu hoặc phần mềm; có thể nhờ AI tính toán (B8).

### 9.13 Workflow hằng ngày của một QMV Trader

| Thời điểm | Việc |
|---|---|
| **Pre-Market** (trước mở cửa) | Đánh giá vĩ mô, thị trường; lọc watchlist; vẽ nPOC/LVN; đánh dấu vùng POE/imbalance |
| **In-Market** (trong phiên) | Rình mồi kiên nhẫn → chờ giá đến vùng → mở lệnh khi Footprint & Delta xác nhận → quản lý vị thế (dời stop, giải ngân đợt mới) |
| **Post-Market** (sau phiên) | Ghi nhật ký chi tiết; tự "phỏng vấn" theo 10 nhiệm vụ; tóm tắt bài học; lập kế hoạch chỉnh sửa hệ thống |

Thiết lập checklist điện tử Pre/In/Post và **tuân thủ 100% trong 22 phiên liên tiếp (≈1 tháng)** để quy trình thành thói quen (Slide B8, B8).

---

<a id="c10"></a>
## Chương 10 — Quy trình vận hành tổng hợp (master workflow)

> Chương này ghép toàn bộ khóa học thành một quy trình từ đầu đến cuối, kèm checklist để tick. Các bước đều dẫn về chương chi tiết.

### 10.1 Sơ đồ quy trình

```
[A] SÀNG LỌC (tuần/tháng)
    Thị trường ở pha nào? → Ngành mạnh (Blackbox) → Cổ phiếu (QMV Monitor + bộ lọc định giá)
        │
        ▼
[B] PHÂN TÍCH TỪNG MÃ TRONG WATCHLIST (3 bước)
    B1 Toàn cảnh (W/D, nhiều năm): chu kỳ, Composite Profile, POC/HVN/LVN
    B2 Giai đoạn hiện tại (D): trading range? tích lũy hay phân phối? pha nào?
    B3 Nhịp gần nhất (D + M30): pha hiện tại đã xong chưa? đã có Spring/Test/BU chưa?
        │
        ▼  (chỉ khi B cho kết quả "tích lũy, đang ở Phase C/D, gần ranh giới thanh khoản")
[C] KHAI HỎA (3 bước)
    Bối cảnh vĩ mô ✔ → Quét thanh khoản (Spring/Test) ✔ → Xác nhận vi mô (Footprint/Delta/CVD) ✔
        │
        ▼
[D] VÀO LỆNH & QUẢN LÝ VỊ THẾ
    Tính khối lượng (1–2% rủi ro, ≤10% NAV) → POE #1 / #2 / #3 → dời stop slot 1/2/3
    Core ở vùng nền; Trading để hạ giá vốn
        │
        ▼
[E] THOÁT / CHỐT LỜI
    Dấu hiệu phân phối → chốt từng phần; phá cấu trúc → cắt; tái tích lũy → giữ, trading hạ giá vốn
        │
        ▼
[F] NHẬT KÝ & REVIEW → cập nhật bộ lọc, quy tắc
```

### 10.2 Checklist [A] — Sàng lọc

- [ ] Thị trường chung đang ở pha nào (tích lũy / markup / phân phối / markdown)? Đang downtrend mạnh thì thu hẹp mua mới. ([9.2](#c9))
- [ ] VN30F1M đang thể hiện tâm lý gì (D-POC, delta, vùng bị từ chối)? ([6.18](#c6))
- [ ] Chọn 2–3 ngành mạnh hơn thị trường, ghi beta từng ngành. ([9.2](#c9))
- [ ] Lọc cổ phiếu: vùng giá đầu tư, upside, rating, P/E–P/B hợp lý + chất lượng; loại mã cơ bản quá rủi ro. ([9.3](#c9-3))
- [ ] Ưu tiên mã dẫn dắt: đáy sau cao hơn khi index đáy thấp hơn; có CHoCH khi index yếu. ([9.3](#c9-3))
- [ ] Watchlist 5–15 mã, ghi ngành, pha Wyckoff dự kiến, vùng POE, stop, mục tiêu.

### 10.3 Checklist [B] — Phân tích một mã

**B1 — Toàn cảnh (W hoặc D, nhiều năm)**
- [ ] Vẽ VP toàn giai đoạn và Composite Profile từ điểm neo có ý nghĩa (SC, sự kiện vĩ mô, đầu năm). ([3.8](#c3-8))
- [ ] POC, VA, Heavy HVN, LVN ở đâu? Giá hiện tại nằm đâu so với giá vốn tổ chức?
- [ ] Hình dạng profile từng giai đoạn: D / P / b / phân phối kép? Cổ phiếu có tính chu kỳ không? ([3.4](#c3), [3.11](#c3))
- [ ] Đã có vùng phân phối lớn phía trên chưa (kháng cự tiềm năng)?

**B2 — Giai đoạn hiện tại (D)**
- [ ] Có trading range không? Đánh dấu SC–AR–ST (hoặc BC–AR–ST) và ranh giới range. ([4.6](#c4))
- [ ] Đã có CHoCH #1 chưa? Nếu chưa → không mua.
- [ ] Tích lũy hay phân phối? Dùng bảng tiêu chí 4.11 (volume ở nhịp điều chỉnh, hình dạng VP của range, hành vi phe bán, sự kiện ở pha C–D, D-POC). ([4.11](#c4-13))
- [ ] VP theo từng nhịp sóng có nhất quán không? ([3.10](#c3))
- [ ] Nếu là phân phối / đã Break the Ice / đang markdown → **dừng, không bắt đáy**; chờ CHoCH mới.

**B3 — Nhịp gần nhất (D + M30)**
- [ ] Đang ở Phase nào: B (chỉ quan sát) / C (chờ Test) / D (chờ LPS/BUEC) / E?
- [ ] Nếu có Spring: đạt đủ 4 tiêu chí chưa (volume, rút vào range, Test volume thấp, vượt đỉnh Test)? ([4.6](#c4))
- [ ] Nếu đã JAC: vùng Backup có volume thấp không? Giá giữ trên creek không?
- [ ] VSA/VPA của 1 nến → 4–8 nến → toàn khung: xác nhận hay bất thường? ([5.10](#c5))
- [ ] Viết kịch bản A/B với điều kiện kích hoạt cụ thể.

### 10.4 Checklist [C] — Khai hỏa

- [ ] **Bối cảnh:** Phase C/D của một range tích lũy; giá ở gần ranh giới vĩ mô (VAL, HVN, LVN biên, D-POC). Không phải "lơ lửng giữa VA".
- [ ] **Quét thanh khoản:** đã có Spring/shakeout hoặc Test; **không** mua ngay nến Spring, **không** mua ngay nến breakout đầu tiên.
- [ ] **Xác nhận vi mô** (ít nhất một, càng nhiều càng tốt):
  - [ ] Test có volume cạn; nến "kill" đỉnh cục bộ.
  - [ ] Footprint: bán chủ động ở đáy teo dần; tường Buy Limit (số 0 ở đáy, số bán lớn ở dòng dưới cùng); COT ở đáy, đóng cao.
  - [ ] Stacked imbalance hướng lên; delta chuyển dương.
  - [ ] Phân kỳ CVD (đáy giá thấp hơn, CVD đáy cao hơn) **tại ranh giới vĩ mô**.
  - [ ] Với breakout: D-POC dời lên, không có tường sell phía trên, vào sau retest.
- [ ] **Stop-loss** đã xác định theo cấu trúc (dưới đáy Test/Spring/HVN/vùng imbalance).
- [ ] **Khối lượng** đã tính theo công thức 1–2% và ≤10% NAV.
- [ ] Thị trường chung không đang ở trạng thái xấu (nếu xấu → giảm size hoặc bỏ qua).

→ Đủ cả ba nhóm đầu thì bấm; thiếu một nhóm thì **không vào**.

### 10.5 Checklist [D] — Quản lý vị thế

- [ ] Đợt 1 (POE #1) ≤ 30–40% vị thế dự kiến; stop slot 1.
- [ ] Chỉ vào đợt 2 khi đợt 1 **đang lãi** và có LPS/Backup volume thấp; dời toàn bộ stop lên slot 2.
- [ ] Chỉ vào đợt 3 khi bứt khỏi vùng backup (footprint vượt tường sell tốt); dời stop lên slot 3 / hòa vốn.
- [ ] Core chỉ khi có nền dài; Trading tại ranh giới thanh khoản, stop cứng.
- [ ] Không bao giờ mua thêm khi đang lỗ.
- [ ] Theo dõi D-POC/VA có dời theo giá không.

### 10.6 Checklist [E] — Thoát / chốt lời

**Tín hiệu cảnh báo phân phối → chốt từng phần:**
- [ ] Nến tăng rộng với volume đột biến (gấp nhiều lần SMA20) ở vùng cao, nhất là kèm tin tốt (BC/SV đỉnh). ([5.5](#c5), [5.6](#c5))
- [ ] Nến rộng tăng nhưng volume thấp ở vùng đỉnh (hụt hơi).
- [ ] Upthrust volume lớn; nhiều nến "COT cao + delta âm + đóng thấp". ([6.7](#c6))
- [ ] Giá lên nhưng D-POC/VA không dời theo; thời gian dưới VAL tăng dần. ([3.9](#c3))
- [ ] Profile vùng đỉnh thành chữ P; volume các nhịp tăng dồn ở đỉnh.
- [ ] Tường Sell Limit dày ở kháng cự + imbalance đỏ xếp chồng khi giá quay xuống.
- [ ] Phân kỳ giảm (giá đỉnh cao hơn, volume/delta yếu hơn).

**Tín hiệu phải cắt / thoát ngay:**
- [ ] Giá phá stop theo cấu trúc (dù chỉ một chút).
- [ ] BUEC thất bại: volume cao, giá rơi lại vào range.
- [ ] Break the Ice có volume xác nhận.
- [ ] Nến breakout bị "kill" / bị đánh tụt vào lại range với volume lớn.

**Tín hiệu tiếp tục giữ:**
- [ ] Nhịp điều chỉnh biên độ hẹp, volume cạn → tái tích lũy; có thể trading hạ giá vốn bằng phần Trading.

### 10.7 Checklist [F] — Nhật ký & review

- [ ] Ghi đủ các trường ở [mục 9.12](#c9), đặc biệt **trạng thái tâm lý**.
- [ ] Weekly review; monthly audit (alpha hay beta? lỗi hệ thống hay lỗi cảm xúc?).
- [ ] Kiểm tra drawdown danh mục theo tầng −5/−10/−15%.
- [ ] Cập nhật watchlist, bộ lọc, quy tắc.
- [ ] Đếm ngược 22 phiên tuân thủ quy trình.

---

<a id="c11"></a>
## Chương 11 — Sai lầm thường gặp & nguyên tắc vàng

### 11.1 Tổng hợp sai lầm theo nhóm

| Nhóm | Sai lầm | Sửa bằng | Chương |
|---|---|---|---|
| **Tâm lý** | Mua theo tin tốt ở đỉnh; bán tháo theo tin xấu ở đáy | Hỏi "ai được lợi?"; nhìn volume | 2 |
| | Nhìn từng cây nến thay vì chiến dịch nhiều năm | Top-down; Wyckoff theo năm tháng | 2, 9 |
| | Ăn non / tiếc nuối / FOMO | Giữ đến khi thấy phân phối; cơ hội luôn quay lại | 4.12, 8.8 |
| | Tê liệt phân tích | Chuẩn bị kịch bản, đặt lệnh sẵn | 9.11 |
| | Nhầm vai trader và nhà đầu tư giá trị | Mua vì kỹ thuật thì cắt lỗ theo kỹ thuật | 9.11 |
| **Volume Profile** | Chặn tàu ở LVN | Chờ giá tới HVN/POC | 3.12 |
| | S/R kẻ tay không được VP bảo lãnh; trendline cảm tính | Institutional S/R (HVN, nPOC) | 3.5, 3.12 |
| | Mua đúng vùng tích lũy nhưng quá sớm | Chờ tín hiệu pha C/D | 3.12 |
| | Dùng VP soi sóng nhỏ; đoán trước "giá sẽ bật ở POC" | VP cho chu kỳ lớn; đọc phản ứng thực tế | 3.3, 3.11 |
| **Wyckoff** | Bắt đáy chữ V / bắt đáy ở Phase A | Chờ CHoCH, chờ range | 4.2, 4.6 |
| | Xem schematic là hệ thống tín hiệu; gán nhãn event khi thiếu volume | Khung tư duy; volume xác nhận | 4.4 |
| | Mua breakout ảo trong Phase B | Kẻ AR–SC và chỉ quan sát | 4.6 |
| | Mua ngay nến Spring; mua đuổi nến breakout đầu tiên | Bắt đáy Test; mua Backup | 4.8 |
| | Nhầm tái tích lũy với phân phối | Bảng tiêu chí 4.11 | 4.11 |
| | Coi "băng mỏng" là hỗ trợ cứng | Break the Ice có volume → không bắt đáy | 4.10 |
| **VSA/VPA** | Đánh giá nến theo màu | Theo bối cảnh + volume | 5.5 |
| | Tìm con số volume tuyệt đối | So tương đối 5–20 nến, SMA20 | 5.3 |
| | Hành động ngay ở pin bar / upthrust | Chờ nến xác nhận, cấu trúc | 5.15 |
| | Phụ thuộc robot quét nến | Scanner chỉ là radar | 5.15, 6.20 |
| **Order Flow** | Dùng footprint đơn độc, bắt dao rơi | Bối cảnh trước, footprint cuối | 6.2 |
| | Nhầm tường chặn với cạn kiệt | Bảng 6.13 | 6.13 |
| | Phân kỳ delta "lơ lửng giữa VA" hoặc ở vùng giá cao | Chỉ dùng ở ranh giới vĩ mô | 6.16 |
| | Tin nến rút chân vì mẫu hình đẹp | Xem volume đỉnh–đuôi trên footprint | 6.13 |
| | Chỉ nhìn "basis dương" để yên tâm | Kết hợp order flow và cấu trúc | 6.18 |
| **Quản trị vốn** | All-in; chia đều mua một lúc | Giải ngân 3 đợt, chỉ thêm khi lãi | 9.5 |
| | Bình quân giá xuống | Ngừng đào | 8.2 |
| | Không tôn trọng stop-loss | Stop theo cấu trúc, dời theo LPS | 9.6, 9.7 |
| | Dựng Core ở vùng giá cao | Core chỉ ở vùng nền | 8.3 |
| | Chốt lời theo R:R cứng | Chốt khi thấy phân phối | 9.8 |

### 11.2 Nguyên tắc vàng

1. **Không đoán mò — phải nhìn thấy.** Có lực gom thì phải thấy trên chart; không thấy là chưa có.
2. **Giao dịch bằng mắt, không bằng tai.**
3. **Bối cảnh trước, chi tiết sau:** VP → Wyckoff → VSA → Footprint; M30 là bước cuối.
4. **Không bắt dao rơi, không mua đuổi:** bắt đáy Test, mua Backup.
5. **Nén càng chặt, bung càng mạnh:** ưu tiên mã có nền tích lũy dài.
6. **Sức mạnh trong nến giảm, điểm yếu trong nến tăng** — ở đúng vị trí.
7. **Volume nói thật:** nỗ lực ≠ kết quả thì điều tra.
8. **Phân biệt cạn kiệt với tường chặn** trước khi hành động.
9. **Chỉ nhồi lệnh khi đang lãi; 1–2% rủi ro/lệnh; ≤10% NAV/mã.**
10. **Luôn có kịch bản A/B; tôn trọng stop-loss.**
11. **Không bị thiên kiến; tái đánh giá theo diễn biến mới nhất.**
12. **Đơn giản, tập trung; luyện đủ 22 phiên trước khi học thêm thứ mới.**

---

<a id="c12"></a>
## Chương 12 — Dùng trợ lý AI để phân tích chart theo KT07

Thư mục `ai-assistant/` đi kèm tài liệu này chứa một bộ **chỉ dẫn cố định** (system prompt) để dựng trợ lý AI trên **Gemini Gems, ChatGPT (Custom GPT/Project) hoặc Claude (Project/Skill)**. Bạn chỉ cần **chụp ảnh màn hình chart** (cổ phiếu hoặc crypto) và gửi cho trợ lý.

**Trợ lý làm gì:**
1. Đọc ảnh: mã, khung thời gian, khoảng thời gian hiển thị, các chỉ báo đang có — và **liệt kê mọi con số nó đọc được** để bạn soát.
2. Kiểm tra dữ liệu có đủ cho từng lớp phân tích không. Thiếu thì **yêu cầu bổ sung cụ thể**: tên chỉ báo, thông số, khung thời gian và khoảng thời gian cần hiển thị (ví dụ: *"Thêm VPFR neo từ đáy Selling Climax gần nhất đến hiện tại, Value Area 70%, Rows 100, khung D"*).
3. Phân tích top-down theo đúng thứ tự KT07: bối cảnh → Volume Profile → Wyckoff → VSA/VPA → Order Flow (nếu có).
4. Trả kết quả theo khuôn cố định: pha hiện tại và bằng chứng, bản đồ vùng giá, kịch bản A/B dạng "Nếu… thì…", các điều kiện cần chờ, gợi ý đặt stop theo cấu trúc, mức tin cậy và dữ liệu còn thiếu.
5. Đưa khuyến nghị mua/bán dựa trên số liệu nhưng luôn ghi rõ **"Người dùng phải tự chịu trách nhiệm trước các quyết định của bản thân"**

**Trợ lý KHÔNG làm gì:** không dự báo giá, không lấy giá từ trí nhớ. Nó là công cụ **đối chiếu chart với checklist KT07 và phản biện nhận định của bạn**, không phải máy phát tín hiệu.

**Các file:**

| File | Dùng cho |
|---|---|
| `ai-assistant/README.md` | Hướng dẫn cài đặt từng nền tảng |
| `ai-assistant/KT07-chart-analyst-instructions.md` | Chỉ dẫn cố định để dán vào Gem / Custom GPT / Claude Project |
| `ai-assistant/claude-skill/kt07-chart-analyst/` | Thư mục Claude Skill (nén zip để tải lên) |
| `KT07-Phuong-phap-tong-hop.md` (tài liệu này) | Tải lên làm **tài liệu nền (knowledge file)** cho trợ lý |

> ⚠️ Mô hình AI **có thể đọc sai số trên ảnh** (giá, volume, mốc thời gian). Luôn đối chiếu các con số trợ lý liệt kê với chart gốc trước khi tin phần phân tích.

---

<a id="pa"></a>
## Phụ lục A — Thuật ngữ

| Thuật ngữ | Viết tắt | Nghĩa ngắn gọn |
|---|---|---|
| Absorption | — | Hấp thụ: một bên (thường là tổ chức) dùng lệnh Limit nuốt toàn bộ lực đối lập khiến giá không đi được |
| Accumulation | ACC | Tích lũy: CO gom hàng ở vùng giá thấp |
| Anchor (điểm neo) | — | Mốc bắt đầu kéo Composite/Fixed Range Profile |
| Automatic Rally / Reaction | AR | Phục hồi (hoặc giảm) tự động sau climax; xác định biên range sơ bộ |
| Backup / Backup Action / Backup to the Edge of the Creek | BU / BUA / BUEC | Nhịp điều chỉnh nhẹ về lại kháng cự vừa phá (nay là hỗ trợ) với volume thấp; tương đương LPS |
| Bar Delta | — | Delta của một nến |
| Basis | — | Chênh lệch giá hợp đồng tương lai và chỉ số cơ sở |
| Beta | β | Độ nhạy so với thị trường; >1 biến động mạnh hơn |
| Alpha | α | Hiệu suất vượt trội so với chỉ số |
| Bid / Ask (trên footprint) | — | Cột trái = khớp ở Bid = **bán chủ động**; cột phải = khớp ở Ask = **mua chủ động** |
| Blackbox | BB | Công cụ so sánh sức mạnh ngành của QMV |
| Break the Ice | — | Nến xuyên phá mạnh ngưỡng hỗ trợ cứng ("lớp băng") với volume lớn, xác nhận xu hướng giảm |
| Breakout & Retest | — | Chiến lược chờ giá quay lại test vùng vừa phá rồi mới vào |
| Buying Climax | BC | Cao trào mua ở đỉnh — đám đông mua cuồng nhiệt, CO xả |
| Cause & Effect | — | Luật Nhân–Quả: tích lũy càng lâu, xu hướng sau càng dài |
| Change of Character | CHoCH | Thay đổi tính chất: xu hướng → đi ngang (lần 1), đi ngang → xu hướng mới (lần 2) |
| COT (Commitment of Traders) | COT | Mức giá có khối lượng lớn nhất trong một nến footprint (vệt vàng) |
| Composite Man / Composite Operator | CM / CO | Hình tượng đại diện cho dòng tiền tổ chức điều khiển thị trường |
| Composite Profile | — | Volume Profile gộp nhiều phiên (nhiều tháng/năm) |
| Context window (cửa sổ bối cảnh) | — | Số nến đang hiển thị = tầm nhìn quan sát; khác với khung thời gian |
| Core / Trading (Satellite) | — | Vị thế gốc dài hạn / vị thế linh hoạt để lướt và hạ giá vốn |
| Cost Basis Reduction | — | Trading hạ giá vốn: mua bán lại trên cùng mã để giảm giá vốn |
| Creek | — | "Con lạch": đường kháng cự của range tích lũy |
| Cumulative Delta / CVD | CVD | Delta cộng dồn qua nhiều nến |
| D-POC (Daily POC) | — | POC của từng phiên |
| DCA down | — | Bình quân giá xuống — bẫy cần tránh |
| Delta | Δ | Mua chủ động − bán chủ động trong một nến |
| Distribution | DIST | Phân phối: CO xả hàng ở vùng giá cao |
| Double Distribution | — | Profile phân phối kép: hai HVN ngăn bởi một eo LVN |
| Drawdown | DD | Sụt giảm tài khoản từ đỉnh gần nhất |
| Effort vs Result | — | Nỗ lực (volume) vs kết quả (biên độ giá) |
| Footprint | — | Biểu đồ khối lượng mua/bán chủ động tại từng mức giá trong nến |
| High Volume Node | HVN | Vùng giá có khối lượng nổi bật — "thành trì" |
| Ice | — | Ngưỡng hỗ trợ trong cấu trúc phân phối |
| Imbalance | — | Mất cân bằng: một bên ≥ 300% bên kia (đọc chéo) |
| Jump Across the Creek | JAC | Cú bứt phá mạnh qua kháng cự của range (Phase D) |
| Kill (nến) | — | Nến vượt qua hoàn toàn đỉnh/đáy của nến phát động phía đối lập |
| Last Point of Support / Supply | LPS / LPSY | Điểm hỗ trợ cuối (tích lũy) / điểm cung cuối (phân phối) |
| Limit order / Market order | LO / MO | Lệnh giới hạn (thụ động) / lệnh thị trường (chủ động) |
| Low Volume Node | LVN | Vùng giá khối lượng thấp — giá trượt nhanh |
| Margin of Safety | MoS | Biên an toàn giữa giá trị và giá mua |
| Markup / Markdown | — | Pha đẩy giá / đạp giá |
| Mean Reversion | — | Hồi quy về vùng giá trị |
| Naked POC | nPOC | POC chưa được giá quay lại kiểm tra |
| No Supply / No Demand | — | Cạn cung / cạn cầu: nến thân ngắn, volume thấp |
| Point & Figure | P&F | Biểu đồ đếm điểm dùng đo mục tiêu giá (không khuyến khích) |
| Point of Control | POC | Mức giá có khối lượng lớn nhất trong profile |
| Point of Entry | POE | Điểm vào lệnh |
| Preliminary Support / Supply | PS / PSY | Hỗ trợ / cung sơ bộ |
| QMV Monitor | — | Bảng lọc cổ phiếu theo định giá, rating của QMV |
| Range-in-range | — | Trading range nhỏ nằm trong range lớn |
| Rebalancing | — | Tái cân bằng tỷ trọng danh mục |
| Redistribution / Re-accumulation | — | Tái phân phối / tái tích lũy (range giữa xu hướng) |
| Rule 80% | — | Giá ra ngoài VA rồi đóng lại trong VA → ~80% đi về biên đối diện |
| Scaling in | — | Giải ngân từng phần, chỉ thêm khi đang lãi |
| Secondary Test | ST | Kiểm tra thứ cấp vùng climax |
| Selling Climax | SC | Cao trào bán ở đáy |
| Session Profile | — | Volume Profile của một phiên |
| Shakeout | — | Cú rũ bỏ mạnh (một dạng Spring) |
| Sign of Strength / Weakness | SOS / SOW | Dấu hiệu sức mạnh / suy yếu |
| Smart Money | — | Dòng tiền thông minh (tổ chức) |
| Spread | — | VSA: biên độ High–Low; VPA: thân nến Close–Open |
| Spring | — | Phá giả xuống dưới đáy range rồi rút lên (Phase C) |
| Stacked Imbalance | — | ≥ 3 mức giá liên tiếp mất cân bằng cùng phía |
| Stopping Volume | SV | Volume lớn đột ngột sau một nhịp dài, chặn xu hướng |
| Strong hand / Weak hand | — | Người nắm giữ vững (tổ chức) / người dễ hoảng (nhỏ lẻ) |
| Test | — | Nhịp kiểm định lại với volume thấp để xác nhận cung/cầu đã cạn |
| Trading Range | TR | Vùng đi ngang (tích lũy hoặc phân phối) |
| Trapped Traders | — | Người bị kẹt ở đỉnh/đáy; lệnh cắt lỗ của họ là nhiên liệu cho giá |
| Unfinished Business | — | Vùng giao dịch chưa hoàn tất, giá có xu hướng quay lại |
| Upthrust / Upthrust Action / Upthrust After Distribution | UT / UA / UTAD | Phá giả lên trên kháng cự rồi rơi lại; UTAD là bẫy cuối của phân phối |
| Value Area (High/Low) | VA (VAH/VAL) | Vùng chứa 70–80% khối lượng và hai biên của nó |
| Value Migration | — | Dịch chuyển vùng giá trị/D-POC theo giá |
| Volume at Price | VAP | Khối lượng tại từng mức giá |
| VPVR / VPFR | — | Volume Profile Visible Range / Fixed Range |
| VSA / VPA | — | Volume Spread Analysis (Williams, Holmes) / Volume Price Analysis (Coulling) |

---

<a id="pb"></a>
## Phụ lục B — Case study theo mã

> Tất cả là nhận định **tại thời điểm khóa học** để minh họa phương pháp, không phải khuyến nghị.

| Mã | Nội dung minh họa | Nguồn |
|---|---|---|
| ACB | Tích lũy ~3 năm rồi sóng dài; Spring bằng tin Covid 3/2020 | B1, B3 |
| AAPL | Volume kỷ lục ở đáy 2008; Phase A–B mẫu mực; chuỗi JAC–Backup fractal | B1, B3, Slide B1, Slide B3 |
| BCM | Profile chữ P "đúng sách", giá rời VAL không quay lại; về sau vùng dưới có dấu hiệu gom nhưng cần chờ range | DC 13/07, 12/08 |
| BID | 3 sóng tăng volume lớn = phân phối; rớt volume thấp; nhịp hồi volume nhỏ không tích lũy | DC 11/08 |
| BMP | 3 vùng tích lũy 2–3 năm → tăng ~5 lần (Nhân–Quả) | B3 |
| BP (NYSE) | Tràn dầu 2010, volume ×3 ở đáy → phục hồi gần gấp đôi | B1 |
| DGC | Phân phối hoàn chỉnh: CHoCH, phân phối kép, UT, POC đẩy xuống, Break the Ice, tái phân phối; chưa phải Spring khi rơi sâu dưới range | B7, DC 29/07, 17/09 |
| DGW | Nến rút chân nhưng đuôi volume lớn, đỉnh cạn thanh khoản → dễ test đáy tiếp; khung W có thể là vùng phân phối | DC 11/08, 16–17/09 |
| DPM | VAH/VAL đi ngang song song lâu = tổ chức tham gia; sau đó hồi vào vùng kháng cự Kumo dày — chưa mua | DC 12/07, Q&A |
| D2D | Biểu hiện phân phối; đã phân phối xong thì phải tích lũy lại từ đầu | DC 14/07 |
| FPT | Phân phối: volume trên cao, UT trên VAH thất bại, thời gian dưới VAL tăng; về sau Break the Ice, hai kịch bản | B7, Q&A |
| HPG | VP có 2 vùng lớn; so sánh 2 đỉnh (vol như nhau, đỉnh sau thấp hơn, bán chủ động nhiều hơn); phân phối + Break the Ice; kịch bản hạ giá vốn M30; tín hiệu hấp thụ đơn độc thất bại | B5, B7, DC 15/07 |
| IDC | D-POC di chuyển lên, giá bị từ chối ở vùng cản; gia tăng chỉ khi vượt 35 mạnh hoặc hấp thụ tạo BU | DC 17–22/09 |
| IMP | BC volume 3–4× → chuỗi UTAD → sập; "cốc tay cầm" bẫy | B4 |
| KBC | Range-in-range | B4 |
| KLB | Cổ phiếu chu kỳ; người bán sốt ruột ở vùng kháng cự gần → phân phối | Q&A |
| MBB | Ví dụ số lô footprint (19.65 vs 19.6); chuỗi Unfinished Business 5 vùng | DC 17/09 |
| MBS | Vùng vol lớn quanh 21 là chữ P (phân phối) chứ không phải tái tích lũy | DC 13/07 |
| MWG | Chu kỳ, vùng giá trị ở dưới; về sau phá cả TR lớn và TR bé, Break the Ice ở 75 | B5, DC 27/07 |
| NVL | Phân phối kéo dài nhiều năm | B1, B4 |
| PNJ | Volume phân phối trước sự kiện; stopping volume chưa phải tích lũy | B1, B4 |
| REE | Quỹ gom khi giá giảm mạnh, volume ~24 triệu | B1 |
| SAB | Composite Profile từ đáy hoảng loạn; profile D 2 năm; Spring + tái tích lũy → Core; cạn cầu vs tường sell (so với VNM) | B4, B6, B7, DC 10/08, 12/08 |
| SCS | POC mất vai trò S/R → thành trung tâm; cổ phiếu chu kỳ | DC 15/07 |
| SHB | Phân phối ở đỉnh, dưới Kumo, chưa tích lũy — Wyckoff và Ichimoku cùng "chưa mua" | Q&A |
| SHS | Nhịp hồi không có SV ở đáy, nến tăng volume lớn → phân phối, không phải Spring | Q&A |
| SSI | Tin tốt Q3 dùng để xả (2015); 2 đỉnh; phân tích 3 sóng giảm; delta chuyển dương M30 | B1, B4, Q&A, DC 11–16/09 |
| STB | Tái tích lũy vs phân phối, 3 kịch bản; quy trình footprint 4 bước; phân phối phải mất hàng tháng | B5 |
| TCB | Có thể phân phối hoặc tái tích lũy; nhịp giảm mạnh không kiểu creek → 40/60 | DC 08/08 |
| TCH | Có thể là AR; chưa có Spring/JAC/BU | B4 |
| TCX | Mâu thuẫn VP (vol ở trên) vs Spring ổn; test cạn cung; xác nhận khi vượt đỉnh 3/8 | DC 07/08, 20/08 |
| VCB | Nến tăng volume cực lớn ở đỉnh (tái phân phối); người bán sốt ruột | Q&A |
| VHM | Nhiều SV, nến tăng đóng thấp volume lớn, footprint bán chủ động ở đỉnh | Q&A |
| VIX | Chia 3 giai đoạn VP; phản ứng V rồi thủng POC → còn tích lũy; khung D chưa tích lũy | DC 13/07, 11/08 |
| VN-Index | Phân phối cuối 2022 không cần UTAD; bóc tách VP từng sóng; các nhịp hồi không "kill" nến đỏ; chỉ số bị méo | B3, B7, DC 21/07, 31/07 |
| VN30F1M | Chuỗi SV–SC–AR–ST–Spring–JAC–BU trên M30; COT/Delta dự báo đỉnh; D-POC, basis, Unfinished Business khung D | B4, B5, DC 13/08–21/09 |
| VND | Profile chữ D nhiều năm (cổ phiếu chu kỳ); xuyên POC dễ dàng = CO đã xả | B4, DC 12/07 |
| VNM | Tích lũy khung W; chuỗi SV → cạn cung → Test; footprint số 0 ở 20.5; tường sell 63 rồi thủng; POE #3 | B5, B6, B7, Q&A, DC 27/07–21/09 |
| VPX | Cấu trúc chuẩn bị (KT06); vùng dưới VAL không có giao dịch lớn → cạn cung | DC 28/08 |
| VTP | Ví dụ không được gán nhãn event khi thiếu xác nhận; chờ nhịp test | DC 11/08, 19/08 |
| Vàng (XAU) | Phân kỳ CVD khung D; H4 phase D nhưng W vẫn phase B | DC 06/08 |

---

<a id="pc"></a>
## Phụ lục C — Câu hỏi ôn tập

Ngân hàng câu hỏi – đáp án đầy đủ nằm trong file **`KT07-On-tap-Hoi-Dap.xlsx`** (lọc theo chương, mức độ, loại câu hỏi; có cột theo dõi tiến độ). Một vài câu tự kiểm tra nhanh:

1. Vì sao một nến doji (biên độ cực hẹp) với volume kỷ lục lại quan trọng hơn một nến dài volume lớn?
2. Bạn thấy giá phá đỉnh range với volume lớn nhưng D-POC vẫn nằm sâu trong range. Bạn làm gì?
3. Phân biệt ST ở Phase B với Test of Spring ở Phase C.
4. Trên footprint, giá rút đỉnh nhưng mua chủ động ở vùng đỉnh vẫn rất lớn. Đó là cạn cầu hay tường sell? Nên short ngay không?
5. Tài khoản 500 triệu, mua 25.000, stop 23.000, rủi ro 2%, tỷ trọng tối đa 10%. Khối lượng tối đa?

---

<a id="pd"></a>
## Phụ lục D — Công cụ & cài đặt

| Việc | Công cụ | Cài đặt / cách dùng |
|---|---|---|
| Volume Profile | TradingView: **VPVR**, **VPFR** (Fixed Range), Anchored/Composite | Rows ≈ 100; Value Area 70% (hoặc 80%); ưu tiên TF D cho chính xác, W để nhìn rộng; bật đường POC/VA phát triển khi cần |
| Volume theo thời gian | Cột volume + **SMA20** của volume; chỉ báo volume nhiều màu | So tương đối 5–20 nến; ~2× SMA20 = cao |
| Cumulative Delta | TradingView: **"CVD - Cumulative Volume Delta"** | Anchor Period = **Week**; xem phân kỳ ở khung D/W |
| Footprint | **VNOrderFlow** (học viên), NinjaTrader + add-on, stockmap.vn | Đọc trái = bán chủ động, phải = mua chủ động; đơn vị lô ×100; khung D, M30, M15 |
| Scanner nến | VNOrderFlow Scanner | Dùng sau cùng; ưu tiên khung D/M30; "View on chart" |
| Sức mạnh ngành | Blackbox (QMV Fintech) | So sánh ngành với nền toàn thị trường; xem beta |
| Lọc cổ phiếu | QMV Monitor | Vùng giá đầu tư, upside, rating, P/E, P/B |
| Xu hướng xác nhận | Ichimoku (KT06), MACD | KJ/KM, Sanyaku Kouten; phân kỳ MACD |
| Nhật ký | Excel/Google Sheets hoặc phần mềm | Các trường ở mục 9.12 |

**Thao tác biểu đồ nhanh (B7):** kéo giữa trục giá để di chuyển, kéo hai đầu để co giãn; tương tự với trục thời gian; nút "Auto" đưa về mặc định; phím mũi tên trái/phải di chuyển từng nến, giữ Shift + mũi tên để nhảy 5 nến; phím N về nến đầu tiên; hộp Zoom theo tỷ lệ 50–200%. *(Mô tả theo công cụ dùng trong buổi 7 — phím tắt có thể khác trên nền tảng của bạn.)*

---

<a id="pe"></a>
## Phụ lục E — Điểm không thống nhất giữa các nguồn & cách hiểu đề xuất

| # | Chủ đề | Nguồn nói khác nhau | Tài liệu này dùng |
|---|---|---|---|
| 1 | Tỷ lệ Value Area | B2 khuyên đặt **80%**; slide B2 ghi "70–80%"; B7 và slide B7 dùng **70%** | 70% làm mặc định (chuẩn phổ biến), 80% khi muốn chỉ giữ phần lõi. Giữ **một** cách nhất quán khi so sánh |
| 2 | Cột Bid/Ask trên footprint | `bai7.md` ghi "Bid (trái) = người mua chủ động; Ask (phải) = người bán chủ động" | Theo **slide B5 và slide B7**: **trái (Bid) = bán chủ động, phải (Ask) = mua chủ động**. Bản tóm tắt buổi 7 bị đảo nghĩa |
| 3 | Ý nghĩa chữ P / chữ b | Slide B2 & bài B2: P = chốt lời/phân phối, b = hấp thụ/tích lũy. Slide B7 (range ngắn): P = tăng giá/short cover, b = giảm giá/thanh lý | Đọc theo bối cảnh: ở đỉnh sau sóng tăng dài P ≈ phân phối; ở đáy sau cú sập b ≈ hấp thụ; trong một nhịp ngắn P/b cho biết phe vừa thắng và eo LVN là chỗ chờ pullback ([3.4](#c3)) |
| 4 | Tỷ lệ giải ngân 3 đợt | B8: 1/3–1/3–1/3 hoặc 40–30–30; slide B8: 30–30–40 và 40–35–25 | **40–30–30** mặc định (khớp ví dụ tính toán). Nguyên tắc cốt lõi: chỉ thêm khi đang lãi |
| 5 | Rủi ro mỗi lệnh | Slide B8 (bản trích xuất) hiện "12%" | Là **1–2%** (dấu gạch ngang bị mất khi trích xuất); tương tự "23 ngành" = 2–3 ngành, "57 mã" = 5–7 mã |
| 6 | Tỷ lệ Core/Trading | B7: Core 60–80%; slide B7: 70/30 và "20–30% linh hoạt"; B8: 70/30 hoặc 50/50, satellite = 30–50% của Core | 70/30 mặc định |
| 7 | Schematic #2 | B3: không có Spring, giá đi ngang ở pha C rồi bật (~40%); slide B4: test ở pha C không chạm mức thấp nhất vì cầu mạnh | Hai cách mô tả cùng một cấu trúc: không có cú phá đáy; điểm mua khả thi chủ yếu ở BUEC |
| 8 | Volume của Spring | B3 (ACB 3/2020): Spring với volume rất cao (cú sập vì tin Covid); DC 11/08: Spring phải đi kèm volume thấp | Spring có thể là shakeout mạnh vì tin sốc hoặc cú phá giả volume thấp; **bắt buộc** nhịp Test sau đó phải volume thấp ([4.6](#c4)) |
| 9 | "Stopping Volume" ở đỉnh, "Selling Climax" cho nến ngắn volume lớn | `bai9.md` gọi nến hẹp volume lớn ở đỉnh là "selling climax" và gắn SV với "pha B (Preliminary Supply)" | Theo định nghĩa của giảng viên (DC 08/08): SV = volume lớn đột ngột sau một nhịp dài; ở đỉnh là cung chặn cầu. Cao trào ở đỉnh theo Wyckoff là **Buying Climax** (Coulling gọi theo góc nhìn ngược lại) |
| 10 | Thứ tự phân tích | B5: VP → Wyckoff → VSA → Footprint (vĩ mô → vi mô). B4/slide B4: quy trình VPA đi từ 1 nến → cụm nến → toàn cảnh | Không mâu thuẫn: thứ tự **dùng công cụ** luôn từ lớn đến nhỏ; quy trình 3 bước của VPA là cách **đọc** một biểu đồ nến |
| 11 | Lỗi nhận dạng giọng nói trong các bản tóm tắt | "CEO" (= CO), "White Crop"/"White Coff" (= Wyckoff), "Column Profile" (= Volume Profile), "Found break" (= false break), "trôn vốn" (= chôn vốn), "Uptrust" (= Upthrust), "Merubini"/"V-Drop Holding" (slide: Marubeni/V-TRAC Holdings), "hợp đồng thông minh" (= Composite Operator) | Đã sửa theo slide trong toàn bộ tài liệu |
| 12 | Phần "Gia sư mở rộng" trong bản tóm tắt | Là lời diễn giải của AI, không phải lời giảng viên | Tài liệu này ưu tiên lời giảng viên (slide, phần "nội dung giáo viên giảng", trả lời trên kênh lớp); chỉ dùng diễn giải khi không mâu thuẫn |

---

<a id="pf"></a>
## Phụ lục F — Tài liệu tham khảo

- Richard D. Wyckoff — các tác phẩm gốc về phương pháp Wyckoff (giảng viên khuyên đọc hết và tự lọc ý chính).
- Tom Williams, Gavin Holmes (TradeGuider) — Volume Spread Analysis.
- Anna Coulling — Volume Price Analysis.
- Hank Pruden — khung giao dịch Wyckoff và 10 nhiệm vụ của trader.
- Khóa KT06 (Ichimoku) của QMV — tín hiệu xu hướng, cấu trúc chuẩn bị.
- Slide KT07 buổi 1–8; video bài giảng trên Học viện QMV; các bài phân tích của giảng viên trên kênh thảo luận của lớp.

---

*Tài liệu tổng hợp từ bản tóm tắt 9 buổi, slide 8 buổi và trao đổi trên kênh thảo luận của lớp KT07 (07–09/2026). Dùng cho mục đích học tập cá nhân; không phát tán nội dung khóa học ra ngoài.*

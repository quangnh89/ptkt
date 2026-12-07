
# Bài 7: Backtesting & Đánh Giá Hệ Thống Giao Dịch Ichimoku

- **Giảng viên:** Đức Lê
- **Thời lượng:** ~2 giờ 27 phút
- **Mục tiêu chính:** 
  - Hiểu bản chất rủi ro và lợi nhuận trong giao dịch
  - Nắm vững phương pháp đánh giá hệ thống giao dịch qua SQN
  - Backtesting các tín hiệu Ichimoku để so sánh hiệu quả
  - Xác định tín hiệu giao dịch tối ưu với độ ổn định cao
- **Kiến thức tiên quyết:** Ichimoku cơ bản, Sakata, quản trị rủi ro

## Tóm tắt các ý trọng tâm

- Lợi nhuận không quan trọng bằng CÁCH tạo ra lợi nhuận - chấp nhận rủi ro quá cao dẫn đến thảm họa (câu chuyện Bill Hwang)
- Hệ thống tốt không chỉ có lợi nhuận cao mà phải ổn định, có SQN cao và drawdown thấp
- Tín hiệu KJ1 (retest Kijun dưới mây) và KJ2 (retest Kijun trên mây) kết hợp trailing stop theo Kijun cho kết quả xuất sắc nhất
- Tín hiệu mua sớm và mua hoàn hảo (truyền thống Ichimoku) có độ tin cậy thấp hơn các tín hiệu KJ và KM
- Lọc mã theo vốn hóa (>1000 tỷ), giá (>10k), thanh khoản (>10 tỷ/ngày) cải thiện đáng kể chất lượng giao dịch
- Mua tại vùng đáy (sau tích lũy) cho tỷ lệ thắng và expectancy cao nhất
- Ichimoku giúp phát hiện sideway/trend sớm, phù hợp với thị trường có xu hướng

## Mục lục theo thời gian

1. [00:00-03:27] Giới thiệu tầm quan trọng của bài học
2. [03:27-14:08] Câu chuyện Bill Hwang & Archegos Capital - Bài học về rủi ro
3. [14:08-21:37] Giới thiệu hệ thống đánh giá SQN của Dr. Van Tharp
4. [21:37-29:13] Phân loại và mã hóa các tín hiệu Ichimoku
5. [29:13-38:00] Ma trận 15 kịch bản backtesting (5 tín hiệu mua × 3 tín hiệu thoát)
6. [38:00-47:50] Kết quả backtesting trên 808 mã (2010-2024)
7. [47:50-56:06] Kết quả backtesting sau lọc (175 mã chất lượng cao)
8. [56:06-1:10:45] Backtesting khi chỉ mua tại vùng đáy
9. [1:10:45-1:29:14] Demo live backtesting và Q&A
10. [1:29:14-2:27:30] Q&A chi tiết về hệ thống, phái sinh, phân tích mã cụ thể

## Nội dung chi tiết theo thời gian

### [00:00-03:27] Mở đầu - Tầm quan trọng của bài học

- **Ý chính:**
  - Bài học quan trọng nhất trong khóa học về đánh giá tín hiệu và rủi ro
  - Giúp trader hiểu sâu về độ an toàn, tiềm năng của từng loại tín hiệu
  - Trang bị khả năng đánh giá tín hiệu khi trading thực tế

- **Lưu ý từ giảng viên:**
  - Không chỉ là backtesting đơn thuần mà là thay đổi góc nhìn về hệ thống
  - Hiểu bản chất vấn đề quan trọng hơn kết quả lợi nhuận

### [03:27-14:08] Câu chuyện Bill Hwang & Archegos Capital

- **Nhân vật chính:**
  - Bill Hwang: Nhà quản lý quỹ người Mỹ gốc Hàn
  - Archegos Capital Management: Văn phòng gia đình, không phải quỹ phòng hộ thông thường
  - Các ngân hàng lớn: Goldman Sachs, Morgan Stanley, Credit Suisse, Nomura, UBS, Deutsche Bank

- **Công cụ sử dụng: Total Return Swap**
  - Cho phép xây dựng vị thế rất lớn mà không bị lộ
  - Đòn bẩy lên đến 7 lần (thông thường chỉ 0.5-1 lần với chứng khoán)
  - Bí mật hoàn toàn, không cần báo cáo với ủy ban chứng khoán
  - Có thể nhân rộng với nhiều ngân hàng cùng lúc

- **Sự sụp đổ:**
  - Viacom thông báo phát hành 3 tỷ USD cổ phiếu mới → giá sụt mạnh
  - Bill Hwang không thể đáp ứng margin call
  - Ngân hàng bán tháo → vòng xoáy giảm giá
  - 20 tỷ USD của quỹ + 10 tỷ USD của ngân hàng bay hơi trong 2 ngày

- **Bài học quan trọng:**
  - Hệ thống đặt quản trị rủi ro lên hàng đầu
  - Cân đối giữa lợi nhuận và rủi ro
  - Không quan trọng KIẾM được bao nhiêu mà quan trọng CÁCH kiếm
  - Đừng tin những ai chỉ show lợi nhuận mà không giải thích cách và rủi ro

### [14:08-21:37] Hệ thống đánh giá SQN (System Quality Number)

- **Khái niệm R (Risk unit):**
  - R = rủi ro ban đầu khi vào lệnh
  - Ví dụ: Với Turtle system, stop-loss = 2N (2×ATR) = 1R
  - Nếu thắng 1R: lãi = rủi ro ban đầu
  - Nếu thắng 3R: lãi = 3× rủi ro ban đầu
  - Nếu thua: mất 1R

- **Expectancy (Kỳ vọng):**
  - Định nghĩa: Lợi nhuận trung bình mỗi giao dịch (đơn vị R)
  - So sánh: Như đi câu cá - tính trung bình số cá/lần thả câu
  - Expectancy cao = hệ thống có lợi thế

- **Standard Deviation (Độ lệch chuẩn):**
  - Đo mức độ biến động, trồi sụt của kết quả
  - Hệ thống ổn định: thắng/thua đều đặn
  - Hệ thống tàu lượn: lúc thắng/thua rất lớn

- **Công thức SQN:**
  ```
  SQN = (Expectancy / Standard Deviation) × √số giao dịch
  ```
  - SQN = (Lợi thế / Độ thất thường) × √Cỡ mẫu

- **Ý nghĩa SQN:**
  - **SQN ≥ 3.0:** Xuất sắc - vừa kiếm tiền nhiều vừa ngủ ngon
  - **SQN ≥ 2.0:** Tốt - có thể sử dụng
  - **SQN < 2.0:** Cần cân nhắc - có thể tàu lượn hoặc không ổn định

- **Ví dụ minh họa 2 hệ thống:**
  - Hệ thống ổn định: +0.5R, +0.6R, -0.2R, +1.1R → Trung bình 0.5R
  - Hệ thống tàu lượn: +10R, -8R, +5R, -6.5R → Trung bình 0.5R
  - Cùng expectancy nhưng SQN khác nhau → Độ ổn định khác nhau

### [21:37-29:13] Phân loại các tín hiệu Ichimoku

- **5 loại tín hiệu MUA:**

  1. **Mua sớm (Early Entry):**
     - Điều kiện: Tenkan cắt lên Kijun VÀ Chikou cắt lên giá (cùng lúc)
     - Ưu điểm: Vào được vùng thấp, bắt xu hướng sớm
     - Nhược điểm: Nhiều tín hiệu giả, độ rủi ro cao

  2. **Mua hoàn hảo (Perfect Entry) - KM1:**
     - Điều kiện: Có tín hiệu mua sớm + giá breakout lên khỏi mây Kumo lần đầu
     - KM = Kumo

  3. **KM2 (Kumo Retest):**
     - Điều kiện: Giá breakout mây → retest lại mây → bật lên lần 2
     - Tin cậy hơn KM1

  4. **KJ1 (Kijun Retest dưới mây):**
     - Điều kiện: Giá break lên Kijun (mây còn ở trên) → retest Kijun → bật lên
     - Xảy ra sớm, trước khi vào mây

  5. **KJ2 (Kijun Retest trên mây):**
     - Điều kiện: Giá đã trên mây → break lên Kijun → retest Kijun → bật lên
     - Thường có tam hợp chí mạng hoàn thiện

- **3 loại tín hiệu THOÁT (Trailing Stop):**

  1. **Trailing theo Kijun:**
     - Ưu điểm: Thoát nhanh, bảo vệ lợi nhuận tốt khi đảo chiều
     - Nhược điểm: Dễ bị thoát sớm khi thị trường rung lắc

  2. **Trailing theo Kumo (Span B):**
     - Ưu điểm: Ăn trọn xu hướng từ đầu đến cuối
     - Nhược điểm: Phải trả lại nhiều lợi nhuận khi đảo chiều

  3. **Trailing theo Donchian 20:**
     - Tương tự Turtle system
     - Thường nằm thấp hơn Kijun, thoát muộn hơn

- **Lưu ý quan trọng:**
  - Backtest này KHÔNG tính điều kiện cần (Sakata, trend/pre-trend)
  - Chỉ dựa vào tín hiệu thuần túy Ichimoku
  - Trong thực tế kết hợp điều kiện cần → kết quả tốt hơn
  - 15 kịch bản = 5 tín hiệu mua × 3 tín hiệu thoát

### [29:13-38:00] Ma trận 15 kịch bản backtesting

- **Dữ liệu backtesting:**
  - Thời gian: 2010-2024 (chọn 2010 vì trước đó thị trường quá ít mã, không đủ dữ liệu)
  - Số mã: 808 mã (sau khi lọc dữ liệu hoàn chỉnh từ 1,600+ mã)
  - Tổng dữ liệu: >2 triệu dòng
  - Thời gian chạy: >1 tiếng cho 15 kịch bản

- **Công cụ sử dụng:**
  - Python trên Jupyter Notebook
  - Lý do dùng Jupyter: Phát triển nhanh, test từng cell riêng biệt
  - Sử dụng thư viện nội bộ của team (không công khai do bản quyền)

- **15 kịch bản backtesting:**
  - Mỗi kịch bản = 1 tín hiệu mua + 1 tín hiệu thoát
  - Ví dụ: Mua sớm + Thoát Kijun, Mua sớm + Thoát Kumo, v.v.
  - Tất cả chạy trên cùng dữ liệu để so sánh công bằng

### [38:00-47:50] Kết quả backtesting 808 mã (2010-2024)

- **Kết quả tổng quan (sắp xếp theo SQN cao → thấp):**

  **TOP (SQN xuất sắc):**
  - KJ1 + Trailing Kijun: SQN cao nhất, Win rate ~70%, Profit factor ~8
  - KJ2 + Trailing Kijun: SQN cao, ổn định
  - KM2 + Trailing Kijun: Expectancy cao

  **TRUNG BÌNH:**
  - Các kết hợp KJ, KM với Kumo/Donchian: SQN 2-3
  - Mua hoàn hảo (KM1): Khá tốt nhưng không bằng KJ

  **THẤP (SQN < 2):**
  - Mua sớm + Tất cả trailing stops: SQN thấp nhất (1.2-1.3)
  - Tỷ lệ thắng thấp (~44-51%)
  - Drawdown rất cao (60-100%)

- **Phát hiện quan trọng:**
  - Tín hiệu truyền thống Ichimoku (mua sớm, mua hoàn hảo) KHÔNG tốt nhất
  - Tín hiệu KJ1, KJ2 (do giảng viên phát triển) cho kết quả vượt trội
  - Mua sớm có vấn đề lớn về drawdown và độ ổn định

- **Drawdown cao nghĩa là gì:**
  - Đây là drawdown của TỪNG giao dịch riêng lẻ (không phải tài khoản)
  - Có giao dịch mất 100% vốn (do mã penny stock hoặc delisting)
  - Trong tổng thể nhiều giao dịch, mất vài giao dịch không ảnh hưởng lớn
  - Nhưng cho thấy độ rủi ro của từng tín hiệu

### [47:50-56:06] Kết quả sau khi lọc mã (175 mã chất lượng)

- **Tiêu chí lọc mã:**
  
  1. **Vốn hóa > 1,000 tỷ VND:**
     - Loại bỏ mã dễ bị thao túng
     - Loại bỏ penny stocks

  2. **Giá > 10,000 VND:**
     - Loại bỏ mã "trà đá"
     - Tránh mã dễ làm giá

  3. **Thanh khoản TB 20 phiên > 10 tỷ VND:**
     - Tính theo: Volume × Price (không chỉ volume)
     - Đảm bảo lệnh mua/bán không làm biến động giá
     - Tín hiệu kỹ thuật đáng tin cậy hơn

- **Kết quả sau lọc (175 mã):**
  
  **Cải thiện đáng kể:**
  - Số giao dịch giảm (do loại bỏ nhiều tín hiệu nhiễu)
  - Drawdown giảm mạnh: Từ 60-100% → 15-26%
  - SQN tăng: Hầu hết ≥2.0, nhiều ≥3.0
  - Profit factor tăng
  - Win rate cải thiện

  **TOP performers:**
  - KJ1 + Trailing Kijun: Vẫn #1, SQN xuất sắc, drawdown 15.5%
  - KJ2 + Trailing Kijun: #2, rất ổn định
  - KM2 + Trailing Kijun/Kumo: Win rate cao, expectancy tốt

  **Mua sớm:**
  - Vẫn nằm ở nhóm thấp nhất
  - Nhưng đã cải thiện hơn trước khi lọc
  - SQN ~1.8-2.0 (vẫn dưới mức xuất sắc)

- **Kết luận quan trọng:**
  - Lọc sân chơi (watchlist) cực kỳ quan trọng
  - Không phải mã nào cũng đánh được
  - Chất lượng > Số lượng giao dịch

### [56:06-1:10:45] Backtesting mua CHỈ tại vùng đáy

- **Phương pháp:**
  - Chỉ vào lệnh khi mã ở giai đoạn San-sen (tích lũy đáy)
  - Bỏ qua tất cả tín hiệu ở các giai đoạn khác (Pei 1, 2, 3...)
  - Dữ liệu: Vẫn 175 mã, 2010-2024

- **Kết quả đột phá:**
  
  **Số lượng giao dịch:**
  - Giảm mạnh: Từ 4,000+ → ~25-50 giao dịch (15 năm!)
  - Chất lượng cực cao: "Đánh phát nào ăn phát đó"

  **Chỉ số chất lượng:**
  - Win rate: 50-70% (thậm chí mua sớm cũng >50%)
  - SQN: Hầu hết >2.0, nhiều >3.0
  - Expectancy: Cao nhất 4R+ (KM2)
  - Drawdown: Cực thấp, cao nhất 26%, nhiều mã <10%
  - Profit factor: Xuất sắc

  **Thứ tự ưu tiên:**
  1. KJ2 (đảo vai trò, tốt hơn KJ1 khi mua đáy)
  2. KJ1
  3. KM2
  4. KM1
  5. Mua hoàn hảo (vẫn khá tốt)
  6. Mua sớm (cải thiện nhiều nhưng vẫn thấp nhất)

- **Insight quan trọng:**
  - Giao dịch ÍT hơn = Chất lượng CAO hơn
  - Không phải càng đánh nhiều càng tốt
  - Chọn đúng thời điểm (vùng đáy) quan trọng hơn đánh liên tục
  - Chờ đợi và kiên nhẫn là chìa khóa

### [1:10:45-1:29:14] Demo backtesting live & Q&A

- **Demo thực hành:**
  - Chạy lại backtest trực tiếp trên Jupyter
  - Thời gian chạy: ~11 phút cho 175 mã
  - Kết quả giống với slide đã chuẩn bị

- **Cách đọc kết quả backtesting:**
  1. Sắp xếp theo SQN (ưu tiên cao nhất)
  2. Với SQN tương đương, xem thêm:
     - Expectancy
     - Win rate  
     - Profit factor
     - Max drawdown
  3. Chọn hệ thống phù hợp với tâm lý và vốn

- **So sánh các nhóm tín hiệu:**

  **Nhóm 1 - Xuất sắc & Ổn định (SQN ≥3.0, Drawdown thấp):**
  - KJ1 + Trailing Kijun
  - KJ2 + Trailing Kijun
  - → Vua của hệ thống, vừa kiếm tiền vừa ngủ ngon

  **Nhóm 2 - Tốt nhưng hơi mạo hiểm (SQN 2.0-3.0):**
  - KM1, KM2 với các trailing khác nhau
  - Mua hoàn hảo
  - → Có thể sử dụng nhưng cần hiểu rủi ro

  **Nhóm 3 - Không khuyến khích (SQN <2.0):**
  - Mua sớm (tất cả trailing)
  - → Tàu lượn, drawdown cao, không ổn định

### [1:29:14-2:27:30] Q&A chi tiết

**Q: Backtest có tính T+2.5 và phân bổ vốn theo unit chưa?**
- A: Chưa. Mục đích là so sánh tương đối giữa các tín hiệu
- Trong thực tế có thể phân bổ 3 unit với trailing stop khác nhau cho mỗi unit

**Q: Có danh sách 175 mã không?**
- A: Sẽ chia sẻ, nhưng nó thay đổi thường xuyên. Nên tự xây dựng bộ lọc theo 3 tiêu chí

**Q: Khi nào ATR được coi là cao/thấp?**
- A: So với chính lịch sử của mã đó (vài năm trở lại). Không so giữa các mã khác nhau
- Ví dụ: CEO - ATR hiện tại so với 3 năm trước để đánh giá

**Q: Có hướng dẫn code Python phát hiện tín hiệu KJ1/KJ2/KM tự động?**
- A: Sẽ chia sẻ ý tưởng sau buổi học. Code cụ thể do vấn đề bản quyền và thư viện nội bộ

**Q: Trailing Kijun có nên đặt dưới một chút để tránh bị quét?**
- A: 
  - Nếu không theo dõi được: Đặt sell stop dưới Kijun một khoảng
  - Nếu theo dõi được: Chờ đóng cửa dưới Kijun mới thoát (chính xác hơn)

**Q: Có thể bỏ qua kiểm tra điều kiện cần với KJ1/KJ2/KM2?**
- A: KHÔNG. Luôn kiểm tra điều kiện cần (Sakata, trend-on/off). Backtest chỉ là so sánh tương đối

**Q: Ichimoku có dự báo tương lai không? Span B đưa về trước 26 phiên nghĩa là gì?**
- A: [Demo chi tiết với biểu đồ]
  - Nếu giảm cùng tốc độ tăng (52 phiên lên, 52 phiên xuống) → về đúng điểm ban đầu
  - Span B (26 phiên) = điểm giữa = 50% retracement về cả giá lẫn thời gian
  - Giá di chuyển TRÊN đường này = mạnh hơn mức bình quân
  - Giá di chuyển DƯỚI đường này = yếu hơn mức bình quân
  - Ví dụ thực tế: VTP (mạnh hơn thị trường) vs Eximbank (yếu hơn)

**Q: Ứng dụng Ichimoku vào phái sinh?**
- A: [Phân tích VN30F1M chi tiết]
  - Khung tuần: Kijun ~1700, Span B ~1600
  - Khung ngày: Đang có sóng giảm mạnh, chưa rõ đã hết chưa
  - Khung 30': Sideway, Kijun đang đẩy lên
  - Kịch bản ưu tiên: Chờ retest 1700 (Kijun tuần) để vào short
  - Không nên đuổi theo sóng tăng hiện tại (rủi ro cao)
  - Khi vào lệnh: Dùng khung nhỏ (5-30') để tìm entry tốt, nhưng stop-loss theo 2N

**Phân tích mã cụ thể:**

- **BAF:** 
  - Khung tuần: Sideway rõ ràng, giá xuyên Kijun lên xuống
  - Khung ngày: ATR ở mức TB, có thể có thêm sóng nhưng cần thận trọng
  - 3 kịch bản: (1) Sideway quanh Kijun, (2) Sideway quanh Span B, (3) Breakout nếu có chuẩn bị

- **IJC:**
  - Khung tuần: Sideway lâu, bật từ Span B → tiềm năng
  - Khung ngày: Sóng giảm cuối hơi mạnh, xuyên Span B → cần thận trọng
  - Chờ thêm tín hiệu: Cần thấy đáy cao hơn trước khi vào

## Phương pháp/Hệ thống được giải thích

### Hệ thống SQN (System Quality Number)

**Mục đích:** Đánh giá chất lượng hệ thống trading, không chỉ dựa vào lợi nhuận

**Các thành phần:**
- Expectancy: Lợi nhuận trung bình/giao dịch (đơn vị R)
- Standard Deviation: Độ biến động của kết quả
- Sample Size: Số lượng giao dịch

**Công thức:** `SQN = (Expectancy/Std Dev) × √n`

**Cách sử dụng:**
- SQN ≥3.0: Xuất sắc - ưu tiên cao nhất
- SQN ≥2.0: Tốt - có thể sử dụng  
- SQN <2.0: Cẩn trọng - có thể tàu lượn

**Ưu điểm:**
- Cân bằng giữa lợi nhuận và độ ổn định
- Loại bỏ hệ thống "may mắn" hoặc tàu lượn
- So sánh công bằng các hệ thống khác nhau

**Hạn chế:**
- Cần đủ số lượng giao dịch (n) để có ý nghĩa
- Không thể thay thế việc kiểm tra điều kiện cần

### Hệ thống backtesting 15 kịch bản

**Nguyên tắc:**
- 5 tín hiệu vào × 3 tín hiệu thoát = 15 kịch bản
- Cùng dữ liệu, cùng thời gian → so sánh công bằng
- Không có điều kiện cần (Sakata) → kết quả thực tế sẽ tốt hơn

**Quy trình:**
1. Mã hóa 5 tín hiệu mua (Mua sớm, KM1, KM2, KJ1, KJ2)
2. Mã hóa 3 tín hiệu thoát (Kijun, Kumo, Donchian 20)
3. Chạy backtesting cho 15 tổ hợp
4. Thu thập dữ liệu: Win rate, Expectancy, SQN, Drawdown, Profit factor
5. Sắp xếp theo SQN và phân tích

**Tiến hóa của backtesting:**
- Giai đoạn 1: 808 mã, không lọc → Hiểu tổng quan
- Giai đoạn 2: 175 mã sau lọc → Cải thiện đáng kể
- Giai đoạn 3: Chỉ mua vùng đáy → Kết quả xuất sắc

## So sánh ưu/nhược điểm

### Tín hiệu KJ1/KJ2 vs Mua sớm/Mua hoàn hảo

**KJ1/KJ2 (Retest Kijun):**
- ✅ SQN cao (≥3.0), rất ổn định
- ✅ Win rate cao (~70%)
- ✅ Drawdown thấp (15-20%)
- ✅ Profit factor xuất sắc (>7)
- ⚠️ Tín hiệu ít hơn (cần kiên nhẫn)

**Mua sớm/Mua hoàn hảo (Truyền thống):**
- ✅ Bắt được xu hướng sớm
- ✅ Nhiều cơ hội giao dịch
- ❌ SQN thấp (<2.0)
- ❌ Win rate thấp (~45-55%)
- ❌ Drawdown cao (25-90%)
- ❌ Tàu lượn, khó tuân thủ

### Trailing stop Kijun vs Kumo vs Donchian

**Kijun:**
- ✅ Thoát nhanh, bảo vệ lợi nhuận
- ✅ Kết hợp tốt với KJ1/KJ2
- ❌ Dễ bị thoát sớm khi rung lắc

**Kumo:**
- ✅ Ăn trọn xu hướng
- ✅ Ít bị thoát giữa chừng
- ❌ Phải trả lại nhiều lợi nhuận khi đảo chiều

**Donchian 20:**
- ✅ Tương tự Turtle system
- ⚠️ Thường thoát muộn nhất

## Q&A / Các vấn đề được giải đáp

**Q: Tại sao không sử dụng tín hiệu mua sớm?**
- A: Vẫn sử dụng nhưng phải kết hợp điều kiện cần. Backtest cho thấy độ tin cậy thấp nếu đánh máy móc.

**Q: Có thể chỉ dựa vào backtesting để trading không?**
- A: KHÔNG. Backtesting để hiểu sức mạnh tương đối của tín hiệu. Thực tế cần thêm điều kiện cần, quản trị vốn, tâm lý.

**Q: Vùng đáy xác định như thế nào?**
- A: Sẽ chia sẻ 3 tiêu chí cụ thể. Không khó, dựa vào Ichimoku rất rõ ràng (không mơ hồ như sóng Elliott).

**Q: Tín hiệu ít có sao không?**
- A: Chất lượng quan trọng hơn số lượng. Expectancy 4R có nghĩa mỗi giao dịch trung bình lãi = 4 lần rủi ro ban đầu.

**Q: Ichimoku có dự báo được không?**
- A: Không dự đoán mà đo lường sức mạnh. Span B về trước 26 phiên = đường cân bằng 50% retracement.

**Q: Đánh phái sinh khác gì cổ phiếu?**
- A: Cùng nguyên tắc nhưng cần:
  - Khung nhỏ hơn (30', 5') để vào lệnh
  - Stop-loss vẫn theo 2N
  - Cẩn thận với sideway trên khung nhỏ
  - Không đuổi theo giá

## Bài tập / Hành động tiếp theo

1. **Xây dựng watchlist 175 mã:**
   - Lọc theo vốn hóa >1000 tỷ
   - Lọc theo giá >10,000 VND
   - Lọc theo thanh khoản TB20 >10 tỷ VND

2. **Thực hành nhận diện tín hiệu KJ1/KJ2:**
   - Tìm các mã đang retest Kijun
   - Phân biệt KJ1 (dưới mây) vs KJ2 (trên mây)

3. **Kiểm tra điều kiện cần trước khi vào lệnh:**
   - Sakata: San-sen, Pei hay San-zan?
   - Trend-on hay sideway?
   - ATR cao hay thấp?

4. **Thiết lập trailing stop:**
   - Ưu tiên theo Kijun cho độ ổn định
   - Có thể kết hợp 3 unit với 3 trailing khác nhau

5. **Ghi chép và đánh giá:**
   - Tính R cho mỗi giao dịch
   - Tính expectancy theo thời gian
   - Tự tính SQN của bản thân

## Tài liệu được đề cập

**Sách:**
- Howard Marks - Các tác phẩm về rủi ro và quản trị đầu tư
- Dr. Van Tharp - Trade Your Way to Financial Freedom (hệ thống SQN)

**Công cụ:**
- TradingView / FireAnt (miễn phí, có Ichimoku + ATR)
- Python + Jupyter Notebook (cho backtesting nâng cao)
- GitHub (tìm thư viện Python cho trading)

**Dữ liệu:**
- VN30F1M cho phái sinh
- 175 mã chất lượng cao cho cổ phiếu

## Thuật ngữ quan trọng

- **R (Risk unit):** Đơn vị rủi ro ban đầu = khoảng cách từ entry đến stop-loss
- **Expectancy:** Lợi nhuận trung bình mỗi giao dịch (đơn vị R)
- **SQN:** System Quality Number - chỉ số đánh giá chất lượng hệ thống
- **Drawdown:** Mức sụt giảm tối đa của vốn trong giao dịch
- **Profit factor:** Tổng lãi / Tổng lỗ
- **Win rate:** Tỷ lệ thắng = Số lệnh thắng / Tổng số lệnh
- **KJ1/KJ2:** Tín hiệu retest Kijun (dưới mây / trên mây)
- **KM1/KM2:** Tín hiệu breakout/retest Kumo (lần 1 / lần 2)
- **Trailing stop:** Cắt lỗ di động theo giá tăng
- **San-sen:** Giai đoạn tích lũy đáy (Sakata)
- **Total Return Swap:** Công cụ phái sinh cho phép đòn bẩy cao, bí mật

## Trích dẫn quan trọng

- "Lợi nhuận không quan trọng bằng CÁCH tạo ra lợi nhuận" - [03:27-14:08]
- "Hệ thống tốt nhất: vừa kiếm tiền nhiều vừa giúp bạn ngủ ngon" - [21:37]
- "Giao dịch ít hơn = Chất lượng cao hơn. Không phải càng đánh nhiều càng tốt" - [1:10:45]
- "Khi nhìn thấy ai đó show tài khoản xanh lè mà không nói cách và rủi ro → bỏ qua nhanh" - [12:40]
- "Bill Hwang kiếm 20 tỷ trong nhiều năm, mất hết trong 2 ngày - đó là cái giá của rủi ro quá cao" - [10:53]

---

**Lưu ý cuối cùng từ giảng viên:**

Mục tiêu không phải là nhân đôi, nhân ba tài khoản trong thời gian ngắn. Mục tiêu là:
1. Lợi nhuận ổn định, đều đặn
2. Ngủ ngon, sống khỏe
3. Không lo lắng về thị trường lên hay xuống
4. Bền vững lâu dài

"Đừng suốt ngày ngồi nhìn biểu đồ. Cuộc sống có nhiều điều quan trọng hơn. Sức khỏe cũng quan trọng. Tập thể dục đi, đừng ôm máy tính suốt." - [1:48:47]
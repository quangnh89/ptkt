
# Bài 6: Thực Hành Giao Dịch với Hệ Thống Ichimoku - Phân Tích Cụ Thể Trên Thị Trường

- **Giảng viên**: Đức Lê
- **Thời gian**: Tối thứ 6, ~3 giờ
- **Mục tiêu chính**: Triển khai thực tế hệ thống Ichimoku đã học vào các mã cổ phiếu cụ thể, từ phân tích đến vào lệnh và quản trị vị thế
- **Kiến thức tiên quyết**: Đã hoàn thành Bài 1-5 về lý thuyết Ichimoku, quản trị rủi ro, và xây dựng hệ thống giao dịch

## Tóm Tắt Các Ý Trọng Tâm

- **Hệ thống giao dịch cần có điều kiện CẦN (cấu trúc chuẩn bị) trước khi xem xét điều kiện ĐỦ (tín hiệu mua/bán)**
- **Quản trị vị thế theo 3 unit**: mỗi unit rủi ro 0.3%, tổng tối đa 30 unit (10% tài khoản)
- **Stop-loss linh hoạt**: có thể đặt theo Kijun, nến, hoặc Span B tùy phong cách
- **Tuyệt đối tuân thủ hệ thống**: không suy nghĩ hay cảm tính khi đã vào lệnh, để hệ thống và xác suất quyết định
- **Tránh mua đuổi**: không mua vào các vùng tăng/giảm sốc, gap liên tiếp, hoặc biên độ lớn
- **Backtest quan trọng**: dùng lịch sử 20 giao dịch để đánh giá và điều chỉnh hệ thống
- **Kết hợp công cụ QMV**: Screener, Blackbox, phân tích cơ bản để tạo danh mục cô đặc trước khi áp dụng Ichimoku
- **Kiên nhẫn chờ cơ hội**: thị trường luôn có cơ hội mới, đừng tiếc nuối khi bỏ lỡ

## Mục Lục Theo Thời Gian

1. [00:00-03:00] Giới thiệu - Mục tiêu buổi học thực hành
2. [03:00-13:00] File theo dõi giao dịch và quản trị danh mục
3. [13:00-27:00] Phân tích SSI - Xác định điểm vào Unit 1
4. [27:00-38:00] Quản trị stop-loss và vào Unit 2-3
5. [38:00-51:00] Chiến lược trailing stop theo 3 cấp độ
6. [51:00-1:10:00] Xử lý tình huống stop-loss và vào lại lệnh
7. [1:10:00-1:40:00] Q&A - Giải đáp thắc mắc về hệ thống
8. [1:40:00-2:10:00] Phân tích các mã cụ thể: VND, ITC, CTI, VCI, PVT
9. [2:10:00-2:50:00] Phân tích nhóm Viettel: VTP, CTR, VGI
10. [2:50:00-3:02:00] Tổng kết và hẹn buổi sau

## Nội Dung Chi Tiết Theo Thời Gian

### [00:00-03:00] Mở Đầu và Định Hướng Buổi Học

**Ý chính:**
- Các buổi trước đã học xong lý thuyết, hôm nay thực hành 100%
- Mục tiêu: triển khai hệ thống vào mã cụ thể, từ phân tích → vào lệnh → quản trị → thoát lệnh
- Sẽ phân tích SSI làm ví dụ chi tiết, sau đó các học viên đề xuất mã để cùng phân tích

**Chuẩn bị:**
- File Excel theo dõi giao dịch sẽ được chia sẻ
- Lấy giá live từ cophieu68/DNSE

### [03:00-13:00] Hệ Thống Theo Dõi và Quản Trị Danh Mục

**File theo dõi giao dịch:**
- Tự động cập nhật giá live từ cophieu68
- Theo dõi từng unit: giá vào, ATR, stop-loss, khối lượng
- Mục đích kép:
  1. Theo dõi danh mục hàng ngày
  2. Lưu nhật ký để đánh giá hiệu suất sau 20 giao dịch

**Nguyên tắc quản trị:**
- **1 giao dịch = tất cả các unit của 1 mã** (ví dụ: 3 unit SSI = 1 giao dịch)
- **Tối thiểu 20 giao dịch** trước khi đánh giá hệ thống
- Mỗi giao dịch ghi đầy đủ: giá vào/ra, stop-loss, lời/lỗ, lý do

**Quy tắc rủi ro:**
- Mỗi unit: tối đa 0.3% tổng vốn
- Mỗi mã: tối đa 3 unit = 0.9% rủi ro
- Toàn danh mục: tối đa 30 unit = 10% rủi ro khi full vị thế

### [13:00-27:00] Phân Tích SSI - Tìm Điểm Vào Unit 1

**Bối cảnh thị trường [khung tuần]:**
- Sau đợt giảm mạnh, hình thành sóng N: giảm → tăng → giảm
- Đáy thứ 2 cao hơn đáy thứ 1 → **cấu trúc chuẩn bị**
- Thời gian cân bằng với các sóng trước → khả năng sóng Y tiếp theo cao

**Điều kiện CẦN đã thỏa:**
- 3 nhịp giảm rõ ràng (hoặc 2 nhịp San-Poh)
- Đáy sau cao hơn đáy trước
- Giá bắt đầu ổn định, không còn gap/sập mạnh

**Tín hiệu vào Unit 1 [00:27:00]:**
- Nến xanh đóng cửa **trên Kijun và Span B**
- Tenkan cắt lên Kijun
- Chiku cắt lên đường giá
- → **Vào tại 24,000** (giả sử)

**Tính toán position sizing:**
```
ATR(20) = 600 (ví dụ)
N = 600
Stop-loss = giá vào - 2N = 24,000 - 1,200 = 22,800
Khối lượng = (0.3% × tổng vốn) ÷ 1,200 = 2,100 cổ phiếu
```

**Nguyên tắc quan trọng:**
- Stop-loss cứng ở 2N, **không thay đổi**
- Nếu nến breakout mạnh, có thể kéo trailing stop lên dưới đáy nến breakout

### [27:00-38:00] Vào Unit 2 và Unit 3

**Điều kiện vào Unit 2 [00:36:00]:**
- Giá phá lên khỏi mây (Span B)
- Nến xanh đóng cửa cao
- Có thể chờ retest Kijun hoặc vào ngay nếu xu hướng rõ ràng
- **Vào tại 25,700** (ví dụ - đỉnh nến breakout)

**Tính lại position sizing:**
```
ATR(20) = 600 (cập nhật)
Stop-loss Unit 2 = 24,500 (dưới nến breakout hoặc theo Kijun)
Khối lượng Unit 2 = 2,500 cổ phiếu
```

**Điều kiện vào Unit 3:**
- Khoảng cách từ Unit 2: **1N hoặc 2N** (tùy phong cách)
- Hoặc chia đều 3 phiên liên tiếp (giảm rủi ro thời gian T+2)
- Nguyên tắc: **tổng 3 unit không vượt quá 1% rủi ro**

### [38:00-51:00] Chiến Lược Trailing Stop 3 Cấp Độ

**Phương án 1: Đặt chung 1 stop-loss cho toàn bộ vị thế**
- Đặt tại **Span B** (bảo thủ nhất)
- Mục tiêu: giữ lệnh đến tận cùng xu hướng
- Khi giá phá Span B → đóng toàn bộ 3 unit

**Phương án 2: Đặt riêng 3 stop-loss (linh hoạt hơn)**
1. **Unit 1**: dưới đáy nến breakout → kéo theo từng nến mạnh
2. **Unit 2**: theo Kijun → kéo khi Kijun đi ngang
3. **Unit 3**: theo Span B → giữ đến cuối xu hướng

**Ưu/nhược điểm:**
- **Phương án 1**: ít bị rung, lợi nhuận tối đa, nhưng chấp nhận rủi ro cao hơn
- **Phương án 2**: an toàn hơn, ít rủi ro, nhưng có thể bị đóng sớm

**Khi nào siết chặt stop-loss:**
- Cuối xu hướng (nhiều dấu hiệu đỉnh)
- Sau nến tăng mạnh/gap (khả năng kịch sức)
- Vùng kháng cự mạnh trên khung lớn
- Đầu xu hướng: để xa 2 nến; Cuối xu hướng: siết sát nến gần nhất

### [51:00-1:10:00] Xử Lý Stop-Loss và Tái Vào Lệnh

**Tình huống bị stop-loss [00:38:50-40:00]:**
- Giá phá Kijun → Unit 2 bị đóng
- Unit 1 vẫn giữ (stop-loss ở sâu hơn)
- **Tâm thế**: chấp nhận mất 0.3%, bình tĩnh chờ tín hiệu mới

**Tái vào lệnh sau khi bị stop:**
- Chờ giá hồi xuống, retest Kijun/Span B
- Có nến xanh hỗ trợ → vào lại Unit mới
- **Không mua đuổi** nếu tăng liên tục sau khi stop

**Nguyên tắc "Lạnh lùng và Tàn nhẫn" [00:33:00-00:35:00]:**
- Hệ thống cho phép vào → vào không suy nghĩ
- Hệ thống yêu cầu thoát → thoát ngay không thương lượng
- Thắng/thua do thị trường và xác suất, không phải cảm tính
- "Suy nghĩ khi xây dựng hệ thống, không suy nghĩ khi giao dịch"

**Nguyên tắc kéo trailing stop:**
- Hằng ngày kiểm tra và điều chỉnh lệnh điều kiện
- Kéo lên khi Kijun/Span B/nến di chuyển lên
- **KHÔNG được tự ý đóng lệnh** khi chưa có tín hiệu

### [1:10:00-1:40:00] Q&A - Giải Đáp Chi Tiết

**Q: Vào Unit 2-3 dựa vào gì?**
- **Theo thời gian**: 3 phiên liên tiếp (an toàn với T+2)
- **Theo giá**: mỗi lần tăng 1N hoặc 2N từ unit trước
- Sau khi vào Unit 1, không còn dùng tín hiệu giao cắt, mà dùng khoảng cách N

**Q: Stop-loss ngẫu nhiên hay có công thức?**
- **Công thức rõ ràng**:
  - Unit 1-2: theo Kijun hoặc nến breakout
  - Unit 3: theo Span B
- Không phải cảm tính, mà theo vai trò Kijun/Span B trong Ichimoku

**Q: ATR nên dưới bao nhiêu để hạn chế rủi ro?**
- Tuân thủ **2N** (Đức Lê) hoặc tùy chọn 3N (giảm bị stop, tăng rủi ro)
- Quan trọng: **nhất quán** trong toàn bộ 20 giao dịch để đánh giá hiệu suất
- ATR cao ở vùng đỉnh = biến động lớn = **không nên vào thêm lệnh mới**

**Q: Danh mục nên có bao nhiêu mã?**
- **6-10 mã** là tối ưu cho nhà đầu tư cá nhân
- Không quá ít (rủi ro tập trung), không quá nhiều (khó quản lý)

**Q: Phân tích vĩ mô, cơ bản có quan trọng không?**
- Sẽ học chi tiết ở Bài 8
- Dùng **Screener/Blackbox** lọc → thu hẹp danh mục 3-10 mã → áp dụng Ichimoku
- Ichimoku chỉ dùng cho **timing** (khi nào vào/ra), không chọn mã

**Q: Nếu đầu phiên đã trần/sàn, không mua được?**
- **KHÔNG mua đuổi** sau trần/sàn/gap lớn
- Chờ hồi về, tạo cấu trúc, sau đó vào an toàn hơn
- Dùng lệnh điều kiện (Buy Stop/Buy Limit) nếu muốn tự động

**Q: Tại sao chia 3 unit thay vì mua 1 lần?**
- Giảm rủi ro **thời gian** (T+2): mua 3 phiên khác nhau
- Giảm rủi ro **giá**: nếu sập sau Unit 1, chỉ mất 0.3% thay vì 0.9%
- Nếu tăng tiếp:

 Unit 1 hòa/lời nhẹ + Unit 2-3 lời → tổng vẫn lời

### [1:40:00-2:10:00] Phân Tích Các Mã Cụ Thể

**VND [01:16:00-01:26:00]:**
- **Khung tuần**: sóng N chưa rõ, có thể 2 sóng hoặc 3 sóng giảm, thời gian chưa cân bằng
- **Khung ngày**: chưa vượt Kijun, giá xuyên qua Span B chưa ổn định
- **Đánh giá**: chờ thêm, chưa có cấu trúc chuẩn bị rõ ràng

**ITC [01:57:00-02:02:00]:**
- 3 sóng giảm San-Poh rõ ràng trên khung tuần
- Khung ngày: có hỗ trợ, nhưng sóng tăng yếu
- **Đánh giá**: chờ hình thành đáy kép (đáy cao hơn) hoặc chữ V rõ ràng hơn

**CTI [02:06:00-02:09:00]:**
- Tương tự ITC, 3 nhịp giảm
- Khung tuần: Kijun đi ngang, có dấu hiệu hồi
- **Đánh giá**: chờ retest rõ ràng hơn

**VCI [02:39:00-02:44:00]:**
- Đang trong sóng giảm mạnh (3 sóng xuống), chưa có dấu hiệu dừng
- Tăng sốc từ đáy → không bền, dễ sập lại
- **Đánh giá**: KHÔNG mua, chờ cấu trúc đáy cao hơn và ổn định

**PVT [02:41:00-02:43:00]:**
- Khung tuần: không có 3 sóng rõ ràng, xu hướng yếu
- Khung ngày: chưa vượt mây, Kijun/Span B chưa hỗ trợ hiệu quả
- **Đánh giá**: chưa rõ ràng, nên thận trọng hoặc bỏ qua

**PET [02:43:00-02:50:00]:**
- Nhiều gap sàn liên tiếp → có thể San-Ku (tín hiệu kịch sức về đáy)
- **NHƯNG**: KHÔNG bắt đáy, chờ cấu trúc chuẩn bị
- Điểm vào tốt: sau khi có 2 đáy và nến xanh đóng trên Kijun với xác nhận

### [2:10:00-2:50:00] Phân Tích Nhóm Viettel (VTP, CTR, VGI)

**VTP [02:51:00-02:57:00] - MÃ ĐÁNG CHÚ Ý:**

**Điều kiện CẦN [02:53:00]:**
- 3 sóng giảm rõ ràng với gap liên tiếp → San-Ku → kịch sức đáy
- Đáy sau cao hơn đáy trước → **cấu trúc chuẩn bị lớn và rõ ràng**
- Sóng giảm thứ 3 yếu dần (nến sát nhau, không còn gap)

**Tín hiệu vào [02:54:30]:**
- **Nến hội tụ**: Tenkan cắt Kijun + Chiku cắt giá + giá cắt Kijun = **3 tín hiệu cùng lúc**
- Vào cuối phiên hoặc ATC khi nến xanh đóng trên Kijun
- Khối lượng giao dịch tăng mạnh, vượt trung bình 20 phiên

**Đánh giá:**
- **Rất mạnh**, cấu trúc rõ ràng nhất trong nhóm
- Giảng viên đã vào lệnh, khuyến khích học viên theo
- **Khuyến nghị**: mua mạnh dạn, stop-loss 2N dưới nến vào

**CTR:**
- Hoàn toàn tương tự VTP, cùng nhóm Viettel
- Giảng viên đã phân tích trong room chat, đánh giá tích cực

**VGI [02:57:00-03:01:00]:**
- **Yếu hơn** VTP và CTR đáng kể
- Không có 3 sóng giảm rõ ràng, chỉ "trôi xuống"
- Chiku chưa cắt giá, tín hiệu chưa đủ mạnh
- **Khuyến nghị**: có thể thử vào 1 unit nếu tin vào nhóm Viettel, dùng lệnh điều kiện (Buy Stop/Limit) để tối ưu giá vào, nhưng không ưu tiên bằng VTP/CTR

### [02:50:00-03:02:00] Tổng Kết và Kế Hoạch Buổi Sau

**Tâm thế quan trọng nhất:**
1. **Tuân thủ hệ thống tuyệt đối** - không suy nghĩ khi đã vào lệnh
2. **Chấp nhận stop-loss** - 0.3-0.6% là chi phí kinh doanh bình thường
3. **Kiên nhẫn** - cơ hội luôn có, đừng FOMO

**Kế hoạch buổi 7-8 (tuần sau):**
- **Buổi 7**: Backtest hệ thống bằng Python, test các biến thể (KG1, KG2, KM1, KM2, exit khác nhau)
- **Buổi 8**: Kết hợp Ichimoku + Screener + Blackbox + phân tích cơ bản QMV → hệ sinh thái hoàn chỉnh từ A-Z

**Tài liệu sẽ chia sẻ:**
- File Excel theo dõi giao dịch (miễn phí, tự chỉnh sửa được)
- Code Python backtest (cho ai muốn)

## Hệ Thống/Phương Pháp Chi Tiết

### Hệ Thống The Turtle (Richard Dennis) - Áp Dụng Vào Ichimoku

**Mục đích:**
Quản trị vị thế theo từng đợt (unit) để tối đa hóa lợi nhuận xu hướng, giới hạn rủi ro thua lỗ

**Thành phần:**
1. **Unit sizing**: Tính khối lượng dựa trên ATR và % rủi ro
2. **Entry rules**: 3 unit vào lần lượt khi giá tăng 1N-2N (hoặc 3 phiên liên tiếp)
3. **Stop-loss**: 2N từ giá vào ban đầu (cứng), sau đó trailing theo Kijun/Span B/nến
4. **Exit rules**: Theo hệ thống (không tự ý), chỉ thoát khi phá Span B hoặc tín hiệu bán rõ ràng

**Công thức:**
```
N = ATR(20)
Stop-loss ban đầu = Giá vào - 2N
Khối lượng = (0.3% × Tổng vốn) ÷ (2N)
Rủi ro mỗi unit = 0.3% tổng vốn
Tổng rủi ro 3 unit = 0.9% (hoặc tối đa 1%)
```

**Ưu điểm:**
- Giới hạn rủi ro rõ ràng, minh bạch
- Tận dụng xu hướng lớn (không giới hạn lợi nhuận - "go to the moon")
- Tâm lý vững vàng (hệ thống quyết định thay vì cảm tính)
- Có thể quản lý 6-10 mã đồng thời

**Nhược điểm:**
- Cần kỷ luật cao ("lạnh lùng và tàn nhẫn")
- Có thể bị stop-loss nhiều lần ở vùng sideways
- Đòi hỏi backtest để tối ưu cho thị trường Việt Nam

**Điều kiện áp dụng:**
- Thị trường có xu hướng rõ ràng (không dùng trong sideways lộn xộn)
- Đã có cấu trúc chuẩn bị (điều kiện CẦN)
- ATR ổn định (không quá cao so với lịch sử)

**Giả định:**
- Xu hướng kéo dài đủ để bù đắp các lần stop-loss
- Xác suất thắng ~40%, nhưng thắng lớn hơn thua nhiều lần (R:R > 3:1)

### Chiến Lược Đánh Nến (Đức Lê)

**Mục đích:**
Tối ưu giá vào ngay phiên tiếp theo sau tín hiệu, tránh mua trần/gap cao

**Tình huống:**
- Phiên trước có tín hiệu mua rõ ràng
- Phiên sau chưa biết mở cửa/đóng cửa ra sao

**Cách thực hiện:**

**Trường hợp 1: Mở cửa bằng/thấp hơn đóng cửa hôm trước**
→ Đặt **Buy Stop** trên giá mở cửa
- Nếu tăng → khớp lệnh tự động
- Nếu giảm → không khớp, hủy và quan sát

**Trường hợp 2: Mở cửa gap cao**
→ Đặt **Buy Limit** tại giá đóng cửa hôm trước
- Nếu hồi về retest → khớp lệnh
- Nếu tăng thẳng → bỏ lỡ → CHẤP NHẬN, đừng đuổi

**Trường hợp 3: Tăng trần/gap quá lớn**
→ KHÔNG mua, chờ hồi về tạo cấu trúc mới (San-Poh)

**Ưu điểm:**
- Không bị FOMO mua cao
- Tự động hóa được qua lệnh điều kiện
- Tiết kiệm thời gian (có thể đặt cho 5-7 mã cùng lúc)

**Nhược điểm:**
- Có thể bỏ lỡ nếu tăng mạnh liên tục (nhưng đó là lựa chọn an toàn)

### Quy Tắc Vàng Về Tín Hiệu

**5 Tín Hiệu Mua Cơ Bản (cần có điều kiện CẦN trước):**
1. **San-Pei** (3 người lính trắng) - mua ngay
2. **San-Poh** (3 sóng giảm hoàn chỉnh) - mua khi breakout
3. **Giá cắt lên Kijun** - tín hiệu mua sớm
4. **Tenkan cắt Kijun** - tín hiệu mua sớm
5. **Chiku cắt lên giá** - tín hiệu mua sớm

**Phân loại tín hiệu:**
- **Tín hiệu mua sớm** (số 3-5): chỉ dùng KHI đã có cấu trúc chuẩn bị
- **Tín hiệu tam hợp trí mạng**: Tenkan cắt Kijun + Chiku cắt giá + giá phá Kumo → dùng khi KHÔNG có cấu trúc chuẩn bị

**Sai lầm thường gặp:**
- Chỉ nhìn tín hiệu, bỏ qua điều kiện CẦN → giống "gà Turtle" (win rate thấp)
- Mua đuổi sau gap/trần → rủi ro cực cao
- Tự ý đóng lệnh khi chưa có tín hiệu thoát

## So Sánh/Ưu Nhược Điểm

### Ichimoku vs. EMA/MA

| Tiêu chí | Ichimoku (Kijun/Span B) | EMA/MA |
|----------|-------------------------|--------|
| **Đường trung tâm** | Rõ ràng, đi ngang tạo vùng hỗ trợ/kháng cự | Bám sát giá, không có vùng trung tâm rõ |
| **Dự báo tương lai** | Span A/B chiếu về phía trước 26 phiên | Chỉ hiện tại/quá khứ |
| **Vai trò trong xu hướng** | Xác định xu hướng mạnh/yếu (giá trên/dưới Kijun/Span) | Chỉ xác định hướng đi |
| **Tín hiệu vào lệnh** | Cần điều kiện CẦN + tín hiệu | Chỉ dựa vào giao cắt |
| **Sideways** | Dễ nhận diện (Kijun/Span B ngang) | Khó nhận diện |

**Kết luận**: Ichimoku phù hợp hơn cho **trading có hệ thống** nhờ vai trò rõ ràng của từng đường và khả năng dự báo.

### Stop-Loss: 1 Chung vs. 3 Riêng

| Phương án | Ưu điểm | Nhược điểm | Phù hợp với |
|-----------|---------|------------|-------------|
| **1 Stop (Span B)** | Lợi nhuận tối đa, ít bị rung | Áp lực tâm lý cao, cần tinh thần "thép" | Người kinh nghiệm, chấp nhận rủi ro |
| **3 Stop riêng** | An toàn, đỡ áp lực | Có thể mất lợi nhuận lớn | Người mới, thận trọng |

## Q&A / Giải Đáp Nhầm Lẫn

**Q: Có phải cứ Tenkan cắt Kijun là mua?**
A: KHÔNG! Phải có **điều kiện CẦN** trước (cấu trúc chuẩn bị: 3 sóng giảm, đáy sau cao hơn đáy trước). Tín hiệu chỉ có ý nghĩa KHI đã có điều kiện CẦN. [00:09:00-00:10:00]

**Q: Stop-loss có cứng nhắc quá không?**
A: Có thể linh hoạt: dùng 1 stop-loss (Span B) cho toàn bộ vị thế, hoặc 3 stop-loss riêng (nến/Kijun/Span B). Quan trọng là **nhất quán** để đánh giá hiệu suất sau này. [00:47:00-00:51:00]

**Q: Nếu bỏ lỡ điểm vào có tiếc không?**
A: KHÔNG tiếc! Thị trường như xe buýt, chuyến này đi rồi có chuyến khác. Quan trọng là giữ vốn, đừng FOMO mua đuổi. Tiền còn nguyên trong túi, cơ hội luôn có. [02:31:00-02:32:00]

**Q: Tại sao cuối xu hướng hay có gap kịch sức?**
A: Tâm lý đám đông đạt cực độ [01:31:00-01:36:00]:
- Đầu xu hướng: nghi ngờ, ít người tin
- Giữa xu hướng: nhiều người nhận ra, tham gia
- Cuối xu hướng: TẤT CẢ đều lạc quan → ai cũng mua → hết người mua mới → sập
- Gap/trần liên tiếp = FOMO cực độ = tín hiệu đảo chiều

**Q: VN-Index giảm thì mã của tôi có tăng được không?**
A: CÓ thể! VN-Index là trung bình thị trường. Luôn có mã mạnh hơn/yếu hơn trung bình. Nếu hệ thống cho tín hiệu mua và mã có cơ bản tốt (nhóm Viettel chẳng hạn), cứ mua. [02:56:00-02:58:00]

**Q: Khung tuần vs khung ngày - dùng khung nào để vào lệnh?**
A: Khung tuần để **đánh giá tổng quan** (vùng nào, sóng nào). Khung ngày để **tìm tín hiệu vào/ra**. Nếu chờ khung tuần mới vào thì quá muộn. [02:08:00-02:10:00]

**Q: Trailing stop có phải kéo hằng ngày không?**
A: CÓ, kiểm tra hằng ngày. Dùng lệnh điều kiện (Sell Stop) đặt sẵn, cuối ngày điều chỉnh nếu Kijun/Span B/nến thay đổi. Nếu không kịp trong phiên, sáng hôm sau phải đóng ngay nếu đã phá stop. [01:40:00-01:46:00]

**Q: Tại sao phải chia 3 unit, không mua 1 lần cho nhanh?**
A: Hai lý do [01:27:00-01:30:00]:
1. **Rủi ro thời gian** (T+2): mua 3 phiên → nếu sập, chỉ mất 1-2 unit thay vì cả 3
2. **Rủi ro giá**: nếu sập sau Unit 1, chỉ mất 0.3%. Nếu tăng tiếp → Unit 1 hòa/lời + Unit 2-3 lời → tổng vẫn lời

**Q: Tổng rủi ro 10% có cao không?**
A: Chấp nhận được [02:19:00-02:21:00]:
- Mất 10% = thua toàn bộ 30 unit (rất hiếm)
- Roto đến 48% (quá cao cho quỹ)
- Đức Lê: 10% là mức thoải mái, có thể nâng 0.5-0.6%/unit nếu chấp nhận

## Bài Tập/Hành Động Cần Làm

### Ngay sau buổi học:
1. **Tải file Excel theo dõi** (sẽ gửi ngày mai) và làm quen với cấu trúc
2. **Chọn 1-2 mã** có cấu trúc chuẩn bị rõ ràng để theo dõi hàng ngày (ví dụ: VTP, CTR)
3. **Thiết lập lệnh điều kiện** (Buy Stop/Limit) cho phiên thứ 2 (nếu đã có tín hiệu)

### Trong tuần tới:
4. **Thực hành với 20 giao dịch**:
   - Mỗi giao dịch = tất cả unit của 1 mã
   - Ghi đầy đủ vào file Excel: giá vào/ra, stop-loss, lời/lỗ, lý do
   - Mục tiêu: hoàn thành 20 giao dịch để đánh giá hệ thống (Bài 8)

5. **Luyện tập nhận diện**:
   - Cấu trúc chuẩn bị (3 sóng giảm, đáy sau cao hơn)
   - Điểm Henkabi (dùng công cụ đo thời gian)
   - Vai trò Kijun/Span B (trung tâm/hỗ trợ/kháng cự)

6. **Theo dõi hằng ngày**:
   - Kiểm tra và điều chỉnh trailing stop
   - Tìm tín hiệu mới trên danh mục theo dõi
   - Chia sẻ phân tích trong room KT06

### Chuẩn bị cho Buổi 7-8:
7. Tổng hợp kết quả 20 giao dịch (nếu đủ)
8. Chuẩn bị câu hỏi về backtest Python (nếu quan tâm)
9. Ôn lại kiến thức Screener/Blackbox QMV

## Tài Nguyên Được Đề Cập

**Công cụ:**
- TradingView (khuyên dùng tài khoản DNSE - miễn phí, dữ liệu chính xác)
- Fire-Ant (thay thế, nhưng dữ liệu có thể khác TradingView)
- Công ty chứng khoán: lệnh điều kiện (Sell Stop, Buy Stop, Buy Limit)
- File Excel theo dõi giao dịch (sẽ chia sẻ)

**Kiến thức tham khảo:**
- Jesse Livermore: vào thử unit, thường phải 2-3 lần mới bắt được trend
- Richard Dennis (The Turtle): hệ thống quản trị vị thế
- Howard Marks: chu kỳ tâm lý thị trường (nghi ngờ → tin tưởng → đồng thuận)
- Dr. Curtis Faith: câu chuyện Heating Oil (Bài 1)

**Room/Cộng đồng:**
- Room KT06: Q&A, chia sẻ phân tích
- QMV Đầu Tư (hội viên): bài viết về tâm lý thị trường (Howard Marks)

## Từ Điển Thuật Ngữ

**Thuật ngữ Ichimoku:**
- **Henkabi**: Ngày biến đổi - điểm thời gian có khả năng đảo chiều dựa trên thời gian
- **San-Ku**: 3 gap - tín hiệu kịch sức (đỉnh/đáy)
- **San-Poh** (P-O-H): 3 nhịp sóng hoàn chỉnh (tăng hoặc giảm)
- **San-Pei** (P-E-I): 3 người lính trắng - 3 nến xanh liên tiếp tăng đều
- **Kakugi**: Khoảng cách về thời gian giữa các sóng
- **Kumo**: Mây Ichimoku (vùng giữa Span A và Span B)

**Thuật ngữ giao dịch:**
- **Unit**: Đơn vị vị thế, mỗi mã chia tối đa 3 unit
- **N**: Giá trị ATR(20) - đại diện cho biến động trung bình
- **2N**: Khoảng cách stop-loss chuẩn (gấp đôi ATR)
- **Trailing stop**: Stop-loss động, kéo lên theo giá tăng
- **ATC**: At The Close - lệnh khớp tại giá đóng cửa

**Tâm lý thị trường:**
- **FOMO**: Fear Of Missing Out - sợ bỏ lỡ, mua đuổi
- **Tăng trong nghi ngờ**: Đầu xu hướng, ít người tin
- **Gap kịch sức**: Gap cuối cùng trước khi đảo chiều
- **Engulfing**: Nến nhấn chìm (nến sau nuốt chửng nến trước)

**Mô hình giá:**
- **Cấu trúc chuẩn bị**: 3 sóng giảm + đáy sau cao hơn đáy trước
- **Đáy kép**: 2 đáy ngang nhau hoặc đáy 2 cao hơn
- **Chữ V**: Giảm mạnh rồi tăng mạnh ngay, không tích lũy
- **Retest**: Quay lại test vùng hỗ trợ/kháng cự đã vượt qua

## Nguyên Tắc Vàng Cần Ghi Nhớ

### Về Tâm Thế

1. **"Lạnh lùng và tàn nhẫn"**: Hệ thống quyết định, không cảm tính [00:32:00-00:33:00]
2. **Suy nghĩ KHI xây dựng hệ thống**, không suy nghĩ KHI giao dịch [00:11:00]
3. **Stop-loss = chi phí kinh doanh**, như thuê mặt bằng, nhân viên - chấp nhận vui vẻ [02:51:00]
4. **Mất 1 cơ hội ≠ mất tiền**: Tiền còn nguyên, cơ hội luôn có [02:32:00]

### Về Kỹ Thuật

5. **Điều kiện CẦN trước, tín hiệu sau** - đây là điểm phân biệt với "gà Turtle" [00:05:00-00:10:00]
6. **ATR cao = rủi ro cao = KHÔNG vào thêm lệnh**, chỉ quản trị lệnh cũ [01:10:00-01:12:00]
7. **Đầu xu hướng: stop xa; Cuối xu hướng: stop sát** [00:52:00-00:54:00]
8. **Không giới hạn lợi nhuận, chỉ giới hạn rủi ro** - sức mạnh của Turtle [00:31:00]
9. **Nến breakout mạnh → kéo stop lên ngay**, không chờ [00:33:00-00:36:00]
10. **Tuyệt đối không tự ý đóng lệnh** - chờ hệ thống, đặt Sell Stop và để yên [01:03:00]

### Về Quản Trị

11. **6-10 mã** là tối ưu, quản lý được và đa dạng đủ [01:53:00]
12. **30 unit tối đa** trên toàn thị trường (10% rủi ro max) [02:18:00]
13. **20 giao dịch tối thiểu** trước khi đánh giá/điều chỉnh hệ thống [00:04:00]
14. **Nhất quán > Hoàn hảo**: Dùng 1N hay 2N không quan trọng bằng nhất quán [01:44:00]

### Về Tâm Lý Thị Trường

15. **Tăng/Giảm sốc = Rủi ro cao** - chờ ổn định mới vào [00:18:00-00:20:00]
16. **Gap đầu = khởi đầu xu hướng; Gap cuối = kịch sức kết thúc** [01:00:00-01:07:00]
17. **Đa số mất tiền ở vùng sideways biên độ lớn** - cứ vào/ra liên tục cắt lỗ [01:12:00-01:13:00]

## Trích Dẫn Quan Trọng

1. _"Có điều kiện cần xong, chúng ta mới nói chuyện tín hiệu. Khi cả hai cùng hội tụ, chúng ta phải hành động theo hệ thống."_ [00:09:00]

2. _"Suy nghĩ khi xây dựng hệ thống và backtest. Sau đó cứ thế mà đánh thôi, đừng nghĩ nữa."_ [00:11:00-00:12:00]

3. _"Thắng thua một giao dịch là do thị trường và xác suất. Chúng ta đã vào lệnh thì không còn cảm tính nữa - lạnh lùng, tàn nhẫn."_ [00:10:00]

4. _"Không bao giờ chúng ta đến với thị trường. Thị trường đến với chúng ta thì chúng ta vui vẻ chấp nhận."_ [01:03:00]

5. _"Cơ hội giống như xe buýt: chuyến này đi rồi, chuyến khác sẽ đến. Cứ yên tâm ngồi ở sân ga chờ, đừng nhảy lên xe rồi gãy tay."_ [02:32:00]

## Lưu Ý Đặc Biệt

### Khi Nào KHÔNG Nên Vào Lệnh

❌ **Tuyệt đối KHÔNG:**
1. Nhiều gap liên tiếp (San-Ku) mà chưa có cấu trúc chuẩn bị
2. Tăng/giảm trần liên tiếp nhiều phiên
3. Biên độ giao động quá lớn (ATR tăng đột biến)
4. Giá xuyên lên/xuống Tenkan liên tục (chưa ổn định)
5. Kijun đi xuống trong khi giá cắt lên Tenkan (mâu thuẫn)
6. Chưa có 3 nhịp sóng (San-Poh) hoàn chỉnh ở đáy/đỉnh
7. Nến spinning top (con xoay) liên tiếp → đấu tranh dữ dội, chưa rõ thắng thua

### Khi Nào NÊN Vào Lệnh

✅ **Mua mạnh dạn khi:**
1. Có đầy đủ cấu trúc chuẩn bị (3 sóng giảm, đáy sau cao hơn)
2. Nến xanh đóng trên Kijun + Span B
3. Tenkan cắt Kijun + Chiku cắt giá (tam hợp trí mạng)
4. Giá ổn định trên Tenkan (không xuyên qua liên tục)
5. Khối lượng tăng khi breakout
6. ATR ổn định (không quá cao so với vùng vào Unit 1)
7. Khung tuần hỗ trợ (chưa phải vùng đỉnh, còn không gian phát triển)

### Công Cụ Miễn Phí Đủ Dùng

**Không cần trả phí:**
- TradingView bản Free + tài khoản DNSE (miễn phí) → đủ Ichimoku + ATR
- Fire-Ant (miễn phí) → có Ichimoku
- Công ty chứng khoán bất kỳ → lệnh điều kiện
- File Excel tự làm hoặc dùng file giảng viên chia sẻ

**Chỉ cần:**
- Ichimoku (Tenkan, Kijun, Chiku, Span A, Span B)
- ATR(20)
- Khối lượng với MA(20)

## Các Tình Huống Thực Tế Đã Phân Tích

### Case Study 1: SSI [00:13:00-01:10:00]

**Bối cảnh:**
- Ngày 9/4/2025: sau chuỗi giảm mạnh có gap sàn
- Khung tuần: có thể là Henkabi, bắt đầu sóng Y mới
- Khung ngày: Kijun/Span B trùng nhau tạo vùng trung tâm

**Quy trình thực tế:**

1. **Quan sát ban đầu** [00:19:00-00:24:00]:
   - Biên độ lớn, nến xuyên Tenkan liên tục → KHÔNG vào
   - Chờ biên độ thu hẹp, giá ổn định trên Tenkan

2. **Điểm vào Unit 1** [00:27:00]:
   - Nến xanh đóng trên Kijun, đáy sau cao hơn đáy trước
   - Giá vào: 24,000 | ATR: 700 | Stop-loss: 22,600 | KL: 2,100 CP

3. **Điểm vào Unit 2** [00:36:00]:
   - Nến breakout khỏi mây
   - Giá vào: 24,800 | Stop-loss: 23,600 | KL: 2,500 CP

4. **Bị stop-loss Unit 2** [00:38:50]:
   - Giá sập về Kijun, phá stop Unit 2
   - Unit 1 vẫn giữ (stop sâu hơn)
   - Tổng lỗ: 0.3% (Unit 2) + 0.15% (Unit 1 hòa) ≈ 0.45%

5. **Vào lại** [00:42:00]:
   - Tenkan cắt Kijun + Chiku cắt giá → vào Unit 1 mới tại 24,500
   - Retest Kijun thành công → vào Unit 2 tại 25,700

6. **Quản trị trailing stop** [00:51:00-01:10:00]:
   - Unit 1: kéo theo nến breakout
   - Unit 2: kéo theo Kijun
   - Unit 3: giữ tại Span B
   - Kéo dần lên khi giá tăng, đóng lần lượt khi có tín hiệu

**Kết quả:**
- Lợi nhuận: ~70% từ đáy đến đỉnh (nếu vào tốt)
- Thời gian: vài tháng
- Số lần stop: 1-2 lần (chi phí bình thường)

### Case Study 2: VTP [02:51:00-02:57:00]

**Tín hiệu CỰC MẠNH:**
- 3 sóng giảm rõ ràng với San-Ku (gap sàn liên tiếp)
- Sóng 3 yếu dần (nến sát nhau) → hết lực bán
- Cấu trúc chuẩn bị lớn: đáy sau cao đáng kể

**Điểm vào lý tưởng:**
- Nến hội tụ 3 tín hiệu: Tenkan cắt Kijun + Chiku cắt giá + giá cắt Kijun
- Vào cuối phiên hoặc ATC
- Khối lượng tăng mạnh xác nhận

**Khuyến nghị:**
- **MUA MẠNH DẠN** - giảng viên đã vào lệnh
- CTR tương tự → cũng mua
- VGI yếu hơn → thận trọng hơn, có thể dùng lệnh điều kiện

## Bài Học Kinh Nghiệm Từ Giảng Viên

### Kinh Nghiệm Thực Chiến

**Về rủi ro:**
- "Tôi chỉ chấp nhận rủi ro 10% (30 unit × 0.3%). Tôi không đủ gan như Roto (48%)." [02:20:00]
- "Tôi không bao giờ tham gia vùng rủi ro cao. Chờ thị trường chậm lại, ổn định, rồi mới vào." [00:18:00]

**Về quản trị stop-loss:**
- "Đầu sóng: để xa 2 nến vì tâm lý thị trường còn ưu ám, FOMO cao, dễ rung." [00:52:00-00:54:00]
- "Cuối xu hướng: siết sát nến gần nhất, đừng trả lại lợi nhuận cho thị trường." [00:54:00]

**Về lựa chọn mã:**
- "Lướt qua 20-30 mã chỉ mất ~30 phút với Ichimoku. Nhìn thoáng qua đã

 biết mã có cơ hội hay không." [02:01:00-02:02:00]
- "Nếu tín hiệu phức tạp, nhiễu loạn → bỏ qua, kiếm mã khác. Thị trường có hàng nghìn mã." [02:12:00]

**Về backtest và code:**
- "Code chỉ cho người đã biết IT. Người không biết dùng TradingView Free + mắt là đủ." [01:47:00]
- "Máy tính khó nhận diện mẫu hình (San-Poh, cấu trúc). Con người nhìn qua 1 cái là thấy ngay." [02:17:00]

**Về tâm lý:**
- "Càng hỏi nhiều, tôi càng thích. Có nghĩa mọi người đang thực hành, đang gặp vấn đề thực tế." [02:29:00]
- "Thấy nhiều anh em trong room nắm bài rất tốt, phân tích chính xác. Ichimoku không khó, chỉ cần thực hành chăm chỉ." [02:28:00]

## Checklist Trước Khi Vào Lệnh

### Bước 1: Phân Tích Khung Tuần (Top-Down)
- [ ] Xác định vùng giá đang ở (đáy/giữa/đỉnh của chu kỳ lớn)
- [ ] Đếm số sóng đã đi (N wave count)
- [ ] Đo thời gian giữa các sóng (Henkabi, Kakugi)
- [ ] Xác định Kijun/Span B khung tuần làm vùng hỗ trợ/kháng cự lớn

### Bước 2: Phân Tích Khung Ngày (Điều Kiện CẦN)
- [ ] Có 3 sóng giảm (hoặc 2 sóng rõ ràng)?
- [ ] Đáy sau cao hơn đáy trước?
- [ ] Biên độ giao động đã thu hẹp?
- [ ] Giá đã ổn định trên Tenkan (không xuyên qua liên tục)?
- [ ] Không còn gap/sập/tăng sốc?

### Bước 3: Tìm Tín Hiệu Vào (Điều Kiện ĐỦ)
- [ ] Có 1 trong 5 tín hiệu mua: San-Pei / San-Poh / Giá cắt Kijun / Tenkan cắt Kijun / Chiku cắt giá?
- [ ] Nến xanh đóng cửa cao, thể hiện sức mạnh?
- [ ] Khối lượng tăng (trên MA 20)?
- [ ] Không phải nến con xoay (spinning top - lưỡng lự)?

### Bước 4: Tính Toán Rủi Ro
- [ ] Đọc ATR(20) hiện tại
- [ ] Tính stop-loss = giá vào - 2N
- [ ] Tính khối lượng = (0.3% tổng vốn) ÷ (2N)
- [ ] Kiểm tra: tổng rủi ro danh mục chưa vượt 10%?

### Bước 5: Đặt Lệnh
- [ ] Vào cuối phiên (ATC) hoặc trước ATC 5-10 phút
- [ ] Hoặc đặt Buy Stop/Limit cho phiên sau (chiến lược đánh nến)
- [ ] Đặt Sell Stop tại mức stop-loss tính toán
- [ ] Ghi vào file theo dõi: mã, giá vào, ATR, stop-loss, KL, lý do

### Bước 6: Quản Trị Hằng Ngày
- [ ] Kiểm tra giá có chạm stop-loss không
- [ ] Kéo trailing stop nếu Kijun/Span B/nến di chuyển lên
- [ ] Tìm điểm vào Unit 2-3 (cách 1N-2N hoặc 1-2 phiên)
- [ ] KHÔNG tự ý đóng lệnh khi chưa có tín hiệu

## Sơ Đồ Quy Trình Giao Dịch Hoàn Chỉnh

```
1. LỌC MÃ (Screener/Blackbox QMV)
   ↓
2. PHÂN TÍCH KHUNG TUẦN (vùng, sóng, thời gian)
   ↓
3. PHÂN TÍCH KHUNG NGÀY (cấu trúc chuẩn bị?)
   ↓ CÓ
4. CHỜ TÍN HIỆU (5 loại tín hiệu mua)
   ↓ CÓ
5. TÍNH TOÁN (ATR, stop-loss, khối lượng)
   ↓
6. VÀO UNIT 1 (0.3% rủi ro)
   ↓
7. ĐẶT SELL STOP + THEO DÕI
   ↓
8. GIÁ TĂNG 1N-2N? → VÀO UNIT 2 (0.3% rủi ro)
   ↓
9. GIÁ TĂNG 1N-2N? → VÀO UNIT 3 (0.3% rủi ro)
   ↓
10. KÉO TRAILING STOP HẰNG NGÀY
    ↓
11. GIÁ PHÁ SPAN B? → ĐÓNG TOÀN BỘ
    ↓
12. GHI VÀO FILE → ĐÁNH GIÁ SAU 20 GIAO DỊCH
```

## Điểm Khác Biệt Ichimoku So Với Cách Học Trên Mạng

### Cách học sai (phổ biến trên mạng):
❌ Tenkan cắt Kijun lên → MUA ngay
❌ Tenkan cắt Kijun xuống → BÁN ngay
❌ Giá cắt Span B lên → MUA ngay
❌ Không quan tâm cấu trúc, không quan tâm vùng

→ **Kết quả**: Win rate thấp (~30-40%), giống "gà Turtle", mua bán máy móc

### Cách học đúng (theo Đức Lê):
✅ **TRƯỚC TIÊN**: Phân tích cấu trúc (3 sóng, đáy cao hơn, vùng ổn định)
✅ **SAU ĐÓ**: Tìm tín hiệu (Tenkan cắt Kijun, v.v.)
✅ Quản trị rủi ro chặt chẽ (0.3% mỗi unit)
✅ Trailing stop theo hệ thống (Kijun/Span B/nến)
✅ Không giới hạn lợi nhuận

→ **Kết quả**: Win rate có thể thấp hơn, nhưng **R:R cao** (3:1, 5:1, 10:1), lợi nhuận dài hạn ổn định

**Triết lý khác biệt:**
- Mạng:
 "Tín hiệu → Hành động"
- Đức Lê: "Cấu trúc → Tín hiệu → Tính toán → Hành động theo hệ thống"

## Công Thức Tính Toán Nhanh

### Position Sizing
```
Bước 1: Đọc ATR(20) từ biểu đồ → N = [giá trị ATR]
Bước 2: Stop-loss = Giá vào - (2 × N)
Bước 3: Khoảng cách giá = |Giá vào - Stop-loss| = 2N
Bước 4: Số tiền rủi ro = 0.3% × Tổng vốn
Bước 5: Khối lượng = Số tiền rủi ro ÷ Khoảng cách giá

Ví dụ:
- Tổng vốn: 300,000,000 VND
- Giá vào: 24,000
- ATR(20): 600 → N = 600
- Stop-loss: 24,000 - 1,200 = 22,800
- Rủi ro: 0.3% × 300M = 900,000 VND
- Khối lượng: 900,000 ÷ 1,200 = 750 CP × 10 = 7,500 CP (làm tròn lô 100)
```

### Kéo Trailing Stop

**Theo Kijun:**
- Mỗi ngày: xem Kijun ở mức giá nào
- Nếu Kijun tăng → kéo stop lên = giá trị Kijun mới
- Dùng lệnh Sell Stop, hủy và đặt lại mỗi ngày

**Theo Nến:**
- Có nến breakout mạnh → kéo stop lên = đáy nến breakout - 1 giá
- Đầu xu hướng: cách 2 nến
- Cuối xu hướng: cách 1 nến (sát nhất)

**Theo Span B:**
- Span B di chuyển lên → kéo stop lên = giá trị Span B tại vị trí giá hiện tại
- Đây là stop cuối cùng, giữ đến tận cùng xu hướng

## Lịch Trình Học Tập

**Bài 1-5**: Lý thuyết nền tảng ✅
**Bài 6** (hôm nay): Thực hành trên mã cụ thể ✅
**Bài 7** (tuần sau): Backtest bằng Python, test các biến thể
**Bài 8** (tuần sau): Kết hợp toàn bộ - Screener/Blackbox/Cơ bản/Ichimoku

## Những Câu Hỏi Nên Tự Hỏi Mình

**Trước khi vào lệnh:**
1. Tôi đã phân tích khung tuần chưa?
2. Có cấu trúc chuẩn bị (3 sóng, đáy cao hơn) chưa?
3. Có tín hiệu rõ ràng chưa?
4. ATR có bình thường không (không quá cao)?
5. Tôi đã tính stop-loss và khối lượng chưa?
6. Tổng rủi ro danh mục đã vượt 10% chưa?
7. Tôi có đang FOMO hay mua đuổi không?

**Khi đang giữ lệnh:**
8. Tôi có đang nghĩ tự đóng lệnh không? (ĐỪNG!)
9. Stop-loss đã được kéo lên theo hệ thống chưa?
10. Có tín hiệu thoát chưa? (Chỉ thoát khi có!)

**Sau khi đóng lệnh:**
11. Tôi đã ghi vào file theo dõi chưa?
12. Tôi có tuân thủ hệ thống không, hay có hành động cảm tính?
13. Bài học gì từ giao dịch này?

## Tổng Kết Buổi 6

### Những Gì Đã Học

**Kỹ năng thực hành:**
- Phân tích từ khung tuần → khung ngày (top-down)
- Nhận diện cấu trúc chuẩn bị vs. chưa sẵn sàng
- Tính toán position sizing theo ATR
- Quản trị trailing stop 3 cấp độ
- Xử lý stop-loss và tái vào lệnh

**Tâm thế giao dịch:**
- Lạnh lùng tuân thủ hệ thống
- Chấp nhận stop-loss như chi phí
- Kiên nhẫn chờ cơ hội đúng
- Không FOMO, không mua đuổi

**Công cụ hỗ trợ:**
- File Excel theo dõi (sẽ có ngày mai)
- Lệnh điều kiện (Buy Stop/Limit, Sell Stop)
- TradingView/Fire-Ant (bản free đủ dùng)

### Những Gì Cần Làm Tiếp

1. **Thực hành 20 giao dịch** - quan trọng nhất!
2. **Ghi chép chi tiết** vào file Excel
3. **Chia sẻ trong room** để học hỏi lẫn nhau
4. **Chuẩn bị câu hỏi** cho Buổi 7-8

### Key Takeaways

> **"Thắng thua một giao dịch không quan trọng. Quan trọng là tuân thủ hệ thống, và trong dài hạn, xác suất sẽ về phe chúng ta."**

> **"Đầu óc để xây dựng và backtest hệ thống. Khi đã triển khai, đừng nghĩ nữa - cứ thế mà đánh!"**

> **"Mất 1 cơ hội ≠ mất tiền. Tiền còn nguyên, cơ hội luôn có. Đừng vội, đừng FOMO."**

---

**Lưu ý**: Bản tóm tắt này được tạo từ transcript buổi học. Mọi người nên xem lại video gốc để nắm rõ hơn các ví dụ trực quan trên biểu đồ.
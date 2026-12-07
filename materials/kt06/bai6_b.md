
# Bài 6: Thực Hành Triển Khai Hệ Thống Ichimoku Trên Cổ Phiếu Thực Tế

- **Giảng viên:** Đức Lê
- **Thời gian:** ~3 giờ (8:00 - 11:00)
- **Mục tiêu chính:** 
  - Triển khai hệ thống Ichimoku vào cổ phiếu thực tế
  - Phân tích và tìm điểm vào lệnh cụ thể trên biểu đồ
  - Quản lý rủi ro và trailing stop-loss
  - Thực hành với nhiều mã cổ phiếu khác nhau
- **Yêu cầu kiến thức:** Nắm vững lý thuyết Ichimoku từ các bài 1-5

## Tóm tắt các ý trọng tâm

- **Nguyên tắc vàng:** Tuân thủ hệ thống một cách nghiêm ngặt - khi có tín hiệu và điều kiện cần đủ thì phải hành động, không suy nghĩ thêm
- **Quản lý vị thế:** Chia lệnh thành 3 units, mỗi unit rủi ro 0.3% tổng vốn, tối đa 30 units trên toàn thị trường
- **Stop-loss strategy:** Sử dụng 3 mức stop-loss riêng biệt theo nến breakout, Kijun, và Span B
- **Điều kiện vào lệnh:** Bắt buộc phải có cấu trúc chuẩn bị (2-3 sóng giảm) + tín hiệu kỹ thuật rõ ràng
- **Tránh vùng rủi ro cao:** Không mua đuổi gap, tránh vùng biến động mạnh, không bắt đáy
- **Kỷ luật thoát lệnh:** Chỉ thoát khi có tín hiệu hoặc chạm stop-loss, tuyệt đối không thoát sớm vì cảm tính
- **File theo dõi:** Sử dụng Excel tracking để quản lý danh mục và đánh giá hiệu suất sau 20 giao dịch

## Nội Dung Theo Thời Gian

1. **[00:00-00:13]** Giới thiệu - Chuyển từ lý thuyết sang thực hành
2. **[00:13-00:27]** Giới thiệu file tracking Excel và mục tiêu thực hành 20 giao dịch
3. **[00:27-00:50]** Nguyên tắc cốt lõi: Tuân thủ hệ thống, tránh cảm tính
4. **[00:50-01:30]** Case study SSI - Phân tích từ khung tuần
5. **[01:30-02:40]** Phân tích chi tiết SSI trên khung ngày và các điểm vào lệnh
6. **[02:40-03:02]** Hỏi đáp và phân tích các mã cụ thể (VND, ITC, CTI, VCI, PVT, PET, VTP, CTR, VGI)

## Chi Tiết Nội Dung

### [00:00-00:13] Giới Thiệu và Mục Tiêu Buổi Học

**Nội dung chính:**
- Các buổi trước đã hoàn thành tất cả mảnh ghép lý thuyết
- Buổi 5 đã ghép tất cả thành hệ thống hoàn chỉnh
- Buổi 6 tập trung 100% vào thực hành với cổ phiếu thực tế
- Ít slide lý thuyết, nhiều phân tích trực tiếp trên biểu đồ

**Cấu trúc buổi học:**
1. Demo chi tiết với SSI từ vùng đáy đến đỉnh
2. Phân tích các mã do học viên đề xuất
3. Thực hành nhập số liệu vào file tracking

### [00:13-00:27] File Tracking và Mục Tiêu 20 Giao Dịch

**File Excel tracking bao gồm:**
- Giá vào, giá ra cho từng unit
- ATR và tính toán stop-loss
- Khối lượng mua tối đa
- Theo dõi lãi/lỗ theo thời gian thực
- Script tự động lấy giá live từ Cổ Phiếu 68

**Mục tiêu thực hành:**
- Hoàn thành ít nhất 20 giao dịch (1 giao dịch = tất cả units của 1 mã)
- Mỗi giao dịch ghi đầy đủ: điểm vào, stop-loss, lãi/lỗ
- Sau 20 giao dịch sẽ đánh giá hiệu suất hệ thống (buổi 8)
- File sẽ được chia sẻ để học viên tùy chỉnh hoặc dùng nguyên bản

### [00:27-00:50] Nguyên Tắc Tuân Thủ Hệ Thống

**Triết lý cốt lõi:**
- Khi hệ thống cho phép mua → MUA, không suy nghĩ
- Khi hệ thống yêu cầu bán → BÁN, không thương lượng
- Thắng thua do thị trường và xác suất quyết định
- Lạnh lùng, tàn nhẫn với tín hiệu

**Điều kiện CẦN và ĐỦ - QUAN TRỌNG:**
- **Điều kiện CẦN (必要条件):** Phải có cấu trúc chuẩn bị
  - Ví dụ: San-poh (3 sóng giảm), đáy kép đáy sau cao hơn đáy trước
  - Đây là lọc để tránh mua bán mù mờ
- **Điều kiện ĐỦ (充分条件):** Tín hiệu kỹ thuật
  - Ví dụ: Tenkan cắt Kijun, giá cắt lên Kijun, Chiku cắt giá
- CHỈ KHI CÓ CẢ HAI → mới hành động theo hệ thống

**KHÔNG bao giờ:**
- Đánh theo tín hiệu đơn lẻ (chỉ Tenkan cắt Kijun mà không có cấu trúc)
- Mua đuổi gap hoặc vùng tăng sốc
- Thoát lệnh sớm vì sợ, lo lắng
- Để cảm tính chi phối quyết định

**Khi nào sử dụng tư duy:**
- Giai đoạn XÂY DỰNG hệ thống
- Giai đoạn BACKTEST và tinh chỉnh
- KHÔNG sử dụng khi đã triển khai hệ thống

**Tâm lý thị trường 3 giai đoạn (theo Howard Marks):**
1. **Giai đoạn 1 (tăng nghi ngờ):** Rất ít người tin, nhiều lo lắng
2. **Giai đoạn 2:** Đa số tin vào xu hướng tăng
3. **Giai đoạn 3 (đỉnh):** TẤT CẢ đồng thuận "tăng mãi mãi", rủi ro cao nhất

### [00:50-01:30] Case Study SSI - Phân Tích Khung Tuần

**Bối cảnh thời gian:** Quay về ngày 9/4/2025 - vùng tạo đáy

**Phân tích khung Weekly:**
- Sau chuỗi giảm mạnh → có sóng Y → sóng Y → hình thành sóng N lớn
- Thời gian các nhịp sóng cân bằng nhau (kakugi - khoảng cách)
- Span B và Kijun bắt đầu đi ngang → vùng trung tâm
- **Kết luận:** Có khả năng sóng N đã hoàn tất, chuẩn bị sóng Y tiếp theo

**Yếu tố quan sát:**
- Không có gap San-ku hoàn chỉnh nhưng có 2 gap
- Các nến cách xa nhau → tâm lý biến động mạnh
- Khi gap nhiều → khả năng đảo chiều cao (gap kịch sức)

**Lưu ý quan trọng:**
- KHÔNG vào lệnh chỉ vì ngày Henkabi
- KHÔNG mua ngay khi có nến xanh đầu tiên
- Phải chờ cấu trúc chuẩn bị + tín hiệu rõ ràng

### [01:30-02:40] SSI - Phân Tích Khung Ngày và Entry Points

**[01:30-01:50] Giai đoạn đầu - Quan sát**

**Đặc điểm vùng đáy:**
- Tenkan, Kijun đi ngang
- Giá dao động xung quanh Tenkan
- Chưa có breakout rõ ràng → Chỉ quan sát, KHÔNG hành động

**Tín hiệu sai (FALSE signals):**
- Nến xanh cắt lên Tenkan (tín hiệu số 1) → Thường sai, ít đáng tin
- Cần chờ tín hiệu mạnh hơn

**[01:50-02:20] Unit 1 Entry**

**Điểm vào Unit 1 (~24,000):**
```
Điều kiện CẦN:
✓ Cấu trúc chuẩn bị: Đáy kép, đáy sau cao hơn đáy trước
✓ San-poh có dạng (chưa chuẩn nhưng chấp nhận được)

Điều kiện ĐỦ (Tín hiệu):
✓ Nến xanh đóng cao trên Kijun
✓ Nến xanh vượt Span B
✓ Tenkan cắt lên Kijun
✓ Chiku cắt lên đường giá
→ ĐỒNG Ý VÀO Unit 1
```

**Tính toán Stop-loss Unit 1:**
- ATR20 = ~700 → 2N = 1,400
- Giá vào: 24,000
- Stop-loss: 24,000 - 1,400 = 22,600
- Khối lượng: 2,100 cổ phiếu (tính từ công thức 0.3% rủi ro)

**[02:20-02:35] Unit 2 Entry và Trailing Stop**

**Điểm vào Unit 2 (~25,700):**
```
Điều kiện:
✓ Nến xanh breakout khỏi đỉnh cũ
✓ Phá lên khỏi Kumo (mây)
✓ Giá duy trì trên Tenkan

ATR = ~600 → 2N = 1,200
Stop-loss Unit 2: 24,500
Khối lượng: 2,500 cổ phiếu
```

**Chiến lược 3 Stop-loss:**
1. **Stop 1 (aggressive):** Dưới đáy nến breakout gần nhất
   - Kéo lên theo từng nến breakout mạnh
   - Cho phép chốt lời sớm một phần vốn
   
2. **Stop 2 (moderate):** Theo Kijun
   - Kéo lên khi Kijun đi ngang hoặc tăng
   - Cân bằng giữa an toàn và tối đa lợi nhuận
   
3. **Stop 3 (conservative):** Theo Span B
   - Không di chuyển cho đến khi Span B tăng rõ rệt
   - Chỉ thoát khi phá vỡ xu hướng hoàn toàn
   - Cho phép ăn trọn sóng dài

**Lợi ích chia 3 stops:**
- Giảm rủi ro theo thời gian (T+2, T+3)
- Giảm rủi ro theo giá (rải điểm vào)
- Nếu bị stop 1 unit → còn 2 units chạy tiếp
- Nếu giá tăng mạnh → cả 3 units đều lời

**[02:35-02:40] Thoát lệnh và quản lý trong xu hướng**

**Tín hiệu thoát:**
- Nến đỏ đóng dưới đáy nến xanh breakout → Thoát Unit 1
- Giá phá xuống Kijun → Thoát Unit 2
- Giá phá xuống Span B → Thoát hết tất cả

**Nguyên tắc trailing trong uptrend:**
- Khi xu hướng rõ ràng: Kéo stop theo Kijun và Span B
- Vùng đầu sóng: Để stop cách xa hơn (2 nến)
- Vùng cuối sóng: Siết chặt stop (sát nến gần nhất)
- TUYỆT ĐỐI không thoát sớm vì sợ, phải đợi tín hiệu

**Trường hợp bị stop-loss:**
- Chấp nhận vui vẻ: Mất 0.3-0.6% là bình thường
- Đây là "chi phí kinh doanh"
- Chuẩn bị vào lại ở lần sau với tín hiệu tốt hơn

**Kết quả SSI demo:**
- Từ ~24,000 → đỉnh ~28,000+
- Lợi nhuận tiềm năng: ~50-70% nếu ăn trọn sóng
- Minh họa đầy đủ: vào lệnh, quản lý, trailing, thoát lệnh

### [02:40-03:02] Phân Tích Các Mã Cổ Phiếu Khác

**[02:40-02:44] VND - Vinaconex**

**Khung Weekly:**
- Sau sóng tăng → sóng giảm 3 nhịp (có thể 2-3 sóng)
- Đến vùng Kijun/Span B (trung tâm)
- Tiềm năng: Sóng N tiếp theo HOẶC tiếp tục giảm

**Khung Daily:**
- Giá chưa có cấu trúc chuẩn bị rõ ràng
- **Kết luận:** Chờ đợi, chưa vào lệnh

**[02:44-02:47] ITC - CTCP Đầu Tư & Công Nghiệp**

**Khung Weekly:**
- 3 sóng giảm San-poh rõ ràng ✓
- Cân bằng thời gian (kakugi) giữa các nhịp
- Sóng N đã hoàn thành → tiềm năng tăng

**Khung Daily:**
- Đã có 2 sóng tăng (sóng N)
- Hỗ trợ tại Kijun
- Chưa có 3 sóng giảm điều chỉnh
- **Kết luận:** Có thể vào nếu hình thành V kép và breakout, chờ tín hiệu rõ hơn

**[02:47-02:49] CTI**

- Tương tự ITC
- 3 nhịp giảm chưa rõ ràng như ITC
- Nên chờ retest và hình thành đáy cao hơn

**[02:49-02:52] VCI - Chứng Khoán Vietinbank**

**Đặc điểm:**
- Xu hướng giảm rất mạnh
- Sóng N giảm rõ ràng
- Nến vẫn đang giảm với động lượng mạnh

**Kết luận:**
- TUYỆT ĐỐI KHÔNG mua đuổi khi có nến xanh đơn lẻ
- Chờ hình thành đáy cao hơn (higher low)
- Chờ mất động lượng giảm (nến chồng chéo, không còn gap xa)

**[02:52-02:54] PVT - Tổng Công Ty Cổ Phần PV Trans**

**Khung Weekly:**
- Sóng tăng yếu, không rõ nét
- Sau sóng giảm mạnh → đang phục hồi yếu

**Khung Daily:**
- 3 nhịp giảm nhưng chưa rõ ràng
- Đang dưới Kijun, Span B
- Vùng rủi ro, chưa thấy lực đẩy mạnh

**Kết luận:** Quan sát thêm, chưa nên vào

**[02:54-02:58] PET - PV Engineering**

**Đặc điểm nổi bật:**
- Có nhiều gap sàn liên tiếp → San-ku (3 gap)
- Gap liên tiếp = tâm lý hoảng loạn cực độ
- Có thể là tín hiệu đáy nhưng RỦI RO RẤT CAO

**Entry strategy (nếu vào):**
1. Chờ cấu trúc chuẩn bị: Đáy kép, đáy sau cao hơn
2. Chờ nến xanh MẠNH đóng trên Kijun
3. Entry tại breakout với stop-loss chặt

**Kết quả demo:**
- Vào đúng sau nến xanh breakout → Thành công
- Gap tiếp theo không nên đuổi → Chờ điều chỉnh
- Minh họa: Kiên nhẫn chờ điều chỉnh, retest Kijun → Vào Unit 2

**Lưu ý quan trọng:**
- KHÔNG bắt đáy khi gap liên tiếp
- Nếu lỡ một cơ hội GAP → BỎ QUA, chờ cơ hội khác
- Cơ hội như xe buýt, chuyến này đi rồi có chuyến sau

**[02:58-03:02] VTP, CTR, VGI - Họ Viettel**

**VTP - Bưu Chính Viettel:**

**Đặc điểm:**
- 3 sóng giảm RẤT RÕ RÀNG ✓✓✓
- Đáy sau cao hơn đáy trước ✓
- Cấu trúc chuẩn bị LỚN và CHUẨN

**Entry point chính (~24,000):**
```
Tín hiệu HỘI TỤ (CHUẨN NHẤT):
✓ Tín hiệu mua sớm: Tenkan cắt Kijun
✓ Tín hiệu số 2: Giá cắt lên Kijun  
✓ Tín hiệu số 3: Chiku cắt lên giá
✓ Tín hiệu số 4: Nến xanh đóng trên Kijun
→ 3-4 TÍN HIỆU HỘI TỤ = TÍN HIỆU MẠNH NHẤT

Stop-loss: 2N dưới giá vào
Khối lượng: Tính theo 0.3% rủi ro
```

**Entry Unit 2 (ngày hôm sau):**
- Nến xanh được hỗ trợ bởi Kijun
- Bắt đầu vượt Span B
- Có thể vào cuối phiên hoặc dùng chiến thuật đánh nến:
  - Nếu mở cửa thấp: đặt buy stop phía trên
  - Nếu gap cao: đặt buy limit tại giá mở cửa ngày hôm trước

**Thái độ với thị trường:**
- Dù VN-Index yếu → cổ phiếu tốt vẫn có thể đi ngược
- Tin vào hệ thống, đúng tín hiệu thì vào
- Nếu stop-loss → chấp nhận 0.3-0.6%, không phải vấn đề lớn

**CTR - Công Ty Xây Dựng Cotec:**
- Tương tự VTP, cấu trúc tốt
- Đã phân tích trong room

**VGI - Đầu Tư Hạ Tầng Giao Thông VN:**
- Không đẹp bằng VTP, CTR
- 3 sóng giảm KHÔNG rõ ràng (chỉ trôi xuống)
- Tenkan bắt đầu cắt Kijun nhưng Chiku chưa cắt giá
- Nến đóng cửa không đẹp

**Chiến lược VGI:**
- Có thể vào ở thứ 2 tuần sau nếu có tín hiệu tốt hơn
- Dùng chiến thuật đánh nến:
  - Mở cửa bình thường → buy stop phía trên
  - Gap cao → buy limit tại vùng giá đóng cửa hôm trước
- Nếu không có giá tốt → BỎ QUA, tìm mã khác

## Phương Pháp Hệ Thống Chi Tiết

### The Turtle System - Áp Dụng Cho Ichimoku

**Triết lý:**
- Giới hạn TỔN THẤT (bounded loss)
- Lợi nhuận KHÔNG GIỚI HẠN (unlimited profit)
- "Chỉ giới hạn cái thua, không giới hạn cái thắng"

**Quản lý vốn (Position Sizing):**

```
Công thức tính Unit Size:
────────────────────────
Unit Size = (Account × 0.1% × 3) ÷ (2N × Price)

Trong đó:
- Account: Tổng vốn
- 0.1% × 3 = 0.3%: Rủi ro mỗi unit
- 2N: Stop-loss distance (2 × ATR20)
- N = ATR(20): Average True Range 20 phiên

Ví dụ:
- Tổng vốn: 1 tỷ
- Giá vào: 24,000
- ATR(20) = 600 → 2N = 1,200
- Unit = (1,000,000,000 × 0.003) / (1,200 × 24,000)
        = 3,000,000 / 28,800,000
        ≈ 104 lô (10,400 cổ phiếu)
```

**Quy tắc phân bổ Units:**
- Tối đa 3 units cho 1 mã cổ phiếu
- Các unit cách nhau ít nhất 1N (hoặc 1 phiên)
- Tối đa 10 mã trong danh mục (6-10 là tối ưu)
- Tối đa 30 units trên toàn bộ thị trường
- Rủi ro tối đa toàn danh mục: 30 × 0.3% = 9-10%

**Entry Sequence:**
1. **Unit 1:** Khi có tín hiệu mua sớm + cấu trúc chuẩn bị
2. **Unit 2:** Giá tăng thêm 1N HOẶC breakout khỏi vùng quan trọng
3. **Unit 3:** Giá tăng thêm 1N HOẶC xác nhận xu hướng mạnh

**Stop-loss Evolution:**
- **Initial stop:** 2N dưới giá vào (CỨNG - không thay đổi)
- **Trailing stop:** Di chuyển theo Kijun/Span B khi giá tăng
- **Breakout stop:** Dưới đáy nến breakout gần nhất (tích cực nhất)

**Exit Rules:**
- Không exit sớm vì sợ/lo lắng
- Exit khi: Tín hiệu đảo chiều HOẶC chạm trailing stop
- "Thị trường cho bao nhiêu lấy bấy nhiêu, lấy bằng hết thì thôi"

### 5 Tín Hiệu Mua Ichimoku

**Thứ tự ưu tiên (từ sớm nhất đến mạnh nhất):**

1. **Tín hiệu Sớm (Early Signal - KM1):**
   - Tenkan cắt lên Kijun
   - Chiku cắt lên đường giá
   - Yêu cầu: CẤU TRÚC CHUẨN BỊ (San-poh, đáy kép, v.v.)
   - Độ tin cậy: Trung bình, hay bị false signal
   
2. **Tín hiệu Số 2 (KM2):**
   - Giá cắt lên Kijun
   - Nến xanh đóng cao trên Kijun
   - Yêu cầu: CẤU TRÚC CHUẨN BỊ
   - Độ tin cậy: Tốt
   
3. **San-pei (三兵 - Three Soldiers):**
   - 3 nến xanh liên tiếp tăng dần
   - Thân nến lớn, đuôi nhỏ
   - KHÔNG cần đợi Tenkan/Kijun cắt
   - Độ tin cậy: Cao (khi có cấu trúc chuẩn bị)
   
4. **San-poh (三法 - Three Methods):**
   - Pattern: Xanh → Đỏ/Đen/Xanh nhỏ → Xanh breakout
   - 3 nến trong sideways, nến thứ 3 bứt phá
   - Độ tin cậy: Rất cao
   
5. **Tam Hợp Chi Mạng (三位一体の好転 - Triple Confluence):**
   - 3 điều kiện cùng xảy ra:
     a) Tenkan cắt lên Kijun
     b) Giá cắt lên Kijun
     c) Chiku cắt lên đường giá
   - Độ tin cậy: CAO NHẤT

**Lưu ý:**
- Tất cả 5 tín hiệu đều YÊU CẦU cấu trúc chuẩn bị (điều kiện CẦN)
- Một số tín hiệu như Tam Hợp có thể hội tụ cùng lúc → TÍN HIỆU CỰC MẠNH

### Cấu Trúc Chuẩn Bị (必要条件 - Hissuyou Jouken)

**Định nghĩa:**
- Những mẫu hình cho thấy thị trường đã "
- Những mẫu hình cho thấy thị trường đã chuẩn bị sẵn sàng đảo chiều
- BẮT BUỘC có trước khi tìm tín hiệu mua/bán
- Mục đích: Lọc để không mua bán mù mờ như The Turtle

**Các loại cấu trúc chuẩn bị:**

1. **San-poh (三法 - 3 sóng):**
   - 3 nhịp giảm rõ ràng
   - Sóng 3 yếu hơn sóng 1, 2 (mất động lượng)
   - Ví dụ: VTP có 3 sóng giảm rất rõ

2. **Đáy kép (Double Bottom):**
   - Đáy sau cao hơn đáy trước (Higher Low)
   - Khoảng cách giữa 2 đáy hợp lý
   - Thể hiện sức mua tăng dần

3. **Sóng V kép:**
   - Giảm mạnh → phục hồi → giảm nhẹ hơn → phục hồi
   - Đáy 2 không thấp hơn đáy 1 nhiều
   - Động lượng giảm yếu đi

4. **San-ku (三空 - 3 gap):**
   - 3 gap giảm hoặc tăng liên tiếp
   - Thể hiện tâm lý cực độ, hoảng loạn
   - Có thể là tín hiệu đảo chiều nhưng RỦI RO CAO

**Cách nhận diện:**
- Sử dụng mắt nhìn trên biểu đồ (nhanh và chính xác)
- Máy tính/code khó lọc chính xác các pattern này
- Càng rõ ràng càng tốt

## Những Sai Lầm Thường Gặp

**1. Vào lệnh sai:**
- ❌ Mua khi chỉ có tín hiệu, không có cấu trúc chuẩn bị
- ❌ Mua đuổi gap/trần
- ❌ Bắt đáy khi còn gap sàn liên tiếp
- ❌ FOMO vào vùng biến động mạnh (ATR cao đột biến)

**2. Quản lý sai:**
- ❌ Không tính ATR, đặt stop-loss cảm tính
- ❌ Không chia units, all-in 1 lần
- ❌ Để stop quá sát hoặc quá xa
- ❌ Không trailing stop khi giá tăng

**3. Thoát lệnh sai:**
- ❌ Chốt lời non vì sợ trả lại
- ❌ Di chuyển stop-loss xuống (TUYỆT ĐỐI CẤM)
- ❌ Không chấp nhận stop-loss khi chạm
- ❌ Tự ý thoát vì "cảm giác" thị trường sẽ giảm

**4. Tâm lý sai:**
- ❌ Sau khi vào lệnh vẫn lo lắng, suy nghĩ
- ❌ Tiếc nuối khi lỡ cơ hội
- ❌ Thất vọng khi bị stop-loss
- ❌ Không kiên nhẫn chờ cấu trúc chuẩn bị

## Hướng Dẫn Cụ Thể

### Quy Trình Vào Lệnh Từng Bước

**Chuẩn bị:**
1. Mở TradingView hoặc FireAnt
2. Thiết lập Ichimoku (9-26-52) + ATR(20)
3. Chuẩn bị file Excel tracking

**Phân tích:**
1. **Khung Weekly:**
   - Xác định xu hướng lớn
   - Đếm số sóng N/V/P
   - Xác định vùng hỗ trợ/kháng cự lớn

2. **Khung Daily - Điều kiện CẦN:**
   - Kiểm tra có cấu trúc chuẩn bị? (3 sóng giảm, đáy kép)
   - Nếu KHÔNG → Bỏ qua mã
   - Nếu CÓ → Tiếp tục

3. **Khung Daily - Điều kiện ĐỦ:**
   - Chờ 1 trong 5 tín hiệu mua
   - Tốt nhất: Tam Hợp hoặc San-pei

**Tính toán:**
1. Đọc ATR(20) từ biểu đồ
2. Tính 2N = 2 × ATR
3. Xác định giá vào (đóng cửa hoặc breakout)
4. Tính stop-loss = Giá vào - 2N
5. Tính khối lượng từ công thức (đảm bảo 0.3% rủi ro)

**Đặt lệnh:**
- ATC cuối phiên
- Hoặc buy stop/buy limit theo chiến thuật đánh nến
- Đặt stop-loss ngay sau khi khớp
- Ghi vào file tracking

**Quản lý:**
- Hàng ngày kiểm tra trailing stop
- Kéo lên theo Kijun/Span B
- Entry Unit 2, 3 khi giá tăng 1N-2N
- Không suy nghĩ, chỉ thực thi

### 5 Kết Quả Có Thể Xảy Ra

**Mỗi giao dịch có 5 khả năng:**

1. **Thắng lớn (Big Win):** 30-100%+
   - Xu hướng rõ ràng, dài
   - Vào đủ 3 units
   - Trailing stop hiệu quả
   
2. **Thắng nhỏ (Small Win):** 5-15%
   - Xu hướng ngắn
   - Chỉ vào được 1-2 units
   - Thoát sớm do tín hiệu yếu

3. **Hòa vốn (Breakeven):** ±2%
   - Sideways sau khi vào
   - Một số units lời, một số lỗ
   
4. **Thua nhỏ (Small Loss):** -0.3% đến -0.6%
   - Stop-loss bị chạm
   - Chỉ 1-2 units
   
5. **Thua lớn (Big Loss):** -0.9% đến -1%
   - Stop-loss cả 3 units
   - CHỈ XẢY RA khi không tuân thủ

**Mục tiêu hệ thống:**
- LOẠI BỎ kết quả số 5 (không để thua lớn)
- Chấp nhận kết quả 2, 3, 4 (bình thường)
- Tối đa hóa kết quả số 1 (thắng lớn bù tất cả)

### Quản Lý Danh Mục (Portfolio Management)

**Quy tắc VÀNG:**

```
GIỚI HẠN CHO TỪNG MÃ:
─────────────────────
- Tối đa: 3 units
- Rủi ro: 3 × 0.3% = 0.9% ≈ 1%
- Nếu stop cả 3 units → mất 1% tổng vốn

GIỚI HẠN TOÀN DANH MỤC:
────────────────────────
- Tối đa: 30 units (trên tất cả các mã)
- Rủi ro: 30 × 0.3% = 9-10%
- Đủ chịu 2 chiến dịch thất bại liên tiếp
- Còn 80% vốn để phục hồi

SỐ LƯỢNG MÃ TỐI ƯU:
────────────────────
- Tối thiểu: 6 mã (phân tán rủi ro)
- Tối đa: 10 mã (dễ quản lý)
- Mỗi mã: 3 units = 18-30 units tổng
```

**Không phụ thuộc vốn:**
- 100 triệu hay 1 tỷ → Cùng quy tắc
- Tỷ lệ % không đổi, số tuyệt đối thay đổi

## Công Cụ và Tài Nguyên

**Phần mềm cần thiết:**
- **TradingView** (miễn phí hoặc Pro)
  - Kết nối DNSE (miễn phí, độ chính xác cao)
  - Có Ichimoku built-in
  - Có ATR(20) built-in
  
- **FireAnt** (miễn phí)
  - Dữ liệu Việt Nam
  - Ichimoku + các chỉ báo
  
- **Excel/Google Sheets**
  - File tracking tự động tính toán
  - Giá live (nếu có script)

**KHÔNG cần:**
- Phần mềm phức tạp
- Nhiều chỉ báo
- Bản trả phí (miễn phí đủ dùng)
- Kiến thức lập trình (tùy chọn)

**Code/Script (tùy chọn - cho ai rành IT):**
- Python scripts để lọc cổ phiếu
- Tính toán tự động ATR, stop-loss
- Backtest hệ thống
- **Lưu ý:** KHÔNG bắt buộc, chỉ để tiện

## Lộ Trình Học Tập

**Đã học (Bài 1-5):**
- ✅ Lý thuyết Ichimoku đầy đủ
- ✅ 5 tín hiệu mua/bán
- ✅ Cấu trúc chuẩn bị
- ✅ Quản lý vốn và rủi ro
- ✅ Ghép thành hệ thống hoàn chỉnh

**Bài 6 (hôm nay):**
- ✅ Thực hành phân tích thực tế
- ✅ Demo SSI từ đầu đến cuối
- ✅ Phân tích 8+ mã cổ phiếu
- ✅ Giải đáp thắc mắc

**Bài 7 (tuần sau):**
- Backtest bằng Python
- Tối ưu hóa tham số
- So sánh các chiến lược khác nhau

**Bài 8 (tuần sau):**
- Kết hợp QMV Screener + Blackbox
- Phân tích cơ bản + kỹ thuật
- Dòng tiền và chu kỳ vĩ mô
- Đánh giá 20 giao dịch
- Xây dựng hệ sinh thái đầu tư A-Z

## Bài Tập Thực Hành

**Nhiệm vụ bắt buộc:**
1. Hoàn thành 20 giao dịch thực tế
2. Ghi đầy đủ vào file tracking
3. Mỗi giao dịch gồm: Entry, stop-loss, trailing, exit, P&L
4. Tuân thủ 100% quy tắc hệ thống

**Nhiệm vụ tùy chọn:**
- Backtest lại SSI và các mã đã phân tích
- Tìm thêm các mã có cấu trúc tốt
- Chia sẻ phân tích trong room KT06

**Tiêu chí đánh giá (Buổi 8):**
- Win rate (tỷ lệ thắng)
- Average win vs Average loss
- Profit factor
- Maximum drawdown
- Sharpe ratio (nếu có)

## Tài Nguyên Đề Cập

**Sách và Người nổi tiếng:**
- **Howard Marks:** Mô tả 3 giai đoạn tâm lý thị trường
- **Richard Dennis (The Turtle):** Quản lý vốn, hệ thống giao dịch
- **Jesse Livermore:** Pyramid vào lệnh, thử nhiều lần để bắt trend
- **Goichi Hosoda:** Tác giả Ichimoku, thực nghiệm chu kỳ 9-26-52
- **Homma (本間宗久):** San-poh, San-pei, quan sát 3 sóng

**Công cụ QMV:**
- Blackbox: Lọc cổ phiếu theo tiêu chí
- Screener: Tìm kiếm cơ hội
- Phân tích cơ bản: Định giá doanh nghiệp
- Dòng tiền: Theo dõi dòng vào/ra

**Files được chia sẻ:**
- File Excel tracking với công thức tự động
- Code Python (tùy chọn)
- Slides bài 1-5 (đã có trong room)

## Từ Vựng Quan Trọng

- **Điều kiện CẦN (必要条件):** Cấu trúc chuẩn bị - bắt buộc phải có
- **Điều kiện ĐỦ (充分条件):** Tín hiệu kỹ thuật - kích hoạt entry
- **Tam Hợp Chi Mạng (三位一体の好転):** 3 tín hiệu hội tụ cùng lúc
- **San-poh (三法):** 3 sóng/3 phương pháp
- **San-pei (三兵):** 3 người lính trắng
- **San-ku (三空):** 3 gap
- **Kakugi (格義):** Khoảng cách (thời gian/giá cân bằng)
- **Henkabi (変化日):** Ngày chuyển biến
- **N (計算値):** ATR value
- **2N:** Stop-loss distance = 2 × ATR
- **Trailing stop:** Stop-loss di động
- **Breakout:** Phá vỡ vùng quan trọng
- **Retest:** Kiểm tra lại hỗ trợ/kháng cự
- **FOMO:** Fear Of Missing Out - sợ lỡ cơ hội
- **Gap kịch sức:** Gap exhaustion - gap cuối cùng đánh dấu đảo chiều

## Nguyên Tắc Vàng Cần Ghi Nhớ

### Top 10 Rules

1. **"Có tín hiệu + cấu trúc → MUA. Không suy nghĩ."**
   - Hệ thống đã tính toán kỹ, tin vào nó

2. **"Không có cấu trúc chuẩn bị → KHÔNG mua dù có tín hiệu"**
   - Tránh mua bán mù mờ như Turtle

3. **"Stop-loss = chi phí kinh doanh, chấp nhận vui vẻ"**
   - 0.3% không đáng kể, chuẩn bị giao dịch tiếp

4. **"Thị trường cho bao nhiêu lấy bấy nhiêu"**
   - Không giới hạn lợi nhuận, chỉ giới hạn tổn thất

5. **"Lỡ cơ hội = không mất gì. Vào sai = mất tiền"**
   - Cơ hội như xe buýt, luôn có chuyến sau

6. **"ATR cao = rủi ro cao, giảm khối lượng hoặc bỏ qua"**
   - Biến động mạnh không phải cơ hội tốt

7. **"Gap/trần liên tiếp = đỉnh/đáy, KHÔNG đuổi"**
   - Chờ điều chỉnh, retest

8. **"Trailing stop KHÔNG BAO GIỜ kéo xuống"**
   - Chỉ kéo lên hoặc giữ nguyên

9. **"Một unit = 0.3% rủi ro, KHÔNG THƯƠNG LƯỢNG"**
   - Đảm bảo sống sót trong dài hạn

10. **"Tư duy khi xây dựng, robot khi thực thi"**
    - Suy nghĩ kỹ trước, hành động máy móc sau

## Câu Trích Dẫn Đáng Nhớ

1. **"Khi hệ thống cho phép, chúng ta MUA. Khi hệ thống yêu cầu, chúng ta BÁN. Lạnh lùng và tàn nhẫn thôi."** - [00:09:56]

2. **"Thắng thua do thị trường và xác suất quyết định. Chúng ta không còn cảm tính nữa."** - [00:10:14]

3. **"Đừng để nó thành thói quen xấu - tự mình đóng lệnh. Để thị trường đến với chúng ta, không tự đến với thị trường."** - [01:03:40]

4. **"Cơ hội như xe buýt, chuyến này đi rồi có chuyến sau. Đừng vội nhảy lên rồi gãy tay."** - [02:32:08]

5. **"Một khi đã triển khai hệ thống - ĐỪNG NGHĨ NỮA. Có tín hiệu là đánh, không suy nghĩ."** - [00:12:00]

## Tổng Kết

**Bài học chính:**
- Thực hành là then chốt - lý thuyết đã đủ từ bài 1-5
- SSI demo thành công minh họa toàn bộ quy trình
- Mỗi mã có đặc thù riêng, cần phân tích cụ thể
- Tuân thủ hệ thống 100%, không cảm tính
- 20 giao dịch để tích lũy kinh nghiệm và đánh giá

**Chuẩn bị cho bài 7-8:**
- Tiếp tục thực hành với danh mục riêng
- Ghi chép đầy đủ vào file tracking
- Chuẩn bị câu hỏi về backtest và tích hợp QMV
- Nghiên cứu thêm về Python (nếu muốn)

**Cam kết:**
- Giảng viên luôn sẵn sàng hỗ trợ
- Hỏi càng nhiều càng tốt
- Room KT06 để thảo luận hàng ngày
- File tracking sẽ được chia sẻ ngày mai

---

**Lưu ý đặc biệt:** Buổi học này là cầu nối từ lý thuyết sang thực chiến. Từ đây về sau, học viên cần tự thực hành tích cực, áp dụng ngay vào giao dịch thực tế để tích lũy kinh nghiệm. Hệ thống đã hoàn chỉnh, chỉ còn vấn đề thực thi với kỷ luật và kiên nhẫn.
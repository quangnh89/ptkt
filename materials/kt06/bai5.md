
# Bài 5: Xây Dựng Hệ Thống Giao Dịch Hoàn Chỉnh

- **Giảng viên**: Đức Lê
- **Thời gian buổi học**: ~3 giờ (2:57:49)
- **Mục tiêu chính**: Tổng hợp tất cả kiến thức nền tảng thành một hệ thống giao dịch hoàn chỉnh và khả thi
- **Kiến thức tiên quyết**: Ngũ Pháp Sakata, Ichimoku (5 đường), lý thuyết thời gian, sóng, phạm vi giá

## Tóm Tắt Các Ý Trọng Tâm

- Bài học tập trung vào việc **lắp ráp toàn bộ kiến thức** đã học thành một hệ thống giao dịch thực chiến hoàn chỉnh
- **Quy trình 3 bước bắt buộc**: (1) Phân tích & nhận định thị trường theo Sakata → (2) Tìm tín hiệu vào lệnh theo Ichimoku → (3) Quản lý vốn nghiêm ngặt
- **4 giai đoạn thị trường** với chiến lược riêng: Pre-trend (đáy/đỉnh - tốt nhất), Trend-on (xu hướng đã có - tốt), Tạm nghỉ 3 (rủi ro), Trend-off (kết thúc - thoát lệnh)
- **Hệ thống 10 tín hiệu** theo thứ tự lý tưởng, nhưng thực tế linh hoạt; ưu tiên #3+4 (sớm) và #7 (Tam hợp)
- **Vào lệnh 3 đợt** (0.3% × 3 = 1% rủi ro/mã) với tín hiệu KJ1/KJ2/KM1/KM2 - giảm stress và tăng linh hoạt
- **Thoát lệnh phân tầng** 1/3 + 1/3 + 1/3 theo nến breakout/Kijun/Span B - cân bằng giữa ăn dài và bảo toàn lợi nhuận
- **Triết lý cốt lõi**: Đánh theo xác suất/thống kê, không dự đoán; có kế hoạch cho mọi kịch bản; ATR thấp = trend, ATR cao = T-trading; Henkabi chỉ là tham khảo, không phải đỉnh/đáy chắc chắn

## Mục Lục Theo Thời Gian

1. [00:00-02:30] Giới thiệu và định hướng bài học
2. [02:30-08:05] Quy trình 3 bước phân tích giao dịch
3. [08:05-16:40] 4 giai đoạn chu kỳ thị trường và chiến lược
4. [16:40-27:00] Thứ tự 10 tín hiệu trong xu hướng lý tưởng
5. [27:00-47:20] Điều kiện kích hoạt (CẦN) và tín hiệu mua (ĐỦ)
6. [47:20-59:00] Quản lý vốn và bảng chân nến
7. [59:00-1:14:30] Kỹ thuật đặt lệnh mua/bán chi tiết
8. [1:14:30-1:35:40] Framework hoàn chỉnh và cảnh báo Henkabi
9. [1:35:40-2:52:00] Q&A lý thuyết và phân tích 10 mã thực tế
10. [2:52:00-2:57:50] Trailing stop chi tiết và kết thúc

## Nội Dung Chi Tiết

### [00:00-02:30] Giới Thiệu

**Bối cảnh:**
- Các bài 1-4 đã cung cấp tất cả kiến thức nền tảng
- Bài 5: lắp ráp thành "cỗ máy giao dịch hoàn chỉnh"
- Bài 6: backtest thực tế

**Mục tiêu:**
- Framework từ A-Z
- Rõ ràng về entry, exit, position sizing

### [02:30-08:05] Quy Trình 3 Bước

**Bước 1: Phân Tích & Nhận Định** (QUAN TRỌNG NHẤT)
- Tuần → Ngày (tháng tùy chọn)
- Xác định giai đoạn
- KHÔNG máy móc

**Bước 2: Tín Hiệu**
- 3 đợt: 0.3% × 3 = 1%
- Stop: 2N
- Exit: phân tầng

**Bước 3: Danh Mục**
- Tổng ≤ 3-5%

### [08:05-16:40] 4 Giai Đoạn

**1. Đáy (San-Sen)** - TỐT NHẤT
- Trend following lý tưởng
- ATR thấp → stop nhỏ
- Full 3 unit OK

**2. Tạm Nghỉ 1-2** - TỐT
- Vào được
- Kỳ vọng sóng ngắn
- Thoát nhanh nếu xấu

**3. Tạm Nghỉ 3** - RỦI RO
- Chỉ cho "nghiện"
- "Có hại sức khỏe, nhưng nghiện quá thì có bán"

**4. Đỉnh (Sanzan)** - TRÁNH
- [12:00-16:40] ATR cao → stop lớn, tiềm năng nhỏ
- Reward/Risk kém

**So sánh Turtle:**
- Turtle: win rate thấp, win big, quản lý tốt
- Hệ thống này: win rate cao hơn, giữ quản lý Turtle

### [16:40-27:00] 10 Tín Hiệu

**Thứ tự giảm đều:**
1. Giá × Tenkan
2. Giá × Kijun
3. Tenkan × Kijun
4. Chiku × Giá
5. Giá × Span A
6. Span A × Span B
7. Giá × Span B
8. Tenkan × Span B
9. Kijun × Span B
10. Song song

**Tăng:** ngược lại

**Thực tế:**
- #1-2: nhiễu
- #2: OK nếu có điều kiện đáy
- #3+4: sớm - BẮT BUỘC
- #7: Tam hợp (#3+4+7)
- #8-10: muộn

### [27:00-47:20] Điều Kiện & Tín Hiệu

**ĐIỀU KIỆN CẦN:**

1. **Mô hình Sakata**
   - [27:02-29:00] 1/4 biến thể Ba Đáy
   - Daily > Weekly

2. **Cấu trúc chuẩn bị**
   - [29:00-35:00] N → San-Poh → Đáy cao
   - Perfect: >đáy 1, ≤26 phiên
   - OK: =/>đáy 1, >26 phiên

3. **MACD (bonus)**
   - [37:00-38:45] Phân kỳ dương

**San-Poh 2 phạm vi:**
- [30:00-33:00]
- Hẹp: 3 nến/sóng
- Rộng: 3 sóng/trend

**TÍN HIỆU ĐỦ (Pre-trend):**

1. **Giá × Kijun** [38:40-43:30]
   - Xanh đóng trên + bullish
   - Rủi ro cao
   - 1 unit

2. **3 Lính** [43:30-45:30]
   - 3 xanh lật lên
   - 1 unit

3. **Tenkan×Kijun + Chiku×Giá** [45:30-47:20]
   - BẮT BUỘC!
   - 1 unit

4. **San-Poh + Breakout**
   - An toàn
   - 1 unit

5. **Giá × Span B**
   - Tam hợp
   - Mạnh nhất

**Trend-on:**
- [47:36-50:00] Lặp #1-5 ở tạm nghỉ

**Trend-off:**
- [50:00-52:00] 3 sóng + gap → trailing → thoát

### [59:00-1:10:00] Đặt Lệnh Mua

**Cấu trúc nến:**
- 90%: Open → Down → Up → Close

**T: Trong phiên**
- Cuối giờ (14:00-14:30)
- Xác nhận xanh > Kijun

**T+1 trong vùng:**

*Buy Stop* (Preferred)
- [1:04:00-1:08:00]
- Trên open/đỉnh T
- Sai → không khớp
- Đúng → khớp
- Phòng thủ

*Buy Limit*
- 25%-50% thân T
- Giá tốt
- Risk lỡ

**T+1 gap:**
- [1:08:00-1:10:00]
- Limit dưới đỉnh T
- Không FOMO

### [1:10:00-1:20:00] Đặt Lệnh Bán

**3 phương pháp:**
- Tenkan/Kijun: sớm, 1/3
- Span B: dài, 1/3
- Nến breakout: linh hoạt, 1/3

### [1:14:30-1:35:40] Framework & Cảnh Báo

**ATR:**
- [1:15:00-1:17:50]
- Thấp → trend
- Cao → T-trading/tránh

**Kijun Role:**
- [1:18:00-1:24:00]
- Kháng cự → Hỗ trợ: tăng
- Retest OK: mạnh
- × 2 lần: yếu

**KJ/KM:**
- [1:19:40-1:24:00]
- KJ1: Dưới lên × Kijun, dưới Kumo
- KJ2: Trên xuống retest Kijun, trên Kumo
- KM1: Tam hợp dưới lên
- KM2: Retest Kumo trên xuống

**⚠️ Henkabi:**
- [1:27:00-1:34:00]
- SAI: = đỉnh/đáy
- ĐÚNG: khả năng thay đổi tâm lý
- Không đảo chiều ngay
- Thống kê, không huyền bí

### [1:35:40-2:52:00] Q&A & 10 Mã

**Q&A Lý Thuyết:**

1. **Xác định chu kỳ?**
   - Ưu tiên giá
   - Kết hợp thời gian + sóng
   - 3 hợp lưu → tin cậy

2. **San-Poh hẹp?**
   - 1 xanh → 2-3 đỏ → breakout
   - Hẹp/rộng đều OK

3. **Luôn 3?**
   - Thường 3
   - Có thể 2-4
   - Tâm lý → không tuyệt đối

4. **Tại sao không bán hết sớm?**
   - Có thể 4 sóng
   - Thoát dần cân bằng
   - Turtle 1 lần → lỡ/mất nhiều

5. **Khối lượng?**
   - CÓ - cộng thêm
   - Nhiều yếu tố → tốt

6. **Phái sinh?**
   - [2:32:00-2:35:00] OK
   - Tuần/ngày → chiến lược
   - Khung ngắn → entry
   - Tính size → 0.3%

7. **Khoảng cách đường?**
   - [2:52:00-2:57:00]
   - Hẹp → sideway → yếu
   - Rộng → xu hướng → mạnh

**10 Mã Phân Tích:**

**1. ACV - KHÔNG** [1:53:30-2:00:00]
- Tuần: Span B + Kijun ngang
- Ngày: tất cả xuống
- Kijun = kháng cự
- Sideway biên rộng
- **Kết luận**: rủi ro cao, chưa xu hướng

**2. PNJ - CHỜ** [2:00:00-2:04:30]
- Y-Y-N? có thể
- Đánh sâu
- **Kết luận**: chờ retest Kijun/Kumo + xanh

**3. PDR - RỦI RO** [2:04:30-2:10:00]
- Kijun + Span B ngang
- Giá dưới Kumo
- 3 sóng → lo Sanzan
- Tenkan×Kijun, Chiku×Giá có nhưng chưa xác nhận
- **Kết luận**: xuống > lên

**4. SSI - ĐIỀU CHỈNH** [2:10:00-2:14:30]
- 3 sóng N rõ
- Kijun fail 2 lần
- Gap kiệt sức
- 2 đỉnh
- **Kết luận**: tăng chấm dứt → sideway/giảm

**5. MSN - GIẢM** [2:14:30-2:18:00]
- 3-4 sóng đủ
- Span B ngang → giá × Span B
- Đỉnh↓, đáy↓
- **Kết luận**: giảm 100%

**6. CLC - CHỜ** [2:28:00-2:32:00]
- San-Poh đẹp, 3 nhịp
- Nhưng: trà đá, thanh khoản yếu (<10 tỷ)
- Giá dưới Kijun
- **Kết luận**: chờ retest đáy + xanh

**7. VPB - KẾT THÚC** [2:38:40-2:44:00]
- Tăng dài
- 2 đỉnh (vai-đầu-vai?)
- × Kijun 2 lần → yếu
- **Kết luận**: 2 sóng giảm → chờ 3
- Nếu giữ: đã nên cắt ở Kijun

**8. CII - KIỆT SỨC** [2:44:00-2:47:30]
- 3 sóng (mỗi sóng 1-2-3)
- 3 gap
- MACD phân kỳ?
- **Khuyến cáo**: đóng ở Kijun, không chờ Span B (xa)

**9. GEX - 3 KỊCH BẢN** [2:35:10-2:39:00]
- 3 sóng + gap
- Kịch bản:
  1. Sideway
  2. Retest → sập (3 đỏ)
  3. Thủng → giảm
- **Triết lý**: "Có kế hoạch cho cả 3, không cần biết nào xảy ra"

**10. HDC - YẾU** [2:47:00-2:52:00]
- Sideway dài
- 2 sóng → sóng 3?
- Gap kiệt sức
- × Kijun, retest bị đẩy (đỏ)
- Kijun = kháng cự
- **Kết luận**: xuống > lên

### [2:18:00-2:28:00] Trailing Stop Chi Tiết

**3 Loại:**

**1. Kijun (Unit 1):**
- Kijun ↑ → stop ↑
- × Kijun → đóng

**2. Span B (Unit 2):**
- Span B ↑ → stop ↑
- × Span B → đóng
- Ăn dài

**3. Nến Breakout (Unit 3):**
- [2:24:00-2:28:00]
- Breakout mới → stop mới
- Càng cao → càng chặt
- Ví dụ:
  - B1 → stop dưới 1
  - B2 → stop dưới 2
  - B3 → stop dưới 1-2 (siết)

**Chiến lược:**
- Dài: 3 theo Span B (trả nhiều nếu đảo)
- Cân bằng: 1 nến + 1 Kijun + 1 Span B
- An toàn: 2 nến + 1 Kijun

## Phương Pháp / Hệ Thống

### Ichimoku + Sakata (Tích Hợp)

**Mục đích:**
- Kết hợp Sakata (chu kỳ) + Ichimoku (tín hiệu)
- Cải thiện win rate vs Turtle

**Thành phần:**

1. **Chu kỳ (Sakata):**
   - San-Sen, San-Poh, Sanzan

2. **Tín hiệu (Ichimoku):**
   - 5 đường
   - 10 tín hiệu
   - KJ1/KJ2/KM1/KM2

3. **Hỗ trợ:**
   - Thời gian: Henkabi, N/E-target
   - Sóng: N-wave, V-wave, Yugi
   - Giá: ATR

**Khi/Tại sao:**
- Trend following trung-dài (tuần-ngày)
- Tận dụng sóng lớn
- Giảm stress

**Ưu điểm:**
- Win rate > Turtle
- Rõ ràng, khách quan
- Ít stress

**Nhược điểm:**
- Phức tạp hơn Turtle
- Cần thực hành

**Giả định:**
- Thị trường có chu kỳ
- Tâm lý lặp lại
- ATR phản ánh giai đoạn

## So Sánh

### vs The Turtle

| Tiêu chí | Turtle | Hệ thống này |
|----------|--------|--------------|
| Entry | Phá Donchian 20 | Lọc Sakata + Ichimoku |
| Win rate | ~40% | ~60-70% (ước) |
| Stop | 2%/lần | 0.3-1% phân tầng |
| Stress | Cao (stop liên tục) | Thấp hơn |
| Exit | 1 lần | 3 lần |
| Quản lý | Tuyệt vời | Học Turtle |

### vs Elliott Wave

| Tiêu chí | Elliott | Ichimoku+Sakata |
|----------|---------|------------------|
| Khách quan | Thấp (10→20 kịch bản) | Cao (10→1 kết luận) |
| Độ khó | Rất khó | Trung bình |
| Kinh nghiệm | Rất nhiều | Vừa |

## Ưu/Nhược Điểm

**Ưu điểm:**
- Win rate cao hơn các hệ thống đơn giản
- Khách quan, ít chủ quan
- Quản lý vốn nghiêm ngặt
- Phù hợp tâm lý trader Việt
- Có kế hoạch cho mọi kịch bản

**Nhược điểm:**
- Cần học nhiều khái niệm
- Thời gian thực hành dài hơn
- Đôi khi bỏ lỡ cơ hội (do lọc kỹ)

**Giới hạn:**
- Không phải thần thánh, vẫn có thua
- Cần kỷ luật cao
- Phụ thuộc thanh khoản (tránh <10 tỷ/phiên)
- Không áp dụng cho cổ phiếu "trà đá" giá quá thấp

## Q&A Quan Trọng

**Q: Tại sao không bán hết khi thấy Trend-off?**
- A: Có thể 4 sóng thay vì 3; thoát dần linh hoạt hơn; Turtle bán 1 lần dễ lỡ hoặc mất nhiều

**Q: Henkabi là gì? Dùng như thế nào?**
- A: Ngày biến hóa = khả năng cao thay đổi tâm lý (KHÔNG phải đỉnh/đáy chắc); chỉ tham khảo; thống kê empirical Hosoda

**Q: ATR quyết định gì?**
- A: Thấp = trend following (vùng tích lũy); Cao = T-trading/tránh (vùng cuối)

**Q: Phái sinh áp dụng được không?**
- A: Được; phân tích tuần/ngày cho chiến lược; dùng khung ngắn cho entry; tính position size → 0.3%/lệnh

**Q: Khoảng cách Tenkan-Kijun hoặc Span A-B có ý nghĩa?**
- A: Hẹp = sideway, hỗ trợ/kháng cự yếu; Rộng = xu hướng, mạnh; Kumo dày = vùng mạnh

**Q: Khối lượng có quan trọng?**
- A: CÓ - yếu tố cộng thêm; kết hợp nhiều yếu tố càng tốt

## Bài Tập / Hành Động

**Sau bài học:**
- Xem lại bảng chân nến bullish/bearish
- Xem lại ATR (3 slide bài trước)
- Thực hành: nhận diện 4 giai đoạn trên 5-10 mã

**Bài 6 (ngày mai):**
- Backtest thủ công 1-4 mã
- Áp dụng framework đầy đủ
- Đánh giá KJ1/KJ2/KM1/KM2

**Bài 8:**
- Quy trình lọc mã toàn thị trường
- Quản lý danh mục

**Thực hành liên tục:**
- Phân tích 3-5 mã/ngày
- Ghi chép setup, kết quả
- Review cuối tuần

## Tài Nguyên

- Sách "Phân tích kỹ thuật" (QMV) - MACD phân kỳ
- Bảng chân nến Sakata (bài trước)
- ATR indicator (3 slide bài trước)
- Lệnh điều kiện (conditional order) trên các sàn

## Thuật Ngữ

- **Pre-trend**: giai đoạn đáy/đỉnh, chưa xu hướng rõ (San-Sen forming)
- **Trend-on**: xu hướng đã hình thành, đang phát triển
- **Trend-off**: xu hướng kết thúc (San-Poh sóng 3 + gap kiệt sức)
- **San-Sen**: 3 dòng sông - mô hình đảo chiều đáy
- **San-Poh**: 3 vùng tạm nghỉ (3 nến hoặc 3 sóng consolidation)
- **Sanzan**: 3 đỉnh núi - mô hình đảo chiều đỉnh
- **Tam hợp trí mạng**: Tenkan×Kijun + Chiku×Giá + Giá×Kumo cùng lúc - tín hiệu mạnh nhất
- **Hard stop**: stop loss cứng, không di chuyển (2N ban đầu)
- **Trailing stop**: stop di động theo giá (Kijun, Span B, hoặc nến)
- **KJ1/KJ2**: Kijun signal (1=dưới Kumo, 2=trên Kumo)
- **KM1/KM2**: Kumo signal (1=tam hợp từ dưới, 2=retest từ trên)
- **Henkabi**: ngày biến hóa - khả năng cao thay đổi tâm lý (KHÔNG phải đỉnh/đáy tuyệt đối)
- **Gap kiệt sức**: gap sau 3 sóng/cuối trend → cảnh báo đảo chiều
- **T-trading**: giao dịch ngắn trong sideway biên rộng/ATR cao
- **Sideway biên hẹp**: ATR thấp, Kijun + Span B gần, dễ breakout xu hướng
- **Sideway biên rộng**: ATR cao, dao động lớn, khó xu hướng
- **Kumo**: đám mây Ichimoku (vùng giữa Span A và Span B)
- **N**: ATR(20) - Average True Range 20 periods
- **2N**: gấp đôi ATR - dùng làm stop loss chuẩn

## Trích Dẫn Quan Trọng

- [03:25] "Cái việc đầu tiên bắt buộc phải phân tích và nhận định thị trường đang ở giai đoạn nào"
- [11:27] "Hút thuốc và uống bia rượu có hại sức khỏe, nhưng nghiện quá thì ở đây cũng có bán"
- [13:50] "The Turtle tỷ lệ thắng thấp nhưng quản lý vốn tuyệt vời nên vẫn thành công"
- [39:15] "Điều kiện cần phải có rồi, lúc đó mới xem điều kiện đủ"
- [55:25] "10 người nhìn Ichimoku sẽ nói hoàn toàn giống nhau, không thể khác được"
- [1:17:45] "Chúng ta không phải thầy bói, chúng ta đánh theo khoa học, theo xác suất thống kê thôi"
- [1:30:00] "Henkabi không phải số thần bí từ hành tinh khác, chỉ là thống kê empirical"
- [1:33:35] "Đừng ảo tưởng quá mức, tất cả đều là khả năng và xác suất"
- [2:38:00] "Không cần biết nó đi kiểu nào, chúng ta đều có kế hoạch đối phó với nó hết"
- [2:54:00] "Khoảng cách hẹp = yếu, rộng = mạnh - đơn giản vậy thôi"

## Lưu Ý Quan Trọng Từ Giảng Viên

### Về Tâm Lý Giao Dịch
- [40:00-42:00] Turtle thất bại nhiều do stress từ stop loss liên tục → hệ thống này giảm stress
- [56:00-57:30] Trader thua vì: kỳ vọng quá lớn → chấp nhận rủi ro quá cao → tài khoản cháy
- [1:32:00-1:34:00] Đừng nghĩ Henkabi = đoán được đỉnh/đáy → tâm lý nguy hiểm

### Về Phân Tích
- [53:00-55:00] Elliott Wave: 10 người → 20 kịch bản (chủ quan) vs Ichimoku: 10 người → 1 kết luận (khách quan)
- [2:17:00-2:18:00] Trong thực tế: mô hình không hoàn hảo 100%, chấp nhận tương đối
- [2:28:00-2:32:00] Tránh mã thanh khoản <10 tỷ/phi

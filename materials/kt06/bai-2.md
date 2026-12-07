# Tư duy “bất bại” và hệ thống Turtle: quản trị rủi ro đa tầng, định cỡ vị thế bằng ATR, vào/thoát lệnh bằng Donchian; thích nghi cho thị trường Việt Nam
- Giảng viên: Đức Lê
- Tổng thời gian (approx.): ~02:25:00
- Mục tiêu chính:
  - Hiểu tư duy “bất bại”: kiểm soát điều duy nhất ta làm chủ được là “không thua lớn”.
  - Mổ xẻ hệ thống Turtle (The Turtle): quản trị rủi ro — quản lý vốn — vào/thoát lệnh.
  - Nắm khái niệm N (ATR), True Range, Donchian Channel, Unit, Trailing stop.
  - Xây hệ thống quản trị rủi ro 3 tầng và thích nghi cho cổ phiếu Việt Nam (T+2.5).
  - Giới thiệu hệ QMV Turtle Ichimoku (risk theo Turtle, tín hiệu sẽ học bằng Ichimoku ở buổi sau).
- Điều kiện tiên quyết:
  - Tư duy xác suất và kỳ vọng dương (positive expectancy) của hệ thống (đã học buổi trước).

## Tóm tắt ý chính
- Trong 5 kịch bản của mọi lệnh (thắng lớn/nhỏ, hòa vốn, thua nhỏ, thua lớn), chỉ “thua lớn” là ta kiểm soát được; mục tiêu số 1: đừng thua lớn.
- Turtle thắng nhờ quản trị rủi ro và vốn xuất sắc (3 tầng), không phải nhờ điểm vào “thần thánh”.
- N (ATR) chuẩn hóa biến động; đặt stop theo bội số N (thường 2N) và tính khối lượng sao cho rủi ro tiền tối đa mỗi lệnh luôn cố định.
- Donchian breakout (20/55 phiên) để vào lệnh; trailing stop bằng Donchian (10/20) để giữ xu hướng; không đặt chốt lời cố định.
- Rủi ro danh mục phải giới hạn theo tương quan; giảm quy mô khi sụt giảm vốn (drawdown) để tránh “vòng xoáy tử thần”.
- Optimal f (Ralph Vince) tối ưu tăng trưởng nhưng drawdown quá lớn; thực chiến thường dùng Kelly “bảo thủ” ~2%/lệnh; giảng viên đề nghị 1%/mã cho cổ phiếu VN.
- Bản gốc Turtle có drawdown rất lớn (Dennis từng -50%+ hai lần). Jerry Parker giảm rủi ro, đổi lấy lợi nhuận 20–30%/năm và DD tối đa <8%.
- Hệ QMV Turtle Ichimoku: áp dụng quản trị vốn Turtle, chia 3 lần vào (T+2.5), giới hạn rủi ro 1%/mã; tín hiệu vào/ra sẽ dùng Ichimoku (buổi sau).

## Mục lục
1. [00:00:00–00:00:31] Khởi động và lưu ý xem lại phần đầu
2. [00:00:33–00:02:20] Mục tiêu buổi học: tư duy “bất bại” và mổ xẻ hệ Turtle
3. [00:02:56–00:19:57] 5 kịch bản của một giao dịch và điều duy nhất kiểm soát được
4. [00:10:51–00:26:02] Tư duy xác suất (điều kiện cần) và “bất bại” (điều kiện đủ)
5. [00:26:02–00:41:51] Sai lầm thường gặp: all-in, kỳ vọng phi thực tế, ví dụ lịch sử và Buffett quote
6. [00:41:51–00:51:57] Optimal f vs Kelly; chọn % rủi ro/mỗi lệnh
7. [00:51:57–00:58:49] Hệ Turtle — quản trị rủi ro đa tầng: tổng quan 3 tầng
8. [00:58:49–01:10:44] Tầng 1: N (ATR), True Range, cách tính và ý nghĩa
9. [01:10:44–01:22:44] Ứng dụng ATR: đặt stop theo N, định cỡ vị thế; ví dụ VPB cụ thể
10. [01:22:44–01:30:54] Tầng 3: giảm quy mô khi drawdown; ví dụ con số
11. [01:30:54–01:49:56] Vào/thoát lệnh Turtle: Donchian 20/55; filter, thêm vị thế, trailing stop
12. [01:49:56–02:00:52] Khó khăn tuân thủ; so sánh Dennis vs Jerry Parker
13. [02:00:52–02:17:59] Hệ QMV Turtle Ichimoku cho thị trường Việt Nam: quy tắc và giới hạn danh mục
14. [02:17:59–02:25:11] Q&A: ATR/N/Donchian, ví dụ VGS, macro, tài liệu, backtest, triển vọng buổi sau

## Chi tiết (time-anchored)
### [00:00:00–00:00:31] Khởi động
- Lời chào, bắt đầu đúng giờ; ai vào muộn xem lại trên web Học viện.

### [00:00:33–00:02:20] Mục tiêu buổi học
- Giải mã “tư duy bất bại” không phải khẩu hiệu marketing mà là bộ quy tắc và bước đi cụ thể.
- Mổ xẻ hệ Turtle “The Turtle”: tháo rời từng mảnh để đánh giá ưu/nhược, chọn phần áp dụng.

### [00:02:56–00:19:57] 5 kịch bản giao dịch và trọng tâm “không thua lớn”
- 5 kịch bản (chỉ có 5):
  - Thắng lớn (>10% ví dụ) — ngoài kiểm soát (phụ thuộc thị trường).
  - Thắng nhỏ — ngoài kiểm soát.
  - Hòa vốn — bình thường.
  - Thua nhỏ — coi như chi phí kinh doanh.
  - Thua lớn — hoàn toàn có thể loại bỏ/kiểm soát được.
- Key idea: chỉ “thua lớn” là ta kiểm soát được; 4 kịch bản còn lại phụ thuộc thị trường.
- Tư duy chuyên nghiệp: tập trung kiểm soát rủi ro và tồn tại; thắng (nhỏ/ lớn) là hệ quả khi điều kiện thuận.

### [00:10:51–00:26:02] Điều kiện cần & đủ để “vào nhóm 5%”
- Điều kiện cần: hệ thống kỳ vọng dương, để luật số lớn vận hành.
- Điều kiện đủ: tư duy bất bại — chấp nhận thua nhỏ, cắt lỗ nhanh, không thua lớn.
- Cơ chế tâm lý: không chấp nhận thua nhỏ thường dẫn đến “gồng lỗ” thành thua lớn.

### [00:26:02–00:41:51] Rủi ro tự thân: all-in, kỳ vọng ảo, ví dụ lịch sử
- Phê bình all-in/full margin; một số lãi lớn là do chấp nhận rủi ro quá mức, không bền vững.
- Rủi ro đến từ tư duy của ta, không phải “sản phẩm/nhóm thị trường”.
- Buffett quote: “Khi thủy triều rút mới biết ai bơi không mặc quần” [00:25:01–00:25:59].
- Ví dụ 2006–2007: nhà đầu tư bán sạch và khóc trên sàn — minh họa “chết trước khi cách mạng thành công”.
- Quy tắc kinh nghiệm: nếu nghĩ chịu được -20% tài khoản, hãy thiết kế hệ thống chỉ rủi ro ~một nửa (10%).

### [00:41:51–00:51:57] Optimal f vs Kelly
- Ralph Vince — Optimal f: tối ưu tăng trưởng vốn nhưng drawdown lớn, khó chịu đựng.
- Thực chiến thường dùng Kelly “bảo thủ” ~2% rủi ro/lệnh; Turtle cũng ~2%; giảng viên dùng 1% với cổ phiếu VN.

### [00:51:57–00:58:49] Turtle: quản trị rủi ro đa tầng (overview)
- Ba tầng: (1) rủi ro từng lệnh (ATR/N, unit sizing), (2) giới hạn theo nhóm tương quan/danh mục, (3) giảm quy mô khi drawdown.

### [00:58:49–01:10:44] Tầng 1 — ATR/N và True Range
- Định nghĩa:
  - True Range (TR): max của 3 cách: (High-Low), |High_today - Close_yday|, |Close_yday - Low_today|.
  - ATR: trung bình TR (Turtle thường dùng 20 phiên; mặc định phổ biến 14).
  - N: lấy bằng ATR; xem như “độ ồn”/biến động chuẩn hóa của mã.
- Ý nghĩa:
  - Chuẩn hóa rủi ro giữa mã biến động mạnh/yếu.
  - Dùng đặt stop theo bội số N (2N/2.5N/3N) để tránh bị quét do “độ ồn” bình thường.
  - Dùng tính khối lượng sao cho khi giá đi 1N, số tiền rủi ro đúng % tài khoản đặt trước.

### [01:10:44–01:22:44] Ứng dụng ATR vào stop và sizing (ví dụ)
- Quy trình:
  - Chọn ATR20 => N.
  - Đặt stop = giá vào – 2N (ví dụ).
  - Tính khối lượng = (tiền rủi ro cho phép)/ (khoảng stop tính theo tiền).
- Ví dụ VPB:
  - Giá ~31,100; ATR20 ~1,250 => N=1,250; 2N=2,500; stop ~28,600.
  - Tài khoản 1 tỷ; rủi ro 2% = 20 triệu => khối lượng tối đa ≈ 20,000,000 / 2,500 = 8,000 cp.
- Nhắc: ATR còn dùng để quyết định khoảng cách stop phù hợp từng mã (biến động lớn -> stop xa hơn, khối lượng ít hơn).

### [01:22:44–01:30:54] Tầng 3 — Quy tắc giảm quy mô khi drawdown
- Nếu vốn giảm >10% so với đầu kỳ, “co vốn” tính toán xuống 80% để hạ quy mô lệnh (ví dụ từ 20 triệu xuống 16 triệu mỗi lệnh).
- Mục tiêu: ngăn vòng xoáy thua lỗ kép khi điều kiện xấu.

### [01:30:54–01:49:56] Vào/thoát lệnh Turtle bằng Donchian
- Hệ thống ngắn hạn (S1):
  - Vào long khi phá đỉnh 20 ngày; short khi thủng đáy 20 ngày (thị trường cho phép 2 chiều).
  - Bộ lọc: bỏ qua tín hiệu mới nếu giao dịch trước đó là giao dịch thắng (tránh “cú cuối chu kỳ”).
- Hệ thống dài hạn (S2):
  - Vào khi phá 55 ngày; nếu S1 bị bỏ qua mà tiếp tục phá 55 ngày thì bắt buộc vào để không lỡ trend lớn.
- Thêm vị thế:
  - Thêm tối đa 4 unit; mỗi unit bổ sung cách nhau 0.5N khi giá đi đúng hướng.
  - Mỗi lần thêm vị thế, nhích stop lên tương ứng 0.5N (initial stop cho toàn vị thế).
- Thoát lệnh:
  - Bị chạm stop (initial/được nhích lên) thì thoát ngay; hoặc
  - Trailing stop theo Donchian: nếu vào theo 20 ngày thì thoát theo đáy Donchian 10 ngày; nếu vào theo 55 ngày thì thoát theo đáy Donchian 20 ngày.
  - Không đặt take profit cố định; để lệnh chạy theo xu hướng.
- Thực thi:
  - Ưu tiên lệnh limit/stop, tránh đuổi giá khi bứt phá mạnh; chờ retest nếu cần.
  - Khi có nhiều tín hiệu: mua thị trường mạnh nhất, bán thị trường yếu nhất.

### [01:49:56–02:00:52] Kỷ luật vs Drawdown; Dennis vs Jerry Parker
- Tuân thủ khó hơn tưởng tượng; “có thể công khai quy tắc nhưng hiếm ai tuân thủ”.
- Dennis từng chịu 2 drawdown >50%, phải đóng quỹ do nhà đầu tư rút vốn.
- Jerry Parker giảm rủi ro để phù hợp tổ chức: lợi nhuận 20–30%/năm; drawdown tệ nhất <8%; dễ huy động vốn, bền vững hơn.

### [02:00:52–02:17:59] Hệ QMV Turtle Ichimoku (thích nghi cho Việt Nam)
- Mục tiêu: giữ linh hồn quản trị rủi ro của Turtle, dùng Ichimoku làm tín hiệu (sẽ học buổi sau), phù hợp T+2.5.
- Quy tắc cốt lõi:
  - ATR20 => N; stop mặc định 2N (có thể 2.5N/3N thì giảm khối lượng tương ứng).
  - Rủi ro/mã: 1% tài khoản (bảo thủ hơn 2%).
  - Vào lệnh chia 3 lần (mỗi lần ~0.3% rủi ro) ở các phiên khác nhau để giảm rủi ro T+2.5.
- Giới hạn danh mục (tầng 2):
  - 1 cổ phiếu: tối đa 3 unit ≈ 1% rủi ro.
  - 1 ngành (tương quan cao): tối đa 3 mã ≈ 9 unit ≈ 3% rủi ro.
  - Toàn danh mục: tối đa 30 unit ≈ 10% rủi ro danh mục.
  - Hệ quả: nếu full 30 unit và gặp đảo chiều đồng loạt, mất ~10%. Hai chuỗi xấu liên tiếp ~20% (vẫn “sống sót”). Nếu dùng 2%/mã kiểu Turtle, rủi ro chuỗi có thể x2.
- Quy tắc “co vốn” khi drawdown: nếu vốn <90% ban đầu, tính vốn “ảo” là 80% để tiếp tục sizing bảo thủ.

### [02:17:59–02:25:11] Q&A (trích ý chính)
- Cắt lỗ theo “cảm nhận sai lệnh” thay vì chờ stop? Được, miễn cắt sớm khi sai; trọng tâm: phải cắt, không mặc cả [01:41:51–01:46:05].
- Tính TR/ATR: 3 cách TR, lấy lớn nhất; ATR là trung bình TR (Turtle dùng 20 phiên) [00:58:49–01:10:44].
- Ví dụ VGS: ATR20 ~1.3k => N=1,300; giá vào ~31,600; stop 2N => 29,000; tài khoản 1 tỷ, rủi ro 1% = 10 triệu => khối lượng ~3,800 cp; chia 3 lần vào [01:10:44–01:22:44] + [01:49:56–02:00:52] + [02:17:59–02:21:44].
- Trailing stop: khi Donchian đáy vượt lên trên initial stop thì bỏ stop cũ, bám theo đáy Donchian (chỉ kéo lên, không kéo xuống) [01:49:56–01:57:08].
- Macro cập nhật vào hệ thống? Dùng macro để chọn tham gia/không và chọn ngành/mã; còn vào/ra là cơ học theo quy tắc [02:12:23–02:13:41].
- Tài liệu: Michael Covel “Giao dịch theo xu hướng” (đã dịch) — đọc tham khảo; nội dung cốt lõi đã giảng [02:20:56–02:23:22].
- Vì sao ATR=20, Donchian=20/55/10? Kết quả thực nghiệm/backtest; khuyến nghị tự backtest trên dữ liệu VN để tăng niềm tin và hiệu quả [02:18:41–02:21:44].
- Thị trường không T+2.5 (vàng, forex, phái sinh): có thể vào full unit 1 lần; vẫn có thể chia nhỏ để giảm rủi ro theo Turtle [02:35:52–02:39:16].

## Giải thích phương pháp / hệ thống
- The Turtle system:
  - Mục đích: Theo xu hướng đa thị trường bằng quản trị rủi ro nghiêm ngặt và quy tắc cơ học.
  - Thành phần:
    - Tầng 1 (per-trade): ATR/N, stop theo bội số N (thường 2N), unit sizing theo % vốn.
    - Tầng 2 (portfolio): giới hạn unit theo thị trường/tương quan/direction (ví dụ 4/6/10 unit; 12 unit theo 1 chiều).
    - Tầng 3 (equity): giảm quy mô khi drawdown (ví dụ vốn <90% ⇒ tính như 80%).
    - Vào/thoát: Donchian 20/10 (ngắn), 55/20 (dài); filter “bỏ qua sau thắng”; add 0.5N; trailing stop.
  - When/why to use: Thị trường đa tài sản; bám trend dài; không dự đoán, chỉ phản ứng breakout.
  - Pros: Quy tắc rõ ràng; chuẩn hóa rủi ro; bắt được trend lớn; sống sót qua chu kỳ xấu.
  - Cons: Tỷ lệ thắng thấp; drawdown lớn nếu rủi ro mỗi lệnh cao; khó tuân thủ kỷ luật; nhiều whipsaw sideway.
  - Constraints/assumptions: Cần tuân thủ tuyệt đối; quản trị vốn là “linh hồn” hệ thống.

- QMV Turtle Ichimoku (đề xuất của giảng viên):
  - Mục đích: Giữ “linh hồn” quản trị rủi ro Turtle, thích nghi T+2.5, dùng Ichimoku làm tín hiệu vào/ra (học buổi sau).
  - Thành phần:
    - ATR20 làm N; stop mặc định 2N; rủi ro 1%/mã; chia 3 lần vào (≈0.3% mỗi lần).
    - Giới hạn danh mục: 3 unit/mã; 3 mã/ngành; 30 unit toàn danh mục (~10% rủi ro tối đa).
    - Giảm quy mô khi drawdown (vốn <90% ⇒ sizing theo 80%).
  - When/why: Cổ phiếu Việt Nam (T+2.5); ưu tiên ổn định, bảo toàn vốn.
  - Pros: Rủi ro danh mục được chặn ở mức “sống sót”; phù hợp tâm lý và nhà đầu tư tổ chức.
  - Cons: Lợi nhuận kỳ vọng nhỏ hơn Turtle “full rủi ro”; có thể “bỏ lỡ” một phần xu hướng do chia nhỏ.

## Thảo luận
- Turtle gốc (2%/lệnh, add đến 4 unit) vs QMV (1%/mã, 3 unit, giới hạn 30 unit):
  - Turtle gốc: lợi nhuận “nổ” khi có xu hướng lớn, nhưng drawdown rất lớn; khó phù hợp vốn khách hàng.
  - QMV: lợi nhuận vừa phải nhưng drawdown thấp, dễ duy trì kỷ luật, phù hợp điều kiện VN.

## Q&A
- “Stop theo ATR hay theo chỉ báo BB của hệ thống?” → Chọn một cách nhất quán; điểm mấu chốt là định cỡ vị thế theo khoảng stop để % rủi ro tiền đúng mục tiêu [02:21:58–02:22:50].
- “Macro thay đổi thì đổi tham số?” → Không; macro dùng để chọn thị trường/nhóm ngành; còn tham số vào/ra giữ tính cơ học [02:12:23–02:13:41].
- “Vì sao 20/55?” → Do thực nghiệm; nên backtest trên dữ liệu VN để xác quyết [02:18:41–02:21:44].
- “Thêm vị thế có cần đợi lãi 1.2N?” → Sẽ nói kỹ ở phần tín hiệu (buổi sau) [01:58:02–02:01:56].

## Bài sau
- Tuần sau: học Ichimoku làm hệ thống tín hiệu (vào/ra).
- Thực hành:
  - Cài và dùng ATR(20), Donchian(10/20/55) trên TradingView; luyện tính N, stop và khối lượng.
  - Tự backtest tham số (ATR length, bội số N, cấu trúc trailing) trên dữ liệu VN để chọn giá trị phù hợp.
- Xem lại phần đầu buổi học trên web Học viện nếu lỡ.

## Học liệu liên quan
- Sách: Michael Covel — “Giao dịch theo xu hướng” (đã dịch tiếng Việt) [02:20:56–02:23:22].
- Khái niệm/toán học: Ralph Vince — Optimal f; quy tắc Kelly [00:41:51–00:51:57].
- Công cụ: TradingView — chỉ báo ATR, kênh Donchian [01:40:16–01:45:24].

## Thuật ngữ (ngắn gọn)
- True Range (TR): Độ biến động thực trong phiên — max của ba khoảng (H-L, |H-C_prev|, |C_prev-L|).
- ATR (Average True Range): Trung bình động của TR (thường 20 phiên) — đo “độ ồn” giá.
- N: Ký hiệu cho ATR; đơn vị biến động chuẩn hóa.
- Unit: Gói khối lượng được tính sao cho giá đi 1N gây ra rủi ro tiền = % vốn đặt trước.
- Donchian Channel: Kênh bao đỉnh/đáy N phiên; dùng cho breakout và trailing stop.
- Trailing stop: Mức dừng lỗ di động đi theo xu hướng (chỉ kéo lên trong lệnh long).
- Drawdown (DD): Mức sụt giảm vốn từ đỉnh đến đáy trong một giai đoạn.

## Trích dẫn
- “Bạn có thể đăng các quy tắc giao dịch của tôi cho báo, nhưng chẳng ai tuân theo chúng.” — [01:56:48–01:57:08]
- “Khi thủy triều rút xuống, mới biết ai bơi mà không mặc quần.” — [00:25:01–00:25:59]


## Thông tin chung
- Tên bài học: Bài 5 – Biểu đồ Footprint và Phân tích Dòng tiền (Order Flow)
- Giảng viên: Đức Lê
- Tổng thời lượng: ~2:22:44. Ngày học: 23/07/2026.
- Mục tiêu bài học: Giới thiệu biểu đồ Footprint như một công cụ hiện đại giúp phân tích chi tiết hành vi mua bán bên trong mỗi cây nến, từ đó đọc vị tâm lý thị trường, phát hiện sức mạnh/yếu ớt ẩn giấu, và xác định điểm vào lệnh/chốt lời chính xác hơn so với biểu đồ nến truyền thống.
- Tóm tắt nội dung: Quang Ngyễn

---

## PHẦN 1 – MỤC LỤC THEO THỜI GIAN
1. `[0:00:30]` Giới thiệu công cụ mới: Từ nến vẽ tay đến biểu đồ Footprint
2. `[0:01:30]` Q&A: Những câu hỏi tồn đọng từ Wyckoff, VSA, Volume Profile
3. `[0:02:33]` Q&A 1: Xác nhận phá vỡ giả và cách vào lệnh theo LPS
4. `[0:08:43]` Q&A 2: Phân tích cấu trúc Wyckoff cổ phiếu STB
5. `[0:15:59]` Q&A 3: Xác định mục tiêu giá khi không dùng Point & Figure
6. `[0:24:47]` Q&A 4: Đánh giá cổ phiếu MWG (Thế Giới Di Động)
7. `[0:29:22]` Q&A 5: Phân biệt Volume tăng lành mạnh và Volume tăng bất thường
8. `[0:38:08]` Bài 5 Chính thức: Hạn chế của nến Nhật và sức mạnh của Footprint
9. `[0:41:11]` Tầm quan trọng của thứ tự phân tích: Từ Vĩ mô đến Vi mô
10. `[0:43:44]` Cơ chế vận hành thị trường: Giá di chuyển để tìm thanh khoản
11. `[0:48:08]` Hai nguyên nhân chính khiến giá đảo chiều: Cạn kiệt vs Tường chặn
12. `[0:52:19]` Phân biệt Lệnh Chủ động (Market) và Lệnh Thụ động (Limit)
13. `[1:01:48]` Giải mã cấu trúc một thanh nến Footprint: Bên trái và Bên phải
14. `[1:07:20]` Phân tích chuyên sâu: Phát hiện phân phối (Điểm yếu) ẩn trong nến tăng
15. `[1:12:47]` Phân tích chuyên sâu: Phát hiện tích lũy (Sức mạnh) ẩn trong nến giảm
16. `[1:15:10]` Ứng dụng thực hành: Quan sát trận địa mua/bán trên VN30 và Phái sinh
17. `[1:19:49]` Công cụ Delta: Đo lường chênh lệch sức mạnh Mua/Bán chủ động
18. `[1:22:15]` Khái niệm COT (Commit of Trader): Điểm khối lượng giao dịch lớn nhất
19. `[1:26:54]` Thực hành: Phân tích COT và Delta để dự đoán đỉnh ngắn hạn
20. `[1:32:07]` Hiện tượng Mất cân bằng xếp chồng (Stacked Imbalance): Nguyên lý hình thành và ứng dụng
21. `[1:37:13]` Chiến lược "Săn" Trader mắc kẹt (Trapped Traders)
22. `[1:44:24]` Khái niệm Vùng Hấp thụ (Absorption Zone)
23. `[1:50:30]` Case Study 1: Phân tích Chi tiết Điểm mua cổ phiếu Vinamilk
24. `[1:58:33]` Case Study 2: Phân tích thất bại Hòa Phát – Tầm quan trọng của Tích lũy
25. `[2:02:34]` Phân biệt "Giá bị Từ chối" (Cạn cầu) và "Bị Tường Sell Limit chặn"
26. `[2:05:07]` Case Study 3: Phân tích Điểm mua và Thoát lệnh cổ phiếu STB
27. `[2:15:00]` Hướng dẫn về công cụ: Website VNOrderFlow và Ninja Trader

---

## PHẦN 2 – GIA SƯ GIẢI THÍCH CHUYÊN SÂU

### 1. `[0:00:30]` Giới thiệu công cụ mới: Từ nến vẽ tay đến biểu đồ Footprint

**Nội dung giáo viên giảng:**
- Trước đây có các công cụ phân tích kỹ thuật cổ điển như Ichimoku, Sóng Elliott, Wyckoff được phát triển hơn 100 năm trước khi chưa có máy tính và phải vẽ biểu đồ bằng tay.
- Ngày nay, công nghệ phát triển cho phép tạo ra các công cụ hiện đại hơn như Volume Profile và đặc biệt là biểu đồ Footprint, thứ mà trước đây nếu không có máy tính thì "thua, không vẽ được".

**(Gia sư mở rộng):**
- Hãy hình dung 100 năm trước, trader chỉ có giấy và bút để vẽ các đường giá. Những phương pháp họ tạo ra (Wyckoff, Ichimoku) tập trung vào việc đọc cấu trúc giá (P&F, sóng đếm) vì đó là những thông tin họ có.
- Footprint là một cuộc cách mạng. Nó không chỉ cho chúng ta biết cây nến đóng cửa ở đâu, Volume bao nhiêu, mà còn cho ta "công thức" tạo ra cây nến đó – ai đang kiểm soát cuộc chơi ở từng mức giá.

**Câu hỏi tự kiểm tra:**
- Điểm khác biệt lớn nhất của công cụ hiện đại như Footprint so với các công cụ cổ điển là gì?

**Key takeaway:** Footprint là biểu đồ của kỷ nguyên máy tính, cho phép nhìn sâu vào cấu trúc bên trong thị trường mà các phương pháp thủ công không làm được.

### 2. `[0:01:30]` Q&A: Những câu hỏi tồn đọng từ Wyckoff, VSA, Volume Profile

**Nội dung giáo viên giảng:**
- Giảng viên thông báo trước khi vào bài 5 sẽ trả lời các câu hỏi còn tồn đọng của học viên từ các buổi trước về White Coff (Wyckoff), nến VSA/VPA và Volume Profile.
- Trong lúc trả lời, nếu có thêm câu hỏi liên quan đến các chủ đề này, mọi người có thể hỏi tiếp để được giải đáp luôn.

**(Gia sư mở rộng):**
- Đây là một phương pháp sư phạm tốt. Việc ôn lại các khúc mắc từ bài cũ trước khi vào bài mới đảm bảo kiến thức nền tảng vững chắc cho tất cả mọi người. Nó cũng cho thấy các công cụ này có sự liên kết, không tách rời.

**Câu hỏi tự kiểm tra:**
*(Không có câu hỏi kiểm tra nội dung cho phần này)*

**Key takeaway:** Các kiến thức trong khóa học có tính hệ thống và kế thừa; mọi thắc mắc về bài cũ cần được giải quyết trước khi học nội dung nâng cao hơn.

### 3. `[0:02:33]` Q&A 1: Xác nhận phá vỡ giả và cách vào lệnh theo LPS

**Nội dung giáo viên giảng:**
- **Câu hỏi: "Giá break qua đỉnh cũ của LPS nhưng sau đó rút đỉnh, có được coi là break giả không? Có nên đợi giá đóng cửa rồi phiên sau mới vào lệnh?".**
- Minh họa bằng biểu đồ: Nếu giá xuyên qua đáy nhưng rút chân lên ngay, nó vẫn có khả năng là "Found break" và giá sẽ hồi lên để test lại.
- Điều kiện để hình thành sóng tăng là nó phải "phá được đỉnh" của cây nến đỏ phát động (cây nến lao mạnh chạm vào vùng hỗ trợ). Nếu không phá được, đó chỉ là hồi kỹ thuật (do người ta nhảy vào bắt đáy nhưng lực yếu).
- Thuật ngữ "Kill" có nghĩa là "giết chết", tức là phải có nến tiếp theo giết chết (vượt qua đỉnh nến phát động) thì xu hướng ngược lại mới hình thành.

**(Gia sư mở rộng):**
- Đây là một nguyên tắc nền tảng trong Price Action và Wyckoff: **Effort vs Result**. Cây nến bật lên (nỗ lực) nhưng không phá được đỉnh của cây nến "địch" trước đó (thiếu kết quả) thì nỗ lực đó không có giá trị. Chỉ khi nào đỉnh của lực lượng chủ chốt đối phương bị "Kill" (bị nuốt chửng), phe còn lại mới thực sự chiến thắng.

**Câu hỏi tự kiểm tra:**
- Để xác nhận một cú hồi kỹ thuật có chuyển thành đảo chiều thật hay không, chúng ta cần quan sát cây nến nào?

**Key takeaway:** Không mua/bán ngay khi thấy break qua hỗ trợ/kháng cự. Cần đợi nến xác nhận "Kill" (nuốt) đỉnh/đáy của nến phát động phía đối lập.

### 4. `[0:08:43]` Q&A 2: Phân tích cấu trúc Wyckoff cổ phiếu STB

**Nội dung giáo viên giảng:**
- **Câu hỏi: Gần đây STB có tạo 2 Spring tái tích lũy không?**
- Phân tích: Ở khung lớn, STB đang giao động ở vùng đỉnh cao, volume có dấu hiệu cạn. Vùng dưới (tích lũy trước đó) volume lớn dạng chữ "b" điển hình, bên trên gần như không có gì. Đây là tái tích lũy hơn là phân phối vì chưa thấy phân phối (volume trên cao vẫn nhỏ).
- Ở khung nhỏ hơn, giá tăng liên tục rồi đi ngang trong một Trading Range. Các nhịp điều chỉnh trước đó nhỏ, nhưng bây giờ có nhịp điều chỉnh biên độ và thời gian lớn hơn nhưng volume lại rất nhỏ (chưa phải Buying Climax).
- Ba kịch bản có thể xảy ra từ vùng này: (1) Có cú giảm tạo Spring rồi tăng; (2) Hấp thụ tại chỗ rồi Backup lên; (3) Tạo Upthrust trước rồi mới giảm tạo Spring hoặc backup.

**(Gia sư mở rộng):**
- Giảng viên nhấn mạnh **"Không nên vẽ theo kiểu dự báo một chiều"**. Đây là tư duy xác suất trong trading. Người phân tích giỏi không nói "Giá sẽ đi lên", mà nói "Có 3 kịch bản A, B, C. Tôi sẽ chờ thêm manh mối để xem kịch bản nào xảy ra, rồi lên kế hoạch tương ứng".
- Điều quan trọng cần lưu ý là khối lượng (volume) trong nhịp điều chỉnh. Nhịp điều chỉnh biên độ lớn, thời gian kéo dài nhưng volume cạn kiệt chứng tỏ không có áp lực bán thực sự - đây chính là dấu hiệu của tái tích lũy, không phải phân phối.

**Câu hỏi tự kiểm tra:**
- Khi thấy cổ phiếu tăng mạnh rồi điều chỉnh, tín hiệu nào cho thấy đó là Tái tích lũy chứ không phải Phân phối?

**Key takeaway:** Trong một Trading Range, volume của nhịp điều chỉnh là chìa khóa. Volume cạn = Tái tích lũy. Volume lớn bất thường = Cảnh báo phân phối.

### 5. `[0:15:59]` Q&A 3: Xác định mục tiêu giá khi không dùng Point & Figure

**Nội dung giáo viên giảng:**
- **Câu hỏi: Làm sao biết sóng tăng cuối cùng chạy đến đâu? Thầy dùng công cụ nào?**
- Phương pháp cổ điển của Wyckoff là dùng đồ thị Point & Figure (PNF) để đo chiều dài vùng tích lũy (nguyên nhân) và chiếu lên để tính mục tiêu giá (kết quả).
- Giảng viên cho rằng cách này có độ chính xác không cao và ông không muốn giới thiệu rộng rãi. Thay vào đó, ông quan sát hành vi: chừng nào chưa thấy phân phối (xả hàng của CEO/tay to) thì cứ giữ, khi nào thấy vùng phân phối (volume lớn, chững lại) thì mới thoát.
- Đối với STB, quá trình tích lũy và tăng kéo dài hàng năm, do đó nếu có phân phối thì cũng phải diễn ra hàng tháng trời, không thể trong vài ngày. Nhà đầu tư nhỏ lẻ có thể dễ dàng quan sát để thoát hàng mà không cần đoán đỉnh.

**(Gia sư mở rộng):**
- Quan điểm "không dùng PNF để bắt đỉnh" là một tiến hóa trong tư duy Wyckoff hiện đại. Việc "canh me" CEO phân phối bằng Volume và cấu trúc giá (thay vì đếm cột PNF) thực tế hơn. Nguyên tắc ở đây là: **"Xu hướng tiếp diễn cho đến khi có bằng chứng ngược lại rõ ràng"**. Bằng chứng đó chính là sự xuất hiện của vùng phân phối với volume khổng lồ trong một thời gian đủ dài.

**Câu hỏi tự kiểm tra:**
- Khi nào chúng ta nên chốt lời một cổ phiếu đang trong xu hướng tăng mạnh theo trường phái Wyckoff hiện đại?

**Key takeaway:** Thay vì cố gắng dự đoán chính xác điểm kết thúc sóng tăng, hãy tập trung quan sát sự xuất hiện của vùng Phân phối (volume cực lớn, giá chững lại) để ra quyết định.

### 6. `[0:24:47]` Q&A 4: Đánh giá cổ phiếu MWG (Thế Giới Di Động)

**Nội dung giáo viên giảng:**
- Đây là dạng cổ phiếu có tính chu kỳ cao. Volume Profile cho thấy toàn bộ vùng giao dịch lớn nhất (Fair Value) nằm ở dưới thấp.
- Cổ phiếu rất "thích đi lại" trong vùng giá trị. Khi vượt lên quá cao, nó sẽ nhanh chóng quay trở lại.
- Ở vùng giá cao hiện tại, lực bán chủ động (màu vàng) rất lớn. Sau một thời gian đi ngang, nó đã sập xuống.
- Lời khuyên: Không nên tham gia ở vùng đỉnh này. Chỉ nên mua ở vùng thấp khi có biểu hiện tích lũy trở lại. Ở nhịp trước, vùng dưới volume tăng rất mạnh khi có tay to nhảy vào.

**(Gia sư mở rộng):**
- MWG là ví dụ kinh điển cho chiến lược "mua ở vùng giá trị, bán ở vùng mở rộng". Hãy để ý logic: "Mèo nhỏ bắt chuột con, mèo to bắt chuột lớn. Tay to lớn thao túng cổ phiếu lớn". MWG là một cổ phiếu vốn hóa lớn, do đó "tay to" cần một biên độ rất rộng (từ đáy vùng giá trị lên đỉnh) mới đủ lợi nhuận để phân phối. Việc mua đuổi khi giá đã rời xa vùng họ mua là cực kỳ rủi ro.

**Câu hỏi tự kiểm tra:**
- Đối với cổ phiếu có tính chu kỳ cao như MWG, chiến lược giao dịch an toàn và tối ưu nhất là gì?

**Key takeaway:** "Mua ở vùng giá trị, chờ phân phối ở vùng mở rộng". Với những cổ phiếu có vùng volume profile lệch hẳn về dưới, không nên mua đuổi khi giá đã kéo lên quá cao và bắt đầu gặp áp lực bán.

### 7. `[0:29:22]` Q&A 5: Phân biệt Volume tăng lành mạnh và Volume tăng bất thường

**Nội dung giáo viên giảng:**
- Phân biệt "Volume tăng lành mạnh" (Healthy) và "Volume tăng bất thường" (điểm yếu).
- Tăng lành mạnh: Volume tăng lên một chút so với lúc cạn, cho thấy phe mua vẫn đang hấp thụ tốt lực bán, CEO chưa xả.
- Tăng bất thường: Volume tăng vọt quá lớn so với mặt bằng chung. Ví dụ, một cây nến xanh rất đẹp, volume tương đương 20 triệu cổ phiếu. Đây thường là lúc tay to tranh thủ tin tốt để xả hàng (ẩn chứa sự suy yếu). Ngược lại, một cây nến đỏ giảm dài, volume cực lớn cũng có thể ẩn chứa sức mạnh (lực mua bắt đáy).

**(Gia sư mở rộng):**
- Đây là mấu chốt của VSA (Volume Spread Analysis). Lượng mua vào để đẩy giá lên không thể tự nhiên sinh ra khối lượng khổng lồ nếu không có một lượng bán tương ứng khổng lồ. Vậy ai là người đủ sức bán ra 20 triệu cổ phiếu trong một nhịp tăng? Chỉ có thể là "tay to". Họ bán ra khi đám đông đang hưng phấn nhất. Đây chính là sự khác biệt giữa "nỗ lực có kết quả" (tăng nhẹ, bền vững) và "nỗ lực không có kết quả" (tăng mạnh, volume đột biến nhưng sau đó tịt ngóm).

**Câu hỏi tự kiểm tra:**
- Làm thế nào để phân biệt một cây nến xanh tăng mạnh kèm volume cao là tín hiệu tốt hay tín hiệu phân phối?

**Key takeaway:** Đừng mê mẩn những cây nến xanh khổng lồ. Hãy so sánh volume của nó với lịch sử. Nếu volume đột biến gấp nhiều lần trung bình, đó rất có thể là bẫy tăng giá để phân phối, không phải sức mạnh.

### 8. `[0:38:08]` Bài 5 Chính thức: Hạn chế của nến Nhật và sức mạnh của Footprint

**Nội dung giáo viên giảng:**
- Một cây nến Nhật chỉ cho biết giá mở cửa, đóng cửa, cao nhất, thấp nhất và tổng khối lượng. Ta có thể phán đoán sức mạnh dựa vào spread (thân nến) và volume, nhưng rất dễ bị nhầm.
- Ví dụ: Một cây nến xanh dài, volume lớn vẫn có thể là điểm yếu (như đã phân tích ở STB).
- Biểu đồ Footprint ra đời để khắc phục hạn chế đó. Nó cho chúng ta thấy "cấu trúc bên trong" của cây nến. Ngay cả thân nến cũng được vẽ ở giữa, nhưng kèm theo các con số ở hai bên biểu thị khối lượng mua/bán chủ động tại TỪNG MỨC GIÁ trong cây nến đó.

**(Gia sư mở rộng):**
- Hãy coi Footprint như phim X-quang của một cây nến. Nhìn bên ngoài (nến Nhật), ta thấy một người to khỏe, nhưng phim X-quang (Footprint) cho ta thấy xương của anh ta đang bị gãy. Sự mâu thuẫn giữa "vẻ ngoài" (giá đóng cửa cao) và "nội tạng" (cấu trúc mua bán hỗn loạn bên trong) chính là thứ Footprint giúp ta khám phá.

**Câu hỏi tự kiểm tra:**
- Một cây nến Nhật xanh, thân dài, volume lớn có phải lúc nào cũng là tín hiệu tốt không? Footprint giúp ta kiểm tra điều gì ở cây nến đó?

**Key takeaway:** Nến Nhật chỉ là "vỏ bọc". Footprint là công cụ cho phép trader nhìn vào "nội tạng" của thị trường để xác minh sức mạnh thực sự đằng sau mỗi biến động giá.

### 9. `[0:41:11]` Tầm quan trọng của thứ tự phân tích: Từ Vĩ mô đến Vi mô

**Nội dung giáo viên giảng:**
- Bài 2 (Volume Profile): Nhìn tổng quát cả khu rừng, cả chu kỳ dài.
- Bài 3 (Wyckoff): Phân tích một vùng nhỏ (Trading Range) để xem là tích lũy hay phân phối.
- Bài 4 (VSA/VPA): Phân tích 1 vài cây nến trong vùng nhỏ đó.
- Bài 5 (Footprint): Đi vào bên trong 1 cây nến, mức độ vi mô nhất.
- Cảnh báo: Tuyệt đối không được lạm dụng và đảo ngược thứ tự. Phải luôn nhìn tổng thể trước, rồi mới đi vào chi tiết.

**(Gia sư mở rộng):**
- Đây là nguyên tắc bất di bất dịch trong phân tích đa khung thời gian. Việc dùng Footprint để bắt đáy mà không nhìn Volume Profile ở khung lớn hơn giống như một người lính bắn tỉa nhìn thấy mục tiêu trong ống ngắm nhưng không biết mình đang đứng giữa bãi mìn. Bối cảnh (context) là tất cả. Một tín hiệu mua cực đẹp ở Footprint cũng trở nên vô nghĩa nếu nó nằm trong một vùng phân phối khung lớn.

**Câu hỏi tự kiểm tra:**
- Quy trình phân tích đúng đắn bao gồm mấy bước và hãy liệt kê thứ tự sử dụng các công cụ từ lớn đến nhỏ?

**Key takeaway:** Quy trình phân tích bất biến: Volume Profile -> Wyckoff -> VSA -> Footprint. Đi ngược quy trình này là "con đường chết" trong trading.

### 10. `[0:43:44]` Cơ chế vận hành thị trường: Giá di chuyển để tìm thanh khoản

**Nội dung giáo viên giảng:**
- Bản chất: Giá dịch chuyển từ vùng hết thanh khoản đến vùng còn nhiều thanh khoản.
- Ví dụ: Nếu CO muốn mua một lượng lớn ở vùng A, mua hết sạch rồi, buộc phải nâng giá lên vùng B cao hơn (vì ở đó còn người bán) để tiếp tục mua. Hành vi này đẩy giá lên.
- Ngược lại, nếu CO muốn bán, bán hết ở vùng A rồi, phải hạ giá xuống vùng B thấp hơn (nơi còn người mua) để khớp lệnh.
- Kết luận: Giá di chuyển không phải vì các chỉ báo, mà vì các lệnh mua/bán lớn tìm kiếm thanh khoản đối ứng.

**(Gia sư mở rộng):**
- Hãy quên đi suy nghĩ "giá tăng vì tin tốt". Giá tăng là vì dòng tiền lớn (thường là tổ chức) chấp nhận trả giá cao hơn để có được cổ phiếu. Họ làm vậy vì ở mức giá hiện tại không có đủ người bán cho họ. Footprint chính là công cụ ghi lại "dấu vết" của những dòng tiền lớn này. Nó trả lời câu hỏi: "Ở mức giá nào, dòng tiền lớn đã phải trả giá cao hơn để mua vào (hoặc hạ giá để bán ra)?"

**Câu hỏi tự kiểm tra:**
- Theo bài giảng, đâu là động cơ thực sự khiến giá cổ phiếu dịch chuyển?

**Key takeaway:** Giá di chuyển là hệ quả của việc các dòng tiền lớn (tổ chức) dịch chuyển để "ăn" các vùng thanh khoản. Footprint ghi lại hành trình đó.

### 11. `[0:48:08]` Hai nguyên nhân chính khiến giá đảo chiều: Cạn kiệt vs Tường chặn

**Nội dung giáo viên giảng:**
- Trường hợp 1: **Cạn cầu/Cạn cung.** Không còn ai muốn mua/bán nữa hoặc hết tiền/hết hàng để mua/bán. Lúc đó giá không thể tiếp tục xu hướng.
- Trường hợp 2: **Xuất hiện Tường chặn (Absorption Wall).** Bên mua vẫn rất đông, nhưng bỗng nhiên xuất hiện một bên bán cực kỳ lớn (hoặc ngược lại), đặt lệnh limit liên tục hoặc dùng thuật toán để hấp thụ toàn bộ lực đối lập. Giá đứng im vì bị "bức tường" này chặn lại.
- Hai hiện tượng này mang lại kết quả giống hệt nhau (giá không di chuyển được nữa), nhưng bản chất và hàm ý giao dịch hoàn toàn khác biệt. Footprint giúp ta phân biệt.

**(Gia sư mở rộng):**
- Đây là một trong những phân tích quan trọng bậc nhất của bài. "Cạn kiệt" cho thấy một phe đã kiệt sức, đây là tín hiệu đảo chiều tin cậy. "Tường chặn" cho thấy phe kia vẫn còn rất mạnh, chỉ là đang tạm thời bị phe đối lập dùng "sức" để chặn lại. Nếu nhầm lẫn giữa "cạn kiệt" (có thể vào lệnh đảo chiều) với "tường chặn" (bên kia vẫn còn rất khỏe, có thể phản công), bạn sẽ bị thua đau.

**Câu hỏi tự kiểm tra:**
- Hai nguyên nhân chính khiến giá dừng lại và đảo chiều là gì? Làm thế nào để phân biệt chúng trên biểu đồ Footprint?

**Key takeaway:** Phải luôn phân biệt: Giá dừng lại vì đối thủ đã KIỆT SỨC (cơ hội) hay chỉ đang bị ĐỐI THỦ DÙNG SỨC MẠNH chặn lại (nguy hiểm). Footprint giải mã điều này.

### 12. `[0:52:19]` Phân biệt Lệnh Chủ động (Market) và Lệnh Thụ động (Limit)

**Nội dung giáo viên giảng:**
- **Lệnh thụ động (Limit Order):** Người đặt lệnh muốn mua/bán ở một mức giá CỤ THỂ. Họ đặt lệnh và "nằm im chờ". Đây là những người kiên nhẫn. Tất cả lệnh nằm sẵn trên sổ lệnh (dư mua, dư bán) đều là lệnh limit.
- **Lệnh chủ động (Market Order):** Người đặt lệnh muốn giao dịch NGAY LẬP TỨC. Họ chấp nhận khớp với mức giá có sẵn tốt nhất trên thị trường. Đây là những người mất kiên nhẫn, nóng ruột. Chính họ làm thị trường di chuyển.
- Lưu ý: Tổ chức cũng dùng lệnh chủ động khi muốn "dồn" thị trường theo kế hoạch, không hẳn vì họ nóng ruột.

**(Gia sư mở rộng):**
- Bạn hãy tưởng tượng một khu chợ. Người bán rau để sẵn mớ rau với giá 10k, đó là họ đang đặt "lệnh bán Limit". Khách đi chợ thấy hợp lý, trả 10k mua luôn, đó là "lệnh Mua chủ động" của khách.
- Trên biểu đồ Footprint, khối lượng từ các lệnh chủ động sẽ nằm ở các mức giá. BÊN BÁN CHỦ ĐỘNG được ghi ở bên trái. BÊN MUA CHỦ ĐỘNG được ghi ở bên phải. Đây là quy ước cốt lõi để đọc Footprint.

**Câu hỏi tự kiểm tra:**
- Ai là người làm cho giá di chuyển, trader đặt lệnh Limit (thụ động) hay trader đặt lệnh Market (chủ động)?

**Key takeaway:** Phe chủ động là "động lực", phe thụ động là "lực cản". Footprint ghi lại chiến trường bằng cách hiển thị số lượng của hai phe này tại từng mức giá.

### 13. `[1:01:48]` Giải mã cấu trúc một thanh nến Footprint: Bên trái và Bên phải

**Nội dung giáo viên giảng:**
- Ở giữa là cây nến Nhật truyền thống.
- Bên trái cây nến: Biểu diễn khối lượng **Bán chủ động (Sell Market Orders)** tại mỗi mức giá.
- Bên phải cây nến: Biểu diễn khối lượng **Mua chủ động (Buy Market Orders)** tại mỗi mức giá.
- Màu sắc: Màu xanh hiển thị sự mất cân bằng nghiêng về bên mua, màu đỏ là mất cân bằng nghiêng về bên bán.
- Mỗi giao dịch chủ động luôn có một giao dịch thụ động đối ứng. Ví dụ bên trái có 1,433 lô bán chủ động, nghĩa là ở vùng giá đó cũng có 1,433 lô người mua thụ động đã đặt sẵn.

**(Gia sư mở rộng):**
- Đây là "bảng cửu chương" phải thuộc lòng khi đọc Footprint.
- `Bên Trái = Số tiền của phe gấu` đang tấn công (bán xuống).
- `Bên Phải = Số tiền của phe bò` đang tấn công (mua lên).
- Nếu bên phải liên tục có số to hơn bên trái, giá sẽ tăng. Việc hiển thị bằng màu sắc giúp chúng ta trong 1 giây có thể nhận ra ngay "trận địa" đang nghiêng về ai.

**Câu hỏi tự kiểm tra:**
- Trên biểu đồ Footprint, cột số liệu bên phải của cây nến đại diện cho lực lượng nào?

**Key takeaway:** Quy ước sống còn khi đọc Footprint: Nhìn sang Trái là thấy lực Bán chủ động, nhìn sang Phải là thấy lực Mua chủ động.

### 14. `[1:07:20]` Phân tích chuyên sâu: Phát hiện phân phối (Điểm yếu) ẩn trong nến tăng

**Nội dung giáo viên giảng:**
- Trong một cây nến xanh kéo dài lên đỉnh, ở vùng phía trên, lượng Mua chủ động (bên phải) rất dày đặc, nhưng giá không lên được nữa.
- Điều này cho thấy ở vùng giá cao đó có vô số người Bán thụ động (tổ chức) đã đặt sẵn lệnh ở đó. Họ kiên nhẫn "treo" hàng bán. Lực mua của đám đông đã bị họ hấp thụ toàn bộ.
- Kết luận: Cây nến xanh đẹp, nhưng đám đông mua bao nhiêu cũng bị tổ chức "xả" hết. Đây là điểm yếu chết người, dấu hiệu của phân phối, thường xuất hiện ở đỉnh.

**(Gia sư mở rộng):**
- Bẫy "bull trap" kinh điển được phơi bày hoàn toàn. Người giao dịch thiếu kinh nghiệm chỉ thấy một cây nến xanh dũng mãnh phá đỉnh và lao vào mua. Người dùng Footprint thấy rõ đằng sau cây nến xanh đó, ở mức giá cao nhất, những con cá mập đang ung dung đặt lệnh bán limit. Họ đang "phân phối" hàng cho đám đông đang hưng phấn.

**Câu hỏi tự kiểm tra:**
- Một cây nến xanh tăng mạnh lên đỉnh mới nhưng không thể đóng cửa cao hơn, và có khối lượng giao dịch khổng lồ tập trung ở phía trên của thân nến. Đây là tín hiệu gì?

**Key takeaway:** Sự thất bại trong việc duy trì đà tăng ở vùng giá cao, kèm khối lượng mua chủ động khổng lồ, là bằng chứng cho thấy bên Bán thụ động (tổ chức) đang hấp thụ. Đây là tín hiệu yếu, báo hiệu phân phối.

### 15. `[1:12:47]` Phân tích chuyên sâu: Phát hiện tích lũy (Sức mạnh) ẩn trong nến giảm

**Nội dung giáo viên giảng:**
- Ngược lại với phần trên. Trong một cây nến đỏ giảm mạnh, nhưng ở vùng giá thấp nhất, lượng Bán chủ động (bên trái) rất dày và lớn.
- Tuy nhiên, giá không giảm được nữa. Điều này chứng tỏ ở vùng giá thấp đó có một lực Mua thụ động rất mạnh của tổ chức (Đặt Buy Limit). Họ đã hấp thụ toàn bộ áp lực bán của đám đông hoảng loạn.
- Đây là dấu hiệu của sức mạnh tiềm ẩn. Thị trường có vẻ đang sập, nhưng bên trong tổ chức đang "gom hàng".

**(Gia sư mở rộng):**
- Đây chính là cơ chế tạo ra "Spring" (trong pha tích lũy) nhưng được phơi bày một cách chi tiết nhất. Cây nến râu dài phía dưới (pin bar) trong VSA chỉ cho ta biết giá bị đẩy xuống rồi bật lên, nhưng Footprint cho ta biết liệu cú bật lên đó có thực sự là do tổ chức mua vào không. Nếu ở đáy có khối lượng giao dịch khổng lồ từ Bán chủ động bị hấp thụ, thì đó chính là bằng chứng xác thực nhất của một cái Spring.

**Câu hỏi tự kiểm tra:**
- Một cây nến đỏ giảm mạnh xuống đáy mới nhưng không thể đóng cửa thấp hơn, và có khối lượng giao dịch khổng lồ tập trung ở phía dưới của thân nến. Đây là tín hiệu gì?

**Key takeaway:** Khi giá giảm mạnh và đạt khối lượng cực lớn ở vùng đáy nhưng không thể phá thủng, đó là lúc phe Mua thụ động (tổ chức) đang ra tay hấp thụ. Tín hiệu của Sức mạnh và Tích lũy.

### 16. `[1:15:10]` Ứng dụng thực hành: Quan sát trận địa mua/bán trên VN30 và Phái sinh

**Nội dung giáo viên giảng:**
- Phân tích 3-4 cây nến liên tiếp trên VN30F1M. Ở cây nến giảm, vùng trên mua bán rất ít (bị từ chối), nhưng vùng dưới mua bán lại dày đặc (lớp bắt đáy gia tăng mạnh).
- Mặc dù nến giảm, nhưng nếu lực bắt đáy dày đặc ở biên dưới, nến tiếp theo có khả năng là nến xanh hồi phục.
- Nhấn mạnh: Không lạm dụng để bắt đáy cổ phiếu cơ sở. Những tín hiệu này trong ngắn hạn rất tốt cho Phái sinh hoặc để Rebalance/Trading hạ giá vốn.

**(Gia sư mở rộng):**
- Giảng viên đưa ra một ứng dụng cực kỳ thực tế cho dân lướt sóng. Khi nhìn thấy ở biên dưới của một cây nến giảm có một "đám mây" giao dịch siêu dày (volume lớn bất thường) nhưng giá vẫn đứng ở đó mà không thủng sâu hơn, bạn biết có "tường Buy Limit" đang đỡ. Đây là điểm vào lệnh Rebalance cực kỳ chính xác, rủi ro thấp, lợi nhuận cao để hạ giá vốn cổ phiếu bạn đang nắm.

**Câu hỏi tự kiểm tra:**
- Tín hiệu Footprint nào cho thấy một nhịp giảm có thể sắp kết thúc và xuất hiện hồi kỹ thuật, thích hợp cho việc Trading ngắn hạn?

**Key takeaway:** Footprint là vũ khí tối thượng cho trading ngắn hạn và quản trị danh mục (rebalance). Nó cho phép bạn nhìn thấy nơi "tường" hỗ trợ/kháng cự đang được xây trong thời gian thực.

### 17. `[1:19:49]` Công cụ Delta: Đo lường chênh lệch sức mạnh Mua/Bán chủ động

**Nội dung giáo viên giảng:**
- Delta = Tổng khối lượng Mua chủ động - Tổng khối lượng Bán chủ động trong một cây nến.
- Delta xanh, dương lớn: Mua chủ động áp đảo Bán chủ động (phe bò mạnh).
- Delta đỏ, âm lớn: Bán chủ động áp đảo Mua chủ động (phe gấu mạnh).
- Delta nhỏ, gần bằng 0: Cân bằng. Hai bên đang giằng co, thị trường trong trạng thái "đi ngang".

**(Gia sư mở rộng):**
- Hãy coi Delta là "nhiệt kế" đo mức độ hưng phấn hoặc hoảng loạn của thị trường trong một cây nến. Một cây nến xanh với Delta dương siêu lớn cho thấy sự hưng phấn tột độ. Một cây nến đỏ với Delta âm lớn cho thấy sự hoảng loạn. Sự thay đổi của Delta qua các nến (từ âm sang dương, hoặc ngược lại) là tín hiệu cực kỳ quan trọng về sự thay đổi tâm lý.

**Câu hỏi tự kiểm tra:**
- Công thức tính Delta là gì và Delta âm lớn biểu thị điều gì?

**Key takeaway:** Delta là công cụ đơn giản nhất để đo "nhiệt" thị trường. Cần theo dõi sự biến đổi của Delta (lớn -> nhỏ -> đảo chiều) để phát hiện sự thay đổi trong tâm lý đám đông.

### 18. `[1:22:15]` Khái niệm COT (Commit of Trader): Điểm khối lượng giao dịch lớn nhất

**Nội dung giáo viên giảng:**
- COT là vệt màu vàng trên Footprint, thể hiện MỨC GIÁ có khối lượng giao dịch nhiều nhất trong cây nến đó.
- Vị trí của COT bên trong cây nến cực kỳ quan trọng. Nó có nhiều ý nghĩa khác nhau tùy vào vị trí (trên, dưới, giữa) và sắc thái của nến (xanh, đỏ).
- Ví dụ: COT nằm ở đáy một nến xanh cho thấy giao dịch chính xảy ra ở vùng giá thấp, đó là dấu hiệu của sức mạnh (mua được giá tốt). Ngược lại, COT nằm ở đỉnh một nến xanh cho thấy giao dịch chính xảy ra ở giá cao, có thể là điểm yếu.

**(Gia sư mở rộng):**
- COT giống như vị trí "đặt bản doanh" của cuộc chiến trong cây nến đó. Nếu bản doanh nằm ở vùng đất thấp và cuối ngày quân ta cắm cờ ở đỉnh đồi (nến xanh, giá đóng cửa cao), đó là một chiến thắng vẻ vang với cái giá rẻ. Nếu bản doanh nằm ở đỉnh đồi và cuối ngày cờ lại bị kéo xuống gần chân đồi (nến đỏ, đóng cửa thấp), đó là dấu hiệu của một trận đánh thất bại thảm hại.

**Câu hỏi tự kiểm tra:**
- COT của một cây nến đỏ nằm ở phía trên đỉnh nến (giá cao) có ý nghĩa gì?

**Key takeaway:** COT cho biết "mặt trận chính" của cây nến nằm ở đâu. Vị trí của nó so với giá đóng/mở cửa là một manh mối quan trọng.

### 19. `[1:26:54]` Thực hành: Phân tích COT và Delta để dự đoán đỉnh ngắn hạn

**Nội dung giáo viên giảng:**
- Phân tích Phái sinh ngày 2/7 và 6/7. Phiên 6/7 có COT nằm ở vùng cao của nến, nhưng sau đó nến đóng cửa thấp, tạo thành nến đỏ.
- Đồng thời, lực Bán chủ động (bên trái) áp đảo Mua chủ động (Delta chuyển từ dương mạnh sang âm).
- Đây là tín hiệu cho thấy ở vùng giá cao đó có một lực bán thụ động (tổ chức) rất mạnh đã hấp thụ toàn bộ lực mua chủ động và đẩy giá xuống. Kết hợp nhiều cây nến có đặc điểm này ở vùng đỉnh, cho thấy khả năng thị trường tạo đỉnh và điều chỉnh là rất cao.

**(Gia sư mở rộng):**
- Bài giảng đang dạy chúng ta cách đọc "câu chuyện" của một chuỗi nến liên tiếp. Không chỉ nhìn 1 nến, chúng ta nhìn một cụm nến. Câu chuyện ở đây là: "Ngày 6/7, phe Bò tấn công mãnh liệt lên vùng giá cao, nhưng tổ chức đã phục kích sẵn ở đó và đánh trả quyết liệt. Đến cuối ngày, phe Bò thua trận, giá đóng cửa ở mức thấp. Những ngày sau đó, phe Bò tiếp tục yếu thế." Đây là cách hình thành một cái đỉnh dưới góc nhìn Order Flow.

**Câu hỏi tự kiểm tra:**
- Sự kết hợp giữa COT nằm ở vùng cao, Delta chuyển âm và giá đóng cửa thấp trên cùng một cây nến là tín hiệu gì?

**Key takeaway:** Đọc câu chuyện của một chuỗi nến: Nếu COT nằm ở vùng cao, Delta yếu đi và giá bị đẩy xuống, đó là câu chuyện về sự thất bại của phe Mua và sự trỗi dậy của phe Bán ở vùng kháng cự.

### 20. `[1:32:07]` Hiện tượng Mất cân bằng xếp chồng (Stacked Imbalance): Nguyên lý hình thành và ứng dụng

**Nội dung giáo viên giảng:**
- Mất cân bằng xếp chồng là khi 3 mức giá liên tiếp trở lên bị mất cân bằng (chỉ toàn màu đỏ hoặc xanh), cho thấy giá lao đi rất nhanh, không có giao dịch đối ứng tại các mức giá đó.
- Nguyên lý: Những người muốn giao dịch ở vùng đó đã không kịp khớp lệnh vì giá chạy quá nhanh qua đó.
- Khi giá quay trở lại đúng vùng mất cân bằng này, những người "lỡ tàu" đó sẽ nhảy vào để thực hiện giao dịch dang dở của họ. Chính họ trở thành lực cản (hỗ trợ hoặc kháng cự).
- Ứng dụng: Có thể dùng các vùng này để đặt lệnh chờ (Limit order) khi giá hồi về.

**(Gia sư mở rộng):**
- Hãy coi Stacked Imbalance như một vết nứt trên đường ray. Đoàn tàu (giá) đã chạy qua đó nhanh đến nỗi không kịp đặt tà vẹt (thanh khoản). Khi đoàn tàu sau đi qua (giá hồi về), đó là lúc những người công nhân (trader bị lỡ) sẽ nhảy vào lấp vết nứt đó. Chúng ta không thể biết chính xác họ sẽ mua hay bán, nhưng biết rằng ở đó sẽ có một cuộc chiến. Tuy nhiên, với các ví dụ trong bài, hướng đi sau khi lấp vết nứt thường tiếp tục xu hướng ban đầu.

**Câu hỏi tự kiểm tra:**
- Tại sao các vùng Stacked Imbalance thường đóng vai trò là hỗ trợ hoặc kháng cự trong tương lai?

**Key takeaway:** Stacked Imbalance là bằng chứng của một cú "quét thanh khoản" siêu tốc. Vùng giá này có xác suất cao sẽ được quay lại test và đóng vai trò như nam châm hoặc hỗ trợ/kháng cự.

### 21. `[1:37:13]` Chiến lược "Săn" Trader mắc kẹt (Trapped Traders)

**Nội dung giáo viên giảng:**
- Trader bị mắc kẹt là những người mua ở đỉnh (FOMO) hoặc bán ở đáy (hoảng loạn) và sau đó xu hướng đảo ngược khiến họ thua lỗ.
- Tâm lý: Khi giá quay về điểm hòa vốn của họ, họ sẽ vội vã thoát lệnh (bán ra nếu đang mua sai, hoặc mua vào nếu đang bán sai). Chính hành động này trở thành "nhiên liệu" đẩy giá đi xa hơn nữa theo hướng ngược lại.
- Ứng dụng trong phái sinh: Khi thị trường phá qua ngưỡng hỗ trợ, những người mua trước đó bị mắc kẹt sẽ hoảng loạn bán cắt lỗ (Market Sell), tạo cơ hội Short rất tốt.

**(Gia sư mở rộng):**
- Đây là một ứng dụng của "stop hunt" nhưng diễn giải cực kỳ tường minh. Bạn không chỉ đoán là có stop loss ở đâu đó, bạn NHÌN THẤY khối lượng giao dịch khổng lồ nơi họ bị kẹt. Bạn biết rằng khi giá quay trở lại đó, họ sẽ không phải là những nhà đầu tư bình tĩnh, mà là những con nợ sắp được xóa nợ. Họ sẽ bán/mua bằng mọi giá. Đây là lúc tận dụng tâm lý đám đông một cách hiệu quả nhất.

**Câu hỏi tự kiểm tra:**
- Điều gì sẽ xảy ra khi giá quay trở lại vùng mà rất nhiều trader đang bị mắc kẹt (thua lỗ)?

**Key takeaway:** Trader bị mắc kẹt không phải là đối thủ, họ là "nhiên liệu". Hành động cắt lỗ của họ sẽ là động lực chính để đẩy giá đi xa hơn.

### 22. `[1:44:24]` Khái niệm Vùng Hấp thụ (Absorption Zone)

**Nội dung giáo viên giảng:**
- Vùng hấp thụ thường có biểu hiện: COT nằm ở giữa nến, volume lớn tập trung ở vùng giữa và nhỏ dần về 2 đầu, có biên dạng giống chữ "D" trên Volume Profile.
- Trong vùng này, Delta thường thấp, dao động quanh mức 0, thể hiện sự cân bằng giữa hai lực lượng.
- Bản chất: Một bên lớn (thường là tổ chức) đang hấp thụ toàn bộ lực của bên kia.
- Khó xác định ngay ai hấp thụ ai khi nó đang diễn ra. Cần quan sát các tín hiệu ở rìa (Spring/Upthrust) và biểu hiện cạn kiệt một bên để đưa ra kết luận.

**(Gia sư mở rộng):**
- Vùng Hấp thụ giống như hai đô vật đang "ghì" nhau ở giữa sàn đấu. Nhìn sức hai bên có vẻ ngang bằng (Delta ~ 0). Nhưng nếu bạn quan sát chân của một đô vật bắt đầu run (cạn volume ở một bên), bạn biết đô vật đó sắp thua. Sự cạn kiệt ở rìa (ví dụ ở đáy của vùng hấp thụ, không còn thấy người bán nữa) chính là tín hiệu cho biết ai đang là người hấp thụ và sắp chiến thắng.

**Câu hỏi tự kiểm tra:**
- Đặc điểm nhận dạng của một vùng Hấp thụ trên biểu đồ Footprint là gì?

**Key takeaway:** Vùng Hấp thụ là nơi "chiến tranh" ở cấp độ cao nhất. Chưa thể biết ai thắng khi trận chiến đang diễn ra. Chỉ khi có dấu hiệu một bên "cạn đạn" ở vùng biên, ta mới có thể kết luận bên nào đã thắng.

### 23. `[1:50:30]` Case Study 1: Phân tích Chi tiết Điểm mua cổ phiếu Vinamilk

**Nội dung giáo viên giảng:**
- Phân tích Vinamilk trong giai đoạn đi ngang ở đáy trước khi bật tăng mạnh.
- Bằng chứng: Ở đáy của nhịp giảm, COT nằm sát đáy. Ở mức giá thấp nhất, có khối lượng Bán chủ động rất lớn (bên trái có số), nhưng bên Mua chủ động bằng 0. Điều này chứng minh ở đó chính là "tường Buy Limit cuối cùng" của tổ chức.
- Tiếp theo, quan sát thấy lượng Bán chủ động càng ngày càng teo tóp ở những cây nến sau ở vùng giá thấp đó (cạn cung), trong khi giá thì nhích dần lên và Mua chủ động bắt đầu áp đảo ở vùng trên (delta xanh). Đây là quá trình "Cạn cung" kinh điển, báo hiệu sự đảo chiều.

**(Gia sư mở rộng):**
- Đoạn phân tích số "0" là một "tuyệt kỹ" của Footprint. Trong giao dịch, số 0 không có nghĩa là không có gì xảy ra. Nó có nghĩa là giá đã chạm vào một "bức tường tuyệt đối". Trong ví dụ này, có người bán mạnh xuống, nhưng không một ai dám mua lên. Điều này có nghĩa là mọi nỗ lực mua vào đều đã được đặt ở trên đó. Đây là giới hạn cuối cùng của bên bán. Khi bạn thấy số 0 bên mua chủ động ở đáy trong khi bên kia vẫn đang bán, đó chính là đáy tuyệt đối.

**Câu hỏi tự kiểm tra:**
- Hiện tượng "số 0" bên Mua chủ động xuất hiện ở đáy của một nhịp giảm có ý nghĩa then chốt gì?

**Key takeaway:** Sự kết hợp của số "0" ở bên Mua chủ động và khối lượng Bán lớn là xác nhận mạnh mẽ nhất cho sự tồn tại của một bức tường Buy Limit của tổ chức. Khi lực Bán này cạn dần, đó chính là Spring.

### 24. `[1:58:33]` Case Study 2: Phân tích thất bại Hòa Phát – Tầm quan trọng của Tích lũy

**Nội dung giáo viên giảng:**
- Phân tích cổ phiếu Hòa Phát khi xuất hiện tín hiệu hấp thụ ở đáy (Delta âm lớn đột biến, có người mua vào).
- Tuy nhiên, sau đó giá vẫn tiếp tục giảm.
- Nguyên nhân: Thiếu một VÙNG TÍCH LŨY THỰC SỰ. Tất cả lượng mua vào chỉ diễn ra trong 2-3 cây nến, là chưa đủ để hấp thụ toàn bộ lực bán. Hành vi mua này chỉ là "bắt dao rơi" chứ không phải là sự tham gia của dòng tiền lớn có tổ chức.

**(Gia sư mở rộng):**
- Đây là bài học đắt giá về việc "đọc context" đã được nhấn mạnh ở mục 9. Một tín hiệu mua đẹp trên Footprint là chưa đủ. Nó phải nằm trong một vùng tích lũy được xác nhận bởi Wyckoff và Volume Profile. Những người mua ở đây rất có thể chính là "trader bị mắc kẹt" trong tương lai, và họ sẽ là người bán tháo khi giá phá đáy. Nếu không có góc nhìn vĩ mô, Footprint chỉ là công cụ giúp bạn "chết chính xác hơn".

**Câu hỏi tự kiểm tra:**
- Một tín hiệu hấp thụ mạnh mẽ trên Footprint nhưng xuất hiện đơn độc giữa một xu hướng giảm mạnh, không có vùng tích lũy đi kèm, thì có đáng tin cậy không?

**Key takeaway:** KHÔNG BAO GIỜ dùng Footprint một cách đơn độc. Tín hiệu Footprint chỉ thực sự có giá trị khi nó phù hợp với bối cảnh của một vùng tích lũy/phân phối được xác nhận bởi các công cụ vĩ mô hơn (Volume Profile, Wyckoff).

### 25. `[2:02:34]` Phân biệt "Giá bị Từ chối" (Cạn cầu) và "Bị Tường Sell Limit chặn"

**Nội dung giáo viên giảng:**
- **Giá bị Từ chối:** Ở vùng giá cao, khối lượng giao dịch rất ít (đặc biệt bên Mua chủ động nhỏ). Delta chuyển từ dương lớn thành bằng 0 hoặc âm nhỏ. Điều này chứng tỏ lực mua đã kiệt sức. Hàm ý: Có thể vào lệnh bán và ít có khả năng giá quay lại mạnh.
- **Bị Tường chặn:** Trái lại, ở vùng giá cao, khối lượng Mua chủ động vẫn rất LỚN, giá bị đẩy lui do bị Bán thụ động lớn hấp thụ. Hàm ý: Giá có thể giảm tạm thời, nhưng rất có thể sẽ có một cú phản công lên test lại một lần nữa. Nếu cú test lại đó thất bại (trở thành Cạn cầu) thì mới thực sự là đỉnh.

**(Gia sư mở rộng):**
- Đây là đỉnh cao của tư duy Order Flow. Hai hiện tượng cùng cho ra một cây nến rút đỉnh, nhưng hệ quả giao dịch hoàn toàn khác nhau.
- Trường hợp 1 (Cạn cầu): Bạn có thể yên tâm Short ngay vì đối thủ đã hết xăng.
- Trường hợp 2 (Tường chặn): Bạn phải cực kỳ cẩn trọng khi Short, vì đối thủ (phe Bò) vẫn còn rất đông và đang "chờ thời". Họ sẽ sớm tổ chức phản công. Cách giao dịch đúng là chờ cú phản công đó lên, và chỉ khi cú phản công thất bại (không thể vượt tường, biến thành Cạn cầu) thì mới Short.

**Câu hỏi tự kiểm tra:**
- Hành động giao dịch nào là phù hợp nhất khi bạn thấy giá rút đỉnh, nhưng nhìn vào Footprint thấy bên Mua chủ động vẫn còn đang rất mạnh (Tường chặn)?

**Key takeaway:** Khi thấy giá đảo chiều, hãy nhìn vào volume tại điểm đảo chiều. Volume lớn = Tường chặn (chờ phản công). Volume nhỏ = Cạn kiệt (tín hiệu đảo chiều thật).

### 26. `[2:05:07]` Case Study 3: Phân tích Điểm mua và Thoát lệnh cổ phiếu STB

**Nội dung giáo viên giảng:**
- Tổng kết quy trình 4 bước tìm điểm mua bằng Footprint:
    1.  **Tín hiệu đầu tiên:** Xuất hiện lực Mua/Bán chủ động LỚN ở vùng giá thấp/cao.
    2.  **Tín hiệu thứ hai:** Lực đối lập suy giảm (cạn cung/cầu). Ví dụ, lực bán ở đáy bắt đầu cạn kiệt.
    3.  **Tín hiệu thứ ba:** Phe mua/bán mạnh lên, tạo ra các vùng mất cân bằng xếp chồng để đẩy giá đi xa.
    4.  **Điểm vào lệnh:** Chờ giá quay lại test các vùng mất cân bằng đó, kết hợp với tín hiệu cạn cung (khối lượng rất nhỏ) để vào lệnh.
- Cần kết hợp với phân tích Wyckoff để xem đây là cú hồi trong xu hướng lớn hay chỉ là một nhịp ngắn.

**(Gia sư mở rộng):**
- Đây là một "checklist" hoàn chỉnh để bắt đáy/bắt đỉnh bằng Footprint. Nó không còn là cảm tính mà là một quy trình máy móc. Tuy nhiên, giảng viên vẫn lưu ý về context của STB (đang ở vùng đỉnh, cần cảnh giác). Ngay cả khi tín hiệu mua quá đẹp, nếu bối cảnh vĩ mô là đỉnh, chúng ta vẫn phải giao dịch với tư duy "ăn ngắn", chốt lời nhanh khi có dấu hiệu bất lợi (tường Sell limit xuất hiện). Đây là tư duy quản lý giao dịch theo bối cảnh.

**Câu hỏi tự kiểm tra:**
- Hãy liệt kê 4 bước của quy trình xác nhận điểm vào lệnh đảo chiều bằng công cụ Footprint.

**Key takeaway:** Quy trình đảo chiều chuẩn bằng Footprint: (1) Dấu hiệu Dòng tiền lớn; (2) Phe đối lập cạn kiệt; (3) Xuất hiện mất cân bằng xếp chồng; (4) Giá hồi về test vùng mất cân bằng với khối lượng cạn.

### 27. `[2:15:00]` Hướng dẫn về công cụ: Website VNOrderFlow và Ninja Trader

**Nội dung giáo viên giảng:**
- Công cụ demo trong khóa học là website `VNOrderFlow` do chính giảng viên và nhóm trong quỹ phát triển nội bộ. Hiện tại giới hạn truy cập.
- Hứa sẽ xin phép để chia sẻ quyền truy cập miễn phí cho học viên trong thời gian học.
- Ngoài ra có thể dùng nền tảng **Ninja Trader** (phần mềm nước ngoài) kèm các add-on để xem Footprint, tuy nhiên việc setup hơi phức tạp. Một số công ty chứng khoán Việt Nam cũng bắt đầu tích hợp dần dần.

**(Gia sư mở rộng):**
- Việc tiếp cận dữ liệu luôn là rào cản với Footprint. Điều quan trọng là hiểu bản chất của dữ liệu và cách đọc nó, chứ không phải phụ thuộc vào một nền tảng cụ thể. Một khi đã có kiến thức nền tảng vững chắc, bạn có thể đọc Footprint trên bất kỳ nền tảng nào, từ website Việt Nam cho đến các phần mềm chuyên nghiệp như Ninja Trader, MotiveWave... Hãy coi đây là cơ hội để làm quen với một công cụ có thể sẽ trở nên phổ biến trong tương lai.

**Câu hỏi tự kiểm tra:**
*(Không có câu hỏi kiểm tra nội dung cho phần này)*

**Key takeaway:** Công cụ có thể thay đổi theo thời gian và nền tảng, nhưng nguyên lý đọc Footprint là bền vững. Hãy tập trung vào nguyên lý.

---

## TỔNG KẾT BÀI HỌC
- Biểu đồ Truyền thống (Nến Nhật) bộc lộ hạn chế trong việc che giấu hành động thực sự của các "tay to" bên trong mỗi cây nến.
- Biểu đồ Footprint là công cụ đọc "dấu chân người khổng lồ", phân tích lực mua và bán chủ động tại từng mức giá.
- Quy ước cốt lõi cần nhớ: Bên trái (Bán chủ động), Bên phải (Mua chủ động). Sự tương quan giữa chúng tạo ra Delta, COT và các vùng Mất cân bằng.
- Cần phân biệt rạch ròi hai hiện tượng: Cạn kiệt (đối thủ yếu hẳn) và Tường chặn (đối thủ dùng sức mạnh chặn lại). Quyết định giao dịch của chúng ta phụ thuộc hoàn toàn vào sự phân biệt này.
- Quy trình phân tích đảo chiều gồm 4 bước: Xuất hiện dòng tiền lớn -> Đối thủ cạn kiệt -> Giá phá vỡ với mất cân bằng -> Hồi về test lại vùng mất cân bằng với volume nhỏ.
- Nguyên tắc sống còn: Footprint là công cụ phân tích VI MÔ. Nó chỉ phát huy sức mạnh tối đa khi được đặt trong bối cảnh VĨ MÔ của Volume Profile và Wyckoff. Tuyệt đối không dùng Footprint độc lập để "bắt dao rơi".

## THUẬT NGỮ
- **Footprint:** Biểu đồ dấu chân, hiển thị khối lượng mua/bán chủ động tại từng mức giá trong một cây nến.
- **Limit Order:** Lệnh giới hạn, lệnh thụ động. Đặt mua/bán tại một mức giá cố định và chờ khớp.
- **Market Order:** Lệnh thị trường, lệnh chủ động. Mua/bán ngay lập tức với mức giá tốt nhất hiện có.
- **Delta:** Chênh lệch giữa tổng khối lượng Mua chủ động và Bán chủ động trong một cây nến.
- **COT (Commit of Trader):** Mức giá có tổng khối lượng giao dịch lớn nhất trong một cây nến, được đánh dấu bằng vệt vàng.
- **Absorption:** Hấp thụ. Hiện tượng một bên (thường là tổ chức) sử dụng lệnh Limit để hấp thụ toàn bộ lực đối lập, khiến giá không di chuyển được.
- **Stacked Imbalance:** Mất cân bằng xếp chồng. Chuỗi 3 mức giá liên tiếp trở lên bị mất cân bằng nghiêm trọng về một phía.
- **Trapped Traders:** Trader bị mắc kẹt. Những người vào sai vị thế (mua đỉnh, bán đáy) và bị thua lỗ, tạo ra áp lực mua/bán ngược lại khi giá quay về điểm hòa vốn của họ.
- **"Kill":** Thuật ngữ chỉ việc một cây nến "giết chết" (phá vỡ hoàn toàn đỉnh/đáy) của cây nến đối lập trước đó.

## BÀI TẬP / VIỆC CẦN LÀM
- Thực hành sử dụng công cụ `VNOrderFlow` để xem biểu đồ Footprint khi được cấp quyền truy cập.

## TÀI LIỆU THAM KHẢO
- Giảng viên gợi ý nền tảng **Ninja Trader** (phần mềm nước ngoài) như một giải pháp thay thế để xem biểu đồ Footprint cho các thị trường quốc tế (Forex, Vàng).
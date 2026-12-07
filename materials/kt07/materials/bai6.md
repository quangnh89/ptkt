## Thông tin chung
- Tên bài học: Chiến lược Hấp thụ và Thiết kế Điểm Khai hỏa (Bài 6)
- Giảng viên: Thầy Đức
- Tổng thời lượng: ~2:47:54. Ngày học: 24/07/2026.
- Mục tiêu bài học: Tích hợp các công cụ Volume Profile, Delta, Footprint vào khung phân tích Wyckoff để xác định vùng giá vốn của tổ chức, phát hiện hấp thụ, và thiết kế điểm vào lệnh (entry) an toàn, có xác suất thắng cao.
- Tóm tắt nội dung: Quang Ngyễn
---

## PHẦN 1 – MỤC LỤC THEO THỜI GIAN

1. `[0:00:00]` Giới thiệu & điều chỉnh lịch học
2. `[0:02:25]` Hướng dẫn đăng ký & sử dụng website VN Order Flow
   - `[0:02:25]` Đăng ký tài khoản
   - `[0:05:02]` Giới thiệu các chức năng chính
   - `[0:14:19]` Tính năng Scan nến & Cảnh báo sai lầm
3. `[0:18:20]` Giới thiệu biểu đồ Delta và ứng dụng dự báo
4. `[0:22:45]` Tổng quan chiến lược: Từ phân tích vĩ mô đến điểm khai hỏa
5. `[0:26:19]` Composite Profile: Xác định vùng giá vốn của tổ chức
   - `[0:31:26]` Chọn điểm neo (Anchor) cho Composite Profile
   - `[0:43:11]` Phân tích các vùng quan trọng trên Composite Profile
   - `[0:46:01]` Case Study: Phân tích Bia Sài Gòn (SAB) trên khung lớn
   - `[0:52:55]` Bài học: Hạn chế "bắt dao rơi"
6. `[0:57:48]` Phân tích chi tiết hành vi giá trong vùng tích lũy (SAB)
   - `[1:00:00]` Phân tích SAB trong vùng tích lũy nhỏ
7. `[1:08:58]` Tại sao Breakout thất bại? Vai trò của vùng thanh khoản thấp
   - `[1:10:40]` Cách đặt Stoploss an toàn
8. `[1:11:29]` Sai lầm thường gặp khi áp dụng Wyckoff: Bỏ qua xác nhận của dòng tiền
   - `[1:14:05]` Tại sao phải nhìn thấy dấu chân dòng tiền
9. `[1:16:54]` Sự dịch chuyển vùng giá trị (Migration of Value Area & POC)
   - `[1:26:58]` Theo dõi DPOC trên khung nhỏ (15 phút)
10. `[1:29:01]` Ứng dụng dịch chuyển vùng giá trị để phát hiện bẫy (Bull/Bear Trap)
11. `[1:31:13]` Các lỗi thường gặp: Vẽ trendline cảm tính và giao dịch không khối lượng
12. `[1:39:06]` Tư duy "bắt đáy" an toàn: Trading để hạ giá vốn
    - `[1:45:37]` Case Study: Phân tích tổng hợp Vinamilk (VNM)
    - `[2:03:13]` Phân tích nhanh SSI, SAB
13. `[2:14:38]` Cumulative Delta (Delta tích lũy) là gì?
    - `[2:16:01]` Cách 1: Quan sát Delta từng nến (Bar Delta) và phân kỳ
    - `[2:19:02]` Cách 2: Quan sát Cumulative Delta trên khung tuần
    - `[2:26:08]` Radar phát hiện hấp thụ: Phân kỳ Delta
14. `[2:26:52]` Quy trình 3 bước vào lệnh an toàn
15. `[2:30:04]` Cảnh báo: Không dùng phân kỳ Delta ở vùng giá cao
16. `[2:31:31]` Tổng kết framework giao dịch
17. `[2:33:57]` Hỏi đáp cuối buổi (SAB, DGC, SHB)

---

## PHẦN 2 – GIA SƯ GIẢI THÍCH CHUYÊN SÂU

### `[0:00:00]` Giới thiệu & điều chỉnh lịch học

**Nội dung giáo viên giảng:**
- Bài 6 và 7 sẽ được điều chỉnh nội dung. Bài 6 sẽ gộp thêm chủ đề về rebalance và trading hạ giá vốn, và giới thiệu sơ bộ về Order Flow (bao gồm Volume Profile và Footprint).
- Bài 7 sẽ đi sâu vào rebalancing và phân tích đa phiên.

**(Gia sư mở rộng):**
- Đây là thông báo thay đổi kế hoạch, bạn chỉ cần nắm là giáo trình có sự linh hoạt để tập trung vào các chủ đề mà học viên quan tâm và thấy thiết thực hơn.

### `[0:02:25]` Hướng dẫn đăng ký & sử dụng website VN Order Flow

**Nội dung giáo viên giảng:**
- Hướng dẫn học viên gửi email để nhận tài khoản dùng thử trang web VN Order Flow.
- Trang web cung cấp biểu đồ Footprint, chứa rất nhiều thông tin chi tiết bên trong mỗi nến (khối lượng tại từng mức giá), khác biệt hoàn toàn so với biểu đồ nến thông thường chỉ có 5 thông tin (O, H, L, C, V).
- Do lượng thông tin cần xử lý khổng lồ (gấp hàng chục ngàn lần biểu đồ thường), website chỉ giới hạn theo dõi khoảng 68 mã để đảm bảo tốc độ.
- Hướng dẫn các thao tác cơ bản: chọn mã, khung thời gian, số lượng nến hiển thị, phóng to/thu nhỏ bằng con lăn chuột, chọn ngày xem cụ thể.
- **Tính năng Scan nến**: Quét các nến bất thường (volume đột biến, mẫu hình VSA) trên toàn bộ danh sách mã. Giảng viên nhấn mạnh đây là công cụ để tìm tín hiệu *sau cùng*, khi bối cảnh vĩ mô (Volume Profile, Wyckoff) đã được xác nhận, tuyệt đối không dùng để tìm tín hiệu đánh ngắn hạn một cách cô lập.

**(Gia sư mở rộng):**
- Hãy hiểu nôm na: biểu đồ nến thường chỉ cho bạn biết "cuộc chiến" trong ngày kết thúc ra sao. Biểu đồ Footprint cho bạn xem trực tiếp "diễn biến cuộc chiến" đó từng chút một – có bao nhiêu lệnh mua, bán được đặt tại mỗi mức giá. Đây là vũ khí tối thượng để đọc vị ý đồ của "cá mập".
- Lời cảnh báo của thầy Đức cực kỳ quan trọng: Đừng bao giờ dùng tính năng Scan như một công cụ "bắn tỉa" đơn độc. Nó giống như một cái radar cảnh báo, nhưng bạn chỉ được "khai hỏa" khi đã có đầy đủ thông tin tình báo từ "bản đồ chiến dịch" (Wyckoff, Volume Profile).

### `[0:18:20]` Giới thiệu biểu đồ Delta và ứng dụng dự báo

**Nội dung giáo viên giảng:**
- Giới thiệu chỉ báo Delta hiển thị trên biểu đồ Footprint, là chênh lệch ròng giữa khối lượng mua chủ động và bán chủ động trong mỗi nến.
- Delta giúp nhìn thấy "ẩn số" bên trong nến: một cây nến nhìn có vẻ cân bằng nhưng thực chất lực bán chủ động đang rất mạnh, hoặc ngược lại.
- Delta có khả năng dự báo xu hướng tốt hơn, dài hơn so với việc chỉ nhìn vào thân nến.

**(Gia sư mở rộng):**
- Hãy tưởng tượng một trận đấu bóng đá. Tỉ số cuối cùng (giá đóng cửa) là 0-0. Nhìn vào tỉ số, bạn nghĩ hai đội ngang sức. Nhưng nếu xem suốt trận (Footprint), bạn thấy đội A liên tục dồn ép, sút bóng (mua chủ động), còn đội B chỉ co cụm phòng ngự (bán thụ động), thì bạn sẽ có cái nhìn khác. Một nến Doji với Delta âm lớn, lực bán chủ động đang áp đảo, báo hiệu khả năng giảm giá cao hơn.
- Việc Delta dự báo dài hơn có nghĩa là nó ít bị "rung lắc" và cho tín hiệu ổn định hơn là chỉ nhìn mỗi cây nến.

### `[0:22:45]` Tổng quan chiến lược: Từ phân tích vĩ mô đến điểm khai hỏa

**Nội dung giáo viên giảng:**
- Mục tiêu buổi học: ghép nối góc nhìn vĩ mô (Volume Profile, Wyckoff) và vi mô (Footprint, Delta) thành một chiến lược giao dịch hoàn chỉnh.
- Triết lý: Chúng ta sẽ không còn "đoán mò" ý đồ của "tay to", mà phải "đọc" được chính xác hành động của họ thông qua dữ liệu.
- Ba bước chính:
    1.  Dùng Composite Profile để xác định giá vốn của tổ chức.
    2.  Dùng Cumulative Delta để phân tích áp lực mua/bán, xác nhận điểm đảo chiều.
    3.  Hoàn thiện setup để tìm điểm Entry an toàn.

**(Gia sư mở rộng):**
- Đây là tuyên ngôn của cả bài học. Hãy nhớ câu thần chú: **Không Đoán Mò - Phải Nhìn Thấy**. Chúng ta không mua chỉ vì "giá về vùng hỗ trợ" theo cảm tính. Chúng ta mua khi "thấy" tiền của tổ chức đang chảy vào thị trường.
- Việc bắt dao rơi (mua khi giá đang lao dốc vì nghĩ nó rẻ) là con đường ngắn nhất dẫn đến cháy tài khoản trong một xu hướng giảm thực sự. Lợi nhuận kiếm được lúc thị trường tốt có thể bị thổi bay chỉ sau vài lần bắt đáy sai.

### `[0:26:19]` Composite Profile: Xác định vùng giá vốn của tổ chức

**Nội dung giáo viên giảng:**
- **Composite Profile** là Volume Profile của một vùng giá lớn, trải dài nhiều tháng, thậm chí nhiều năm. Nó cho thấy bức tranh tích lũy thực sự của dòng tiền lớn, giúp ta xác định giá vốn của tổ chức.
- **Phân biệt**: Composite Profile khác với Session Profile (profile của một phiên), vốn chứa nhiều nhiễu và chỉ dùng cho giao dịch ngắn hạn. Ta nên tránh "sóng nhỏ" để nhìn "dòng chảy ngầm" bên dưới.
- **Chọn điểm neo (Anchor)**: Rất quan trọng để xác định điểm bắt đầu kéo profile. Các cách phổ biến:
    - Đầu năm tài chính hoặc đầu quý.
    - Một sự kiện vĩ mô lớn (ví dụ: chính sách thuế quan của ông Trump).
    - Đỉnh/đáy của một cơn hoảng loạn (Selling Climax).
    - Điểm bắt đầu một vùng đi ngang sau một xu hướng giảm.
- Sau khi kéo được Composite Profile, cần xác định rõ: **High Volume Node** (vùng tích lũy chính), **Point of Control (POC)** (mức giá vốn trung bình lớn nhất), **Low Volume Node** (vùng thanh khoản mỏng).

**(Gia sư mở rộng):**
- Hãy hình dung bạn đang điều tra một vụ án. Session Profile là lời khai của một nhân chứng trong một ngày - có thể nhiễu, cảm tính. Composite Profile là toàn bộ hồ sơ theo dõi nghi phạm trong nhiều tháng - nó vẽ ra một quy luật hành vi rõ ràng.
- **Điểm neo (Anchor) siêu quan trọng**. Đó là mốc thời gian bạn tin rằng "cá mập" bắt đầu chiến dịch gom hàng mới. Chọn sai điểm neo giống như bạn cầm một tấm bản đồ sai, mọi phân tích sau đó đều vô nghĩa. Hãy tìm những "cú sốc" lớn trên thị trường, đó thường là lúc cuộc chơi mới bắt đầu.

### `[0:46:01]` Case Study: Phân tích Bia Sài Gòn (SAB) trên khung lớn

**Nội dung giáo viên giảng:**
- Phân tích SAB trên khung tuần: Sau nhịp giảm mạnh, xuất hiện một vùng đi ngang với khối lượng tăng đột biến (spike), cho thấy đây là vùng tích lũy thực sự của tổ chức.
- Trên Volume Profile, vùng này hiện ra như một **High Volume Node** rất rõ. Trên và dưới vùng này, khối lượng rất mỏng (Low Volume Node).
- POC liên tục đi xuống trong giai đoạn này và hiện đang đi ngang, xác nhận vùng giá vốn của tổ chức.
- Bài học: Không "bắt dao rơi" (mua khi giá đang lao dốc), vì sau những cú giảm mạnh (dù có khối lượng lớn) vẫn còn rất nhiều kịch bản phức tạp. Nên chờ vùng tái tích lũy và breakout để giao dịch an toàn hơn.

**(Gia sư mở rộng):**
- Quan sát biểu đồ SAB là một ví dụ kinh điển. Bạn thấy giá tăng vọt lên rồi lại giảm sâu. Câu hỏi là: "Cá mập" mua ở đâu? Volume Profile trả lời: Họ mua ở vùng giá vàng, nơi có High Volume Node. Còn những cú giảm sốc về Low Volume Node chỉ là màn "rũ bỏ" những người yếu tim.
- Tại sao không nên bắt dao rơi? Vì bạn không biết con dao đó sẽ rơi đến đâu. Một cây nến có volume lớn khi giảm chỉ là một *dấu hiệu*. Nó có thể là điểm cuối, nhưng thường thì nó chỉ là điểm dừng tạm thời (stopping volume). Sau đó, thị trường cần thời gian để tái tích lũy (giai đoạn đi ngang). Mua vào giai đoạn này khi chưa có tín hiệu gì khác, bạn sẽ phải chịu đựng sự nhàm chán và rủi ro nó tiếp tục giảm sâu hơn.

### `[0:57:48]` Phân tích chi tiết hành vi giá trong vùng tích lũy (SAB)

**Nội dung giáo viên giảng:**
- Phân tích các nỗ lực bứt phá thất bại (Upthrust) của SAB trong vùng tích lũy. Giá vượt đỉnh cũ nhưng nhanh chóng bị bán mạnh trở lại. Đây là biểu hiện tổ chức chưa tích lũy đủ hàng và muốn "dìm giá" để mua thêm ở vùng thấp.
- Phân tích NAB trên khung nhỏ hơn: Xuất hiện **Stopping Volume** (nến giảm mạnh với volume lớn, sau đó được mua lại), **Spring** và **Test** với khối lượng cạn kiệt. Đây là các pha kiểm định của tổ chức để xác nhận lượng cung đã cạn, sẵn sàng cho một đợt tăng giá.
- Phân tích Footprint: Trong những cú Test, khối lượng giao dịch ở vùng giá thấp cực kỳ mỏng (cạn cung), xác nhận không còn ai bán hoảng loạn. POC của các nến cũng dịch chuyển từ đáy lên dần, cho thấy lực cầu đang tích cực.

**(Gia sư mở rộng):**
- Hãy xem tổ chức như một người muốn mua một lượng lớn hàng mà không muốn đẩy giá lên. Họ sẽ làm gì? Họ sẽ tạo ra những đợt tăng giá giả (Upthrust) để dụ những người mua FOMO nhảy vào, rồi bán mạnh để dìm giá xuống. Những người FOMO hoảng sợ bán tháo, và đó chính là lúc tổ chức ung dung "hốt hàng" với giá rẻ.
- Chuỗi sự kiện **Stopping Volume -> Spring/Test (với volume thấp) -> POC tăng dần** là một "bộ xương" của một đợt tăng giá sắp tới. Khi bạn thấy mô típ này lặp lại, hãy tập trung cao độ. "Cá mập" đã no nê và sẵn sàng đẩy giá lên.

### `[0:58:59]` Vai trò của vùng thanh khoản thấp & Cách đặt Stoploss

**Nội dung giáo viên giảng:**
- Một đợt breakout vượt qua vùng thanh khoản thấp (Low Volume Node) mà không có xác nhận của khối lượng và Delta, thường là false breakout.
- Điểm Stoploss an toàn nên đặt ngay dưới vùng High Volume Node (vùng giá vốn của tổ chức), không nên đặt quá sát vì dễ bị quét bởi nhiễu động của thị trường.

**(Gia sư mở rộng):**
- Thị trường giống như nước, nó luôn tìm đến vùng có ít lực cản nhất (Low Volume). Vì vậy, giá vượt qua những vùng này rất nhanh, nhưng đó có thể chỉ là một cú "bắn pháo hoa". Để một đợt tăng bền vững, nó phải được "tiếp đạn" từ một vùng dày đặc giao dịch (High Volume).
- Về mặt Stoploss, nếu tổ chức đã "đóng đô" ở vùng High Volume, việc giá thủng qua vùng này đồng nghĩa chiến dịch của họ có vấn đề. Đặt Stoploss dưới đó là bạn đang dựa vào "thành trì" của cá mập để bảo vệ mình.

### `[1:11:29]` Sai lầm thường gặp: Bỏ qua xác nhận của dòng tiền

**Nội dung giáo viên giảng:**
- Sai lầm nghiêm trọng của người mới học Wyckoff là chỉ nhìn vào hành động giá (price action) để vẽ các pha, sự kiện theo ý mình mà không có sự xác nhận của khối lượng và dòng tiền. Điều này cực kỳ nguy hiểm.
- Cần có xác nhận của dòng tiền (Volume Profile, Footprint, Delta) đứng sau lưng. Ví dụ, một cây nến giảm mạnh chưa chắc đã là Selling Climax nếu volume của nó không thực sự lớn.

**(Gia sư mở rộng):**
- Nôm na, Wyckoff là "bộ khung xương", còn dòng tiền (Order Flow) là "da thịt". Một bộ xương không thể đứng vững nếu không có da thịt. Đừng gán nhãn sự kiện Wyckoff chỉ vì "trông nó giống". Một cây nến đỏ dài chưa chắc là Selling Climax. Nó chỉ là SC thực sự khi có volume khổng lồ và dấu chân của lực mua hấp thụ bên trong. Nếu Volume bình thường, nó chỉ là một cú giảm bình thường do cung cầu nhất thời, không hơn.

### `[1:16:54]` Sự dịch chuyển vùng giá trị (Migration of Value Area & POC)

**Nội dung giáo viên giảng:**
- Trong một xu hướng tăng, POC và Value Area (VA) của từng phiên (Daily POC - DPOC) cần phải dịch chuyển lên trên. Đây là sự xác nhận lẫn nhau cho thấy sức mạnh của xu hướng.
- Nếu giá tăng nhưng POC/VA không tăng theo, thậm chí đi ngang hoặc đi xuống, đó là dấu hiệu của sự suy yếu.
- Phân tích MB: Khi giá chạm POC, nó được đỡ và đẩy lên, cho thấy lực cầu tốt. Khi giá vượt lên trên VA và duy trì ở đó, đó là dấu hiệu tăng tốc. Ngược lại, khi POC/VA đi ngang và giá rơi xuống dưới VA, đó là tín hiệu cần cẩn trọng, có thể bắt đầu phân phối.
- Tư duy quản lý vốn: Khi thấy dấu hiệu suy yếu ở vùng giá cao, nên bán bớt một phần để chốt lời và hạ rủi ro.

**(Gia sư mở rộng):**
- Hãy coi POC và VA như "trung tâm chỉ huy" của thị trường mỗi ngày. Nếu quân đội đang tiến công (giá tăng), "trung tâm chỉ huy" (POC) phải được dời lên phía trước. Nếu "trung tâm chỉ huy" cứ nằm ỳ ở phía sau, thì cuộc tiến công đó rất dễ bị "đứt gãy hậu cần" và thất bại.
- Đây là một công cụ cực hay để bạn **quản trị vị thế**. Bạn không cần phải "bán đỉnh". Bạn chỉ cần nhận thấy POC và VA không còn được nâng lên khi giá ở vùng cao. Đó là lúc bạn bán bớt 1/2 hoặc 1/3 vị thế. Nếu giá tăng tiếp, bạn vẫn còn hàng để hưởng lợi. Nếu giá giảm, bạn đã chốt được một phần lợi nhuận lớn.

### `[1:29:01]` Ứng dụng dịch chuyển vùng giá trị để phát hiện bẫy (Trap)

**Nội dung giáo viên giảng:**
- Một đợt breakout có thể là bẫy (Bull Trap) nếu POC của khung lớn (Composite POC) hoặc DPOC vẫn nằm sâu bên dưới, không dịch chuyển theo. Điều này cho thấy dòng tiền lớn chưa tham gia.
- Khi breakout thất bại, giá thường bị "hút" về POC, đây là cơ hội cho tổ chức mua vào hoặc cho trader thoát lệnh sai.

**(Gia sư mở rộng):**
- Cảm giác FOMO khi giá phá đỉnh là rất thật. Nhưng hãy tự hỏi: "Dòng tiền lớn có ở đó để đẩy giá đi xa hơn không?" Nếu POC vẫn lẹt đẹt ở dưới, câu trả lời là KHÔNG. Đó chỉ là một cú lừa do chính "cá mập" dàn dựng để dụ bạn lên tàu. Giá sẽ nhanh chóng bị "hút" trở lại nơi có thanh khoản (vùng POC) như một sợi dây thun bị kéo căng rồi thả ra.

### `[1:31:13]` Lỗi thường gặp: Vẽ trendline cảm tính, giao dịch không volume

**Nội dung giáo viên giảng:**
- Những người theo trường phái Price Action thuần túy thường bỏ qua khối lượng, đây là một thiếu sót lớn vì họ đã bỏ lỡ những thông tin xác nhận vô cùng giá trị.
- Vẽ trendline một cách cảm tính cũng là một lỗi. Thị trường không bao giờ rõ ràng, và nếu không có volume soi sáng, bạn không thể biết đâu là vùng phản ứng thực sự. Phân tích khối lượng giúp xác định vùng phản ứng một cách khoa học, trực quan hơn.

**(Gia sư mở rộng):**
- Nếu bạn chỉ nhìn nến và vẽ trendline, bạn giống như một thám tử chỉ nhìn dấu chân trên cát nhưng bỏ qua mẫu ADN và vân tay. Dấu chân có thể bị xóa hoặc giả mạo bởi gió (nhiễu), nhưng ADN (volume) thì khó có thể chối cãi.
- Một nến đỏ dài phá trendline hỗ trợ trông rất đáng sợ với người chỉ nhìn Price Action. Nhưng với người có Volume Profile, họ biết nến đó chỉ đang đi vào một vùng thanh khoản cực thấp (Low Volume Node), và họ tự tin rằng phe bán không đủ sức đẩy giá đi xa hơn. Hai góc nhìn, hai kết luận hoàn toàn khác nhau.

### `[1:39:06]` Tư duy "bắt đáy" an toàn: Trading để hạ giá vốn

**Nội dung giáo viên giảng:**
- Giảng viên làm rõ quan điểm cá nhân: Không "bắt đáy" theo kiểu mạo hiểm, mua hết vốn vào một vùng giá thấp với kỳ vọng giá tăng mạnh.
- Thay vào đó là tư duy **"trading để hạ giá vốn"**: trên cơ sở nắm giữ một lượng cổ phiếu cơ bản với giá vốn thấp, khi giá tăng đến vùng có dấu hiệu phân phối, sẽ bán bớt (take profit) một phần. Khi giá giảm, dùng tiền đã chốt lời để mua lại với giá rẻ hơn. Điều này giúp bảo toàn lợi nhuận và chủ động trong mọi tình huống.

**(Gia sư mở rộng):**
- Đây là sự khác biệt giữa một "con bạc" và một "nhà đầu tư chuyên nghiệp". Con bạc đặt cược tất tay vào một lần bắt đáy. Nhà đầu tư chuyên nghiệp xây dựng vị thế từ từ, và dùng các đợt sóng của thị trường để liên tục hạ thấp giá vốn của mình. Họ biến cổ phiếu thành một "cỗ máy in tiền" thông qua giao dịch, chứ không chỉ ngồi chờ nó tăng giá.

### `[1:45:37]` Case Study: Phân tích tổng hợp Vinamilk (VNM)

**Nội dung giáo viên giảng:**
- **Phân tích vĩ mô (Khung tuần):**
    - VNM đang trong một Trading range rộng lớn vài năm.
    - Cấu trúc sóng điều chỉnh chồng lấn (overlapping) cho thấy lực cầu đang mạnh dần lên, khác với cấu trúc sóng đẩy (impulse) của một xu hướng giảm mạnh.
    - Giá hiện tại nằm ở nửa dưới của Trading Range, sát POC, là vùng quan sát mua vào.
- **Phân tích vi mô (Khung ngày & Footprint):**
    - Hình thành vùng tích lũy theo Wyckoff rõ ràng.
    - Xuất hiện chuỗi sự kiện: Nến giảm với volume cao (lực mua hấp thụ) -> Nến giảm với volume thấp (cạn cung) -> Test thành công với volume cực thấp. Đây là cơ hội vào lệnh an toàn.
    - Phân tích Footprint củng cố thêm: COT nằm ở đáy (tường buy limit), Delta chuyển từ âm mạnh sang cân bằng rồi sang dương, cho thấy sự thay đổi về tâm lý thị trường.
- **Kết luận:** Sự đồng thuận giữa phân tích khung lớn (Volume Profile, Wyckoff) và các tín hiệu vi mô (Footprint, Delta) cho phép chúng ta đưa ra quyết định vào lệnh với xác suất thành công cao.

**(Gia sư mở rộng):**
- Ví dụ VNM là một "kiệt tác" của việc kết hợp đa khung thời gian và đa công cụ. Bạn đừng nản lòng nếu thấy nó phức tạp. Hãy làm từng bước một:
    1.  Nhìn vào chart tuần, bạn chỉ cần biết: "OK, giá đang ở đáy của một cái hộp dài ngày. Có vẻ lực mua đang vào."
    2.  Chuyển qua chart ngày, bạn thấy: "À, có mấy cây nến rút chân, volume thì nhỏ. Có vẻ hết người bán rồi."
    3.  Cuối cùng, mở Footprint ra: "Chuẩn rồi, Delta đã xanh, COT đang ở trên cao. Cá mập đã mua."
- Mỗi công cụ là một mảnh ghép. Khi tất cả khớp vào nhau, bạn không còn đang "đánh bạc" nữa, bạn đang giao dịch với một lợi thế rất lớn.

### `[2:14:38]` Cumulative Delta (Delta tích lũy) là gì?

**Nội dung giáo viên giảng:**
- Phân biệt **Bar Delta** (Delta của một nến, phản ánh biến động cục bộ, dễ nhiễu) và **Cumulative Delta** (Delta tích lũy của một chuỗi nhiều nến, thấy rõ dòng chảy của tiền).
- Dùng chỉ báo Cumulative Volume Delta (CVD) trên TradingView có 2 cách:
    1.  **Bar Delta (Khung ngày):** Nhìn vào giá trị Delta của từng ngày để tìm sự phân kỳ (giá tạo đáy thấp hơn nhưng Delta âm nhỏ hơn).
    2.  **Cumulative Delta (Khung tuần):** Cộng dồn Delta của các ngày trong tuần. Cách này làm mượt dữ liệu và cho thấy sự phân kỳ rõ ràng hơn. Ví dụ: Tuần giảm mạnh có Delta âm rất lớn, nhưng tuần giảm sau đó lại có Delta âm rất nhỏ, cho thấy lực bán suy yếu.

**(Gia sư mở rộng):**
- Một cách dễ hiểu: **Bar Delta** giống như việc bạn xem mức tiêu thụ calo của cơ thể trong 1 giờ. Có thể lúc đó bạn đang tập thể dục (delta lớn), lúc nghỉ ngơi (delta nhỏ). **Cumulative Delta** giống như việc bạn xem tổng calo tiêu thụ trong 1 tuần. Nó cho bạn biết xu hướng tổng thể là bạn đang vận động nhiều hơn hay ít đi, bỏ qua những biến động nhất thời.
- Sự phân kỳ giữa giá và Cumulative Delta là một "radar" phát hiện đảo chiều siêu hạng. Giá giảm sâu hơn nhưng lực bán (Delta) lại yếu hơn, điều đó có nghĩa là "cá mập" đã âm thầm hấp thụ hết lực bán và một cú đảo chiều sắp xảy ra.

### `[2:26:52]` Quy trình 3 bước vào lệnh an toàn

**Nội dung giáo viên giảng:**
- Tổng kết thành quy trình 3 bước "bất di bất dịch":
    1.  **Phân tích bối cảnh vĩ mô (trên khung lớn):** Xác định vị trí của giá trong Composite Profile, pha của Wyckoff.
    2.  **Chờ đợi tín hiệu vi mô (Spring/Test):** Tuyệt đối không mua ngay khi giá chạm vùng. Phải chờ đợi một cú Spring (chọc thủng đáy) hoặc Test (kiểm tra lại đáy).
    3.  **Khai hỏa với Order Flow:** Bắt đáy Test, không bắt đáy Spring. Khi Test diễn ra với volume cạn kiệt, được xác nhận bởi Footprint và Delta, đó là điểm vào lệnh.
- Nhấn mạnh: Bắt đáy Test có điểm Stoploss cực kỳ logic (dưới đáy của nến Test), trong khi bắt đáy Spring là "mò kim đáy bể" và không biết cắt lỗ ở đâu.

**(Gia sư mở rộng):**
- Đây là "kim chỉ nam" cho mọi giao dịch. Hãy khắc ghi 3 bước này vào đầu.
- **Bước 1**: Nhìn bản đồ (Wyckoff, Volume Profile) để biết mình đang ở đâu. Không biết mình ở đâu thì đi đâu cũng lạc.
- **Bước 2**: Chờ tín hiệu đèn xanh (Test thành công). Đừng vượt đèn đỏ (Mua vào lúc giá đang Spring).
- **Bước 3**: Kiểm tra gương chiếu hậu (Footprint, Delta) trước khi chuyển làn. Mọi thứ đã an toàn chưa? Nếu Footprint cho thấy "cá mập" đã thắt dây an toàn, bạn hãy tự tin nhấn ga.

---

## TỔNG KẾT BÀI HỌC
- Bài học xây dựng một **framework (khung logic) hoàn chỉnh** để giao dịch theo dòng tiền thông minh, kết hợp từ phân tích vĩ mô đến vi mô.
- **Volume Profile** (đặc biệt là Composite Profile) là "bản đồ chiến dịch" giúp xác định vùng giá vốn của tổ chức và các mốc quan trọng (POC, High/Low Volume Node).
- **Wyckoff** cung cấp "kịch bản" về hành vi giá (tích lũy, bứt phá, phân phối), giúp ta biết mình đang ở đâu trong chu kỳ.
- **Order Flow** (Footprint và Delta) là "vũ khí" cho phép ta đọc chính xác hành động mua/bán của tổ chức, biến suy đoán thành quan sát.
- Triết lý cốt lõi là **"không đoán mò, phải nhìn thấy"**. Mọi quyết định vào lệnh phải dựa trên bằng chứng trực quan của dòng tiền, không phải cảm tính.
- Quy trình 3 bước vào lệnh: **Vĩ mô (bối cảnh) -> Trung mô (Spring/Test) -> Vi mô (Footprint/Delta)** là chìa khóa để có điểm entry an toàn với Stoploss logic.
- Tư duy quản trị vốn chuyên nghiệp là **"trading để hạ giá vốn"**, chủ động chốt lời từng phần và tận dụng nhịp điều chỉnh để gia tăng lợi thế, thay vì đánh bạc bằng cách "bắt đáy" all-in.
- Tuyệt đối tránh các sai lầm chết người: **bắt dao rơi, FOMO vào bẫy tăng giá, giao dịch theo cảm tính mà không có xác nhận của khối lượng.**

## THUẬT NGỮ
- **Order Flow**: Dòng chảy lệnh, chỉ chung các công cụ phân tích dữ liệu giao dịch chi tiết như Volume Profile và Footprint.
- **Footprint**: Biểu đồ hiển thị chi tiết khối lượng giao dịch (mua chủ động và bán chủ động) tại từng mức giá trong một nến.
- **Delta**: Chênh lệch ròng giữa khối lượng mua chủ động và bán chủ động.
- **Cumulative Delta (CVD)**: Delta tích lũy qua nhiều nến, thể hiện dòng chảy ròng của tiền trong một khoảng thời gian.
- **Composite Profile**: Volume Profile được kéo cho một vùng giá rất rộng, kéo dài nhiều tháng/năm.
- **POC (Point of Control)**: Mức giá có khối lượng giao dịch lớn nhất trong một Volume Profile.
- **High/Low Volume Node**: Vùng giá có khối lượng giao dịch cao/thấp đột biến.
- **Value Area (VA)**: Vùng giá chứa 80% tổng khối lượng giao dịch của một phiên/profile.
- **Stopping Volume (SV)**: Nến có khối lượng lớn bất thường trong một xu hướng giảm, báo hiệu lực cầu bắt đầu xuất hiện chặn đà giảm.
- **Selling Climax (SC)**: Sự kiện bán tháo hoảng loạn với khối lượng cực lớn, thường đánh dấu cuối một xu hướng giảm.
- **Spring**: Cú giảm giá xuống dưới vùng hỗ trợ của một vùng tích lũy rồi nhanh chóng quay trở lại, dùng để "rũ bỏ" nhà đầu tư yếu tay trước khi tăng.
- **Upthrust**: Cú tăng giá lên trên vùng kháng cự của một vùng tích lũy rồi thất bại, ngược lại với Spring.
- **False Breakout**: Sự phá vỡ giả, giá vượt qua một vùng hỗ trợ/kháng cự quan trọng nhưng nhanh chóng quay đầu.

## BÀI TẬP / VIỆC CẦN LÀM
- Học viên chưa có tài khoản vui lòng gửi email về `duc.goitcoff@gmail.com` để nhận tài khoản đăng nhập website VN Order Flow. Nội dung email cần ghi rõ email đăng ký và là học viên của KT07.

## TÀI LIỆU THAM KHẢO
- Website `vnorderflow.com` để thực hành phân tích Footprint.
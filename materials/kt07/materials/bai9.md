## Thông tin chung
- Tên bài học: Buổi hỏi đáp - Ứng dụng VSA, Wyckoff, Ichimoku trong phân tích thị trường
- Giảng viên: Thầy Đức
- Tổng thời lượng: ~2:18:40 - 06-Aug-2026
- Mục tiêu bài học: Giải đáp các thắc mắc của học viên về mối quan hệ giữa khối lượng và giá, cách nhận diện cung - cầu, kết hợp các phương pháp phân tích kỹ thuật (Wyckoff, Ichimoku) và sử dụng công cụ Footprint, CVD để đưa ra quyết định giao dịch an toàn hơn.
- Tóm tắt nội dung: Quang Nguyễn
---

## PHẦN 1 - MỤC LỤC THEO THỜI GIAN
1. `[00:00]` Giới thiệu buổi Q&A
2. `[01:27]` Phân tích tương quan Volume và Giá (VSA)
   - `[02:38]` Cách so sánh volume tương đối
   - `[07:10]` Trường hợp nến dài - volume nhỏ
   - `[10:11]` Trường hợp nến ngắn - volume lớn
   - `[14:32]` Cạn cung - Cạn cầu
   - `[26:58]` Lưu ý quan trọng: Nến tăng mạnh + volume cực lớn (stopping volume)
3. `[33:52]` Các mô hình đáy và cách vào lệnh chia 3 lần (Wyckoff & Ichimoku)
4. `[47:36]` Hướng dẫn sử dụng tính năng Scanner trên biểu đồ Footprint
5. `[50:52]` Phân tích mã SSI (khung tuần & ngày)
6. `[56:02]` Hiệu suất đầu tư của các nhà quản lý quỹ hàng đầu
7. `[01:03:41]` Chỉ báo Cumulative Volume Delta (CVD) trên TradingView
8. `[01:10:43]` Phân tích mã SHS - Nhận diện vùng phân phối
9. `[01:20:31]` Phân tích mã FPT
10. `[01:32:03]` Phân tích mã Vinhomes (VHM)
11. `[01:41:35]` Giải thích chỉ báo Volume nhiều màu (VSA)
12. `[01:43:31]` Hướng dẫn lộ trình phân tích và câu hỏi về công cụ VN Order Flow
13. `[01:47:15]` Phân tích mã VCB
14. `[01:56:03]` Cách kết hợp Ichimoku (KT06) và Wyckoff (KT07)
15. `[02:02:05]` Phân tích mã SHB
16. `[02:05:14]` Phân tích mã KLB
17. `[02:10:50]` Phân tích mã DPM và Vinamilk (VNM)
18. `[02:17:02]` Tổng kết và kết thúc

---

## PHẦN 2 - GIA SƯ GIẢI THÍCH CHUYÊN SÂU

### 1. `[00:00]` Giới thiệu buổi Q&A

**Nội dung giáo viên giảng:**
- Buổi hôm nay không có nội dung bài học mới, dành toàn bộ thời gian để thảo luận, trả lời các câu hỏi còn vướng mắc của học viên.
- Các câu hỏi đã được tập hợp từ trước của các bạn: Gà Rừng, Nguyễn Duy Bằng, Nam Thanh, VKP, Dương, Việt.
- Khuyến khích học viên tiếp tục đặt câu hỏi trực tiếp trong buổi học để được giải đáp.

**(Gia sư mở rộng):**
- Buổi học này hoàn toàn mang tính thực hành và củng cố kiến thức. Mọi phân tích đều xoay quanh các tình huống thị trường thực tế.
- Hãy tập trung vào cách giảng viên lập luận, kết hợp nhiều công cụ để ra quyết định thay vì chỉ ghi nhớ kết luận mua hay bán một mã cổ phiếu.

**Câu hỏi tự kiểm tra:**
Mục đích chính của buổi học hôm nay là gì?

**Key takeaway:** Buổi học là cơ hội để áp dụng lý thuyết Wyckoff và VSA vào các tình huống thực tế, rèn luyện tư duy phản biện dựa trên dữ liệu giá và khối lượng.

---

### 2. `[01:27]` Phân tích tương quan Volume và Giá (VSA)

#### `[02:38]` Cách so sánh volume tương đối

**Nội dung giáo viên giảng:**
- Không có một con số tuyệt đối nào để gọi là volume cao hay thấp. Cần backtest và điều chỉnh cho từng thị trường, từng mã cổ phiếu.
- Có thể dùng đường SMA 20 của volume để tham khảo một cách tương đối. Ví dụ: vượt gấp đôi SMA 20 volume thì gọi là volume cao.
- Trong bài học Wyckoff này, ưu tiên dùng **so sánh tương đối** giữa các cây nến gần nhau. Có 3 mức: volume nhỏ (bé hơn hẳn), volume trung bình (bằng với xung quanh), volume lớn (vọt hẳn lên).

**(Gia sư mở rộng):**
- SMA 20 của volume là đường trung bình khối lượng 20 phiên gần nhất. Nó cung cấp một cái “neo” để mắt bạn đỡ chủ quan. Tuy nhiên, mấu chốt vẫn là so sánh cây volume hiện tại với những cây bên cạnh. Nếu thị trường đang “ngủ đông” (volume nền rất thấp), chỉ cần một cây volume hơi nhỉnh lên đã được coi là “bất thường”.

**Câu hỏi tự kiểm tra:**
Khi nào thì bạn tạm gọi một cây nến có “volume lớn” theo cách so sánh tương đối?

**Key takeaway:** Quên con số tuyệt đối đi; hãy so sánh cột volume hiện tại với các cột volume hàng xóm và với SMA 20 để phát hiện sự **bất thường**.

---

#### `[07:10]` Trường hợp nến dài - volume nhỏ

**Nội dung giáo viên giảng:**
- Đây là một sự **phân kỳ bất thường**. Nến có spread và body dài (cho thấy giá di chuyển mạnh) nhưng volume rất thấp, nằm dưới SMA 20.
- Điều này cho thấy lực đẩy phía sau cây nến không có thực chất. Hành động giá không được xác nhận bởi dòng tiền.
- Phân tích sâu bằng Footprint sẽ thấy vùng giá cao hầu như không có giao dịch lớn, lượng mua chủ động lên cao rất yếu.

**(Gia sư mở rộng):**
- Hãy hình dung một chiếc xe tăng đang leo dốc nhưng đồng hồ báo xăng lại chỉ gần cạn. Nó có thể đi tiếp một đoạn ngắn, nhưng nguy cơ chết máy rất cao. Đây thường là tín hiệu của một cú tăng “hụt hơi”, đặc biệt nguy hiểm tại vùng đỉnh.
- Đám đông (cá nhỏ) có thể vẫn đang hưng phấn đẩy giá lên nhưng phe “cá mập” (tay to) đã đứng ngoài, không tham gia.

**Câu hỏi tự kiểm tra:**
Một cây nến tăng dài, đẹp nhưng volume lại cạn kiệt nói lên điều gì về sức mạnh của bên mua?

**Key takeaway:** Giá đi xa nhưng không có khối lượng hỗ trợ là tín hiệu của sự **thiếu vắng lực cầu**, cảnh báo sớm một sự đảo chiều tiềm năng.

---

#### `[10:11]` Trường hợp nến ngắn - volume lớn

**Nội dung giáo viên giảng:**
- Biểu hiện ngược lại: nến ngắn (spread và body đều nhỏ) nhưng khối lượng lại cao đột biến, vượt SMA 20.
- Đây là dấu hiệu của một “bức tường” (wall). Phe mua đẩy giá lên rất mạnh (thể hiện qua volume lớn) nhưng giá không thể đi xa được, chứng tỏ có một lực bán (supply) cực kỳ mạnh đang chặn lại, hấp thụ hết lực cầu.
- Trong thời đại thuật toán, lực bán này không nhất thiết phải là một lệnh limit khổng lồ, mà có thể là nhiều lệnh nhỏ được liên tục đặt ra để phân phối hàng.
- Trên biểu đồ Footprint, ta sẽ thấy volume sell chủ động rất lớn tập trung ở vùng giá cao.

**(Gia sư mở rộng):**
- Hãy tưởng tượng bạn đang cố gắng xô một cánh cửa. Bạn dùng hết sức (khối lượng lớn), nhưng cánh cửa chỉ hé mở một chút (nến ngắn). Điều này cho thấy phía sau cánh cửa có một lực cản rất lớn (một “ông kẹ” đang giữ cửa).
- Đây chính là hiện tượng **"effort without result"** (nỗ lực nhưng không có kết quả) - một nền tảng của VSA. Nó cho thấy các "tay to" đang lợi dụng sự hưng phấn cuối cùng của đám đông để xả hàng.

**Câu hỏi tự kiểm tra:**
Sự kết hợp giữa nến có thân ngắn và khối lượng cực đại cảnh báo điều gì đang xảy ra?

**Key takeaway:** Đây là tín hiệu của một **lực cản tiềm ẩn cực mạnh** (selling climax), thường là điểm kết thúc của một xu hướng tăng.

---

#### `[14:32]` Cạn cung - Cạn cầu (Supply/Demand exhaustion)

**Nội dung giáo viên giảng:**
- **Cạn cung (No Supply/Supply Exhaustion):** Xảy ra trong một đợt hồi (pullback) của xu hướng tăng, hoặc khi giá giảm về cuối đợt điều chỉnh. Các nến giảm có thân ngắn (doji, spinning top) và volume cực kỳ nhỏ. Điều này cho thấy người bán không còn muốn bán nữa. Cung đã cạn.
- **Cạn cầu (No Demand/Demand Exhaustion):** Xảy ra ngược lại, trong một đợt hồi phục của xu hướng giảm. Các nến tăng có thân ngắn, volume rất nhỏ. Người mua không còn hứng thú mua lên, cầu đã cạn.
- Tín hiệu quan trọng nhất là **nến thân ngắn + volume thấp**, bất kể nến xanh hay đỏ. Màu sắc lúc này không quan trọng, vị trí xuất hiện của nó mới là vấn đề.

**(Gia sư mở rộng):**
- Hãy coi đây là những khoảng lặng trước khi một bản nhạc chuyển sang chương mới. Khi một bên (mua hoặc bán) đã “kiệt sức” và phía đối diện cũng không còn mặn mà, thị trường sẽ tạm thời “ngủ yên”.
- Đây là cơ sở của các mô hình Wyckoff. Khi cung cạn ở cuối một pha điều chỉnh (Secondary Test), đó là cơ hội để tham gia cùng xu hướng chính. Khi cầu cạn ở cuối một pha hồi phục (Upthrust After Distribution), đó là lúc phe bán sắp trở lại.

**Câu hỏi tự kiểm tra:**
Làm thế nào để phân biệt một nến “cạn cung” với một nến giảm bình thường trong xu hướng giảm?

**Key takeaway:** Nến nhỏ, volume nhỏ sau một đợt di chuyển mạnh báo hiệu sự kiệt sức của phe đang kiểm soát, tạo tiền đề cho sự đảo chiều hoặc tiếp diễn xu hướng.

---

#### `[26:58]` Lưu ý quan trọng: Nến tăng mạnh + volume cực lớn (Stopping Volume)

**Nội dung giáo viên giảng:**
- **Tuyệt đối không nên nhầm lẫn.** Nến xanh dài, spread đẹp KHÔNG PHẢI LÚC NÀO CŨNG TỐT. Nếu một cây nến xanh dài xuất hiện cùng với khối lượng vượt trội, gấp nhiều lần SMA 20, thì đó là một tín hiệu RẤT NGUY HIỂM ở vùng đỉnh.
- Đây gọi là **Stopping Volume**. Nó cho thấy lực bán (supply) đang được tung ra ồ ạt để hấp thụ toàn bộ lực mua (demand) đang rất hưng phấn của đám đông. "Cá mập" đang dùng tin tốt hoặc tâm lý FOMO để "xả hàng".
- Điều này thường báo hiệu ít nhất là một sự tạm dừng, hoặc phổ biến hơn là kết thúc của một đợt tăng. Tuyệt đối không mua đuổi, cần nghĩ đến việc chốt lời dần.

**(Gia sư mở rộng):**
- Dấu hiệu này giống như một cuộc đại tiệc đang ở đỉnh điểm náo nhiệt nhất (người mua đông, giá tăng dài) nhưng chủ tiệc (tay to) đã lặng lẽ rút về phía sau và bắt đầu đếm tiền, chuẩn bị đóng cửa.
- Trong hệ thống Wyckoff, Stopping Volume là một sự kiện quan trọng đánh dấu pha B (Preliminary Supply - PS) hoặc Phân phối (Distribution). Đây là một trong những bẫy tâm lý nguy hiểm nhất với nhà đầu tư nhỏ lẻ, vì họ thấy một cây nến “quá đẹp” và nhảy vào mua.

**Câu hỏi tự kiểm tra:**
Đặc điểm nhận dạng quan trọng nhất của một cây nến “Stopping Volume” nguy hiểm ở vùng đỉnh là gì?

**Key takeaway:** Cái chết thường được bọc trong nhung lụa. Một cây nến xanh đẹp mê hồn nhưng với volume cực đại chính là cách "tay to" phân phối đỉnh.

---

### 3. `[33:52]` Các mô hình đáy và cách vào lệnh chia 3 lần

**Nội dung giáo viên giảng:**
- Thị trường thường tạo đáy theo 4 mô hình phổ biến: 2 đáy (Double Bottom), 3 đáy (Triple Bottom), Vai-Đầu-Vai ngược (Inverse H&S), và 3 đáy dốc xuống.
- Nguyên lý cốt lõi của Wyckoff là sự tích lũy (nguyên nhân) phải tương xứng với sóng tăng (kết quả) phía sau. Nếu không có quá trình tích lũy, giá không thể tăng bền vững.
- Việc chia vốn vào lệnh 3 lần xuất phát từ tư duy xác suất và quản trị rủi ro. Mình không bao giờ biết chắc đâu là đáy thật sự. Mua ở đáy thứ 2, thứ 3 và trong quá trình giá xác nhận tăng lên giúp giảm rủi ro bị "all in" nhầm.

**(Gia sư mở rộng):**
- Phương pháp vào lệnh này không phải để tối đa hóa lợi nhuận mà là để **tối ưu hóa xác suất sống sót**. Nó hy sinh một chút lợi nhuận tiềm năng để đánh đổi lấy sự an toàn về mặt tâm lý và vốn.
- Hãy nhớ quy tắc: "Con sóc nhỏ cũng cần tích lũy hạt dẻ cho mùa đông". Đừng mong mua được đáy chữ V, vì đáy chữ V không có tích lũy và thường là “bẫy” (bull trap) trong một xu hướng giảm lớn.

**Câu hỏi tự kiểm tra:**
Lý do cốt lõi để chúng ta chia tiền vào lệnh làm 3 lần thay vì mua hết một lần duy nhất là gì?

**Key takeaway:** Tôn trọng sự không chắc chắn. Chia vốn vào lệnh là hành động thừa nhận rằng chúng ta không phải thượng đế, và ưu tiên hàng đầu là bảo toàn vốn.

---

### 4. `[47:36]` Hướng dẫn sử dụng tính năng Scanner trên biểu đồ Footprint

**Nội dung giáo viên giảng:**
- Công cụ Scanner cho phép quét các tín hiệu (ví dụ: nến Bullish Engulfing) trên một khung thời gian và ngày tự chọn.
- Nên ưu tiên scan ở khung lớn (Daily, 30 phút) để giảm nhiễu. Khi scan ra tín hiệu, có thể bấm "View on chart" để nhảy đến đúng cây nến đó.
- **Cảnh báo:** Tín hiệu từ Footprint chỉ là góc nhìn chi tiết để tìm điểm vào tối ưu. Nó **không thể thay thế** việc phân tích bối cảnh từ khung lớn hơn.

**(Gia sư mở rộng):**
- Coi Scanner như một “máy dò kim loại”. Nó giúp bạn nhanh chóng khoanh vùng có tiềm năng, nhưng bạn vẫn cần phải cúi xuống, đào xới và phân tích bằng kiến thức Wyckoff để xác nhận xem đó có phải là “vàng thật” không, hay chỉ là một cái đinh gỉ.

**Câu hỏi tự kiểm tra:**
Sau khi Scanner tìm ra một tín hiệu nến đẹp trên khung 30 phút, bạn cần làm gì trước khi quyết định vào lệnh?

**Key takeaway:** Công cụ mạnh mẽ nhất vẫn là đôi mắt và bộ não được rèn luyện của nhà giao dịch. Scanner là trợ thủ, không phải ông chủ.

---

### 5. `[50:52]` Phân tích mã SSI (khung tuần & ngày)

**Nội dung giáo viên giảng:**
- Khung tuần: SSI đang về lại vùng POC (Point of Control) và vùng High Volume Node cũ, nơi có phản ứng giá là bình thường.
- Khung ngày: Đang có nhịp giảm 3 sóng, và sóng thứ 3 có dấu hiệu suy yếu về khối lượng. Có thể đây là nhịp AR hoặc chỉ là một cú bật tạm thời (bull trap).
- Hiện tại chưa đủ tín hiệu để kết luận. Cần chờ đợi xem SSI có hình thành vùng tích lũy đi ngang và hấp thụ lực bán hay không. Nếu có, khả năng phục hồi thành xu hướng tăng là cao. Nếu sập xuống luôn, chúng ta đứng ngoài quan sát.
- Không có lý do gì phải vội vàng bắt đáy ở đây.

**(Gia sư mở rộng):**
- Phân tích này cho thấy một quy trình chuẩn mực trong giao dịch Wyckoff: Nhìn tổng quan (cấu trúc tuần) -> Phân tích chi tiết cấu trúc ngày -> Kết hợp phân tích Volume -> Đưa ra KỊCH BẢN (kịch bản tốt lên, kịch bản xấu xuống) -> Lập kế hoạch hành động nếu kịch bản xảy ra. Không có chỗ cho sự phỏng đoán hay FOMO.

**Câu hỏi tự kiểm tra:**
Dấu hiệu nào trên khung ngày của SSI cho thấy tín hiệu “tích cực” nhưng vẫn chưa đủ để mua vào?

**Key takeaway:** Chờ đợi sự xác nhận của cấu trúc “tích lũy” thay vì mù quáng mua khi thấy giá tăng là điều làm nên sự khác biệt giữa nhà giao dịch chuyên nghiệp và kẻ nghiệp dư.

---

### 6. `[56:02]` Hiệu suất đầu tư của các nhà quản lý quỹ hàng đầu

**Nội dung giáo viên giảng:**
- Ở Việt Nam, các con số về hiệu suất thường thiếu minh bạch. Nguồn dữ liệu đáng tin cậy nhất đến từ các quỹ ở Mỹ, nơi họ phải công bố hiệu suất (filing).
- Dẫn chứng bảng số liệu (từ sách) cho thấy các trader theo trường phái xu hướng (trend following) như Richard Dennis có thể đạt ~120%/năm trong 19 năm, nhưng quy mô vốn nhỏ (~1 tỷ đô).
- Các nhà đầu tư giá trị như Warren Buffett đạt hiệu suất "chỉ" ~23%/năm, nhưng duy trì trong hơn 50 năm và có quy mô vốn khổng lồ (hàng trăm tỷ đô).
- Bài học quan trọng: **Sức mạnh của lãi kép** trong thời gian dài quan trọng hơn hiệu suất cao trong thời gian ngắn. Quy mô vốn càng lớn thì càng khó duy trì hiệu suất cao.

**(Gia sư mở rộng):**
- Hãy nhìn vào biểu đồ "đường cong parabol" của lãi suất kép: trong 20 năm đầu có vẻ chậm chạp, nhưng 10 năm cuối sẽ tăng trưởng dựng đứng.
- Là nhà đầu tư nhỏ lẻ, lợi thế của chúng ta chính là **sự linh hoạt** với nguồn vốn nhỏ, cho phép ra/vào dễ dàng. Bạn không cần phải là Warren Buffett. Bạn cần tìm một phương pháp ổn định, đạt hiệu suất hợp lý và sống sót đủ lâu trên thị trường.

**Câu hỏi tự kiểm tra:**
Tại sao một nhà đầu tư như Warren Buffett với lợi suất ~23%/năm lại là một huyền thoại, trong khi có những người khác đạt ~120%/năm nhưng ít được biết đến bằng?

**Key takeaway:** Đừng mơ mộng về những con số lợi nhuận khủng. Hãy tập trung xây dựng một hệ thống giao dịch nhất quán, bền vững và để “thời gian” làm nốt phần việc còn lại.

---

### 7. `[01:03:41]` Chỉ báo Cumulative Volume Delta (CVD) trên TradingView

**Nội dung giáo viên giảng:**
- CVD (tích lũy Delta) là công cụ hiển thị sự chênh lệch tích lũy giữa mua chủ động và bán chủ động trong một khoảng thời gian (ví dụ: 1 tuần).
- Cách cài đặt: tìm chỉ báo "CVD - Cumulative Volume Delta" trên TradingView, cài đặt "Anchor Period" là Week.
- Khi CVD giảm mạnh, nó cho thấy sự chênh lệch bán chủ động là rất lớn. Quan sát CVD ở những đợt giảm giá sau giúp phát hiện sự suy yếu của lực bán. Nếu giá tạo đáy thấp hơn nhưng mức giảm của CVD không sâu bằng lần trước, đó là tín hiệu phân kỳ tích cực (lực bán yếu đi).

**(Gia sư mở rộng):**
- Nếu Volume Profile cho bạn biết "cuộc chiến" (giao dịch) diễn ra ở đâu, thì CVD cho bạn biết **ai đang thắng trong cuộc chiến đó** (phe mua hay phe bán chủ động) và sức mạnh của họ thay đổi ra sao theo thời gian.
- CVD là một công cụ mạnh mẽ giúp bạn "nhìn thấy" nỗ lực của các "tay to" ngay cả khi giá chưa biến động nhiều. Sự suy yếu của đà giảm trên CVD thường là tín hiệu sớm cho một sự đảo chiều tăng tiềm năng.

**Câu hỏi tự kiểm tra:**
Hiện tượng “phân kỳ” giữa giá đáy sau thấp hơn và mức giảm của CVD ít hơn cho chúng ta biết điều gì?

**Key takeaway:** CVD giúp đo lường và trực quan hóa nỗ lực của phe mua và phe bán chủ động, cung cấp một lớp tín hiệu xác nhận hoặc cảnh báo sớm mạnh mẽ.

---

### 8. `[01:10:43]` Phân tích mã SHS - Nhận diện vùng phân phối

**Nội dung giáo viên giảng:**
- Sau một nhịp giảm, SHS xuất hiện nhịp phục hồi. Tuy nhiên, phân tích volume cho thấy đây **không phải là tích lũy (Accumulation) mà là phân phối (Distribution).**
- Bằng chứng:
  - Không hề có Stopping Volume ở đáy. Không có người mua lớn nào nhảy vào.
  - Các nến tăng (phục hồi) đều có volume rất lớn, cho thấy phe bán đang lợi dụng nhịp tăng để xả hàng.
  - Volume tập trung ở các vùng giá cao của đợt phục hồi.
- Kết luận: Đây là một vùng phân phối. Nhịp tăng chỉ là tạm thời và khả năng rất cao giá sẽ sập xuống tiếp. Đây không phải là Spring.

**(Gia sư mở rộng):**
- Đây là một minh họa hoàn hảo cho sự khác biệt giữa “nhìn hình” và “đọc vị”. Nếu chỉ nhìn vào mô hình giá (hình chữ V, đáy nhọn), bạn sẽ thấy một cơ hội mua. Nhưng volume đã "tố cáo" hành vi của dòng tiền: đó là sự phân phối, không phải tích lũy.
- Luôn nhớ quy tắc: "Volume xác nhận hoặc bác bỏ cấu trúc giá". Một Spring đúng nghĩa (Spring in Phase C) bắt buộc phải có sự kiện "hấp thụ" (volume lớn) trước đó và sau đó là quá trình test lại với volume thấp. Ở SHS, tất cả đều ngược lại.

**Câu hỏi tự kiểm tra:**
Dấu hiệu volume nào quan trọng nhất để phân biệt một đáy là “Spring” thật và một đáy là “bẫy tăng” trong vùng phân phối?

**Key takeaway:** Giá tăng không đi kèm chất lượng. Đừng để những cây nến xanh đẹp đánh lừa bạn; hãy luôn hỏi dòng tiền đã làm gì ở phía sau chúng.

---

### 9. `[01:20:31]` Phân tích mã FPT

**Nội dung giáo viên giảng:**
- Khung tuần: FPT đã có một sóng tăng khủng khiếp (gấp 6 lần) và hiện tại có dấu hiệu suy giảm mạnh. Các vùng giao dịch lớn (High Volume Node) tập trung ở phía trên.
- Khung ngày: Xuất hiện một nhịp sập mạnh (break the ice) và sau đó hồi phục.
- Có 2 kịch bản:
  1. **Phân phối:** Vùng đi ngang nhỏ là phân phối. Cú hồi phục hiện tại chỉ là Upthrust After Distribution và giá sẽ còn giảm sâu hơn.
  2. **Tích lũy:** Đây là một cú rũ hàng mạnh tay (Spring). Nếu vậy, sau đó giá phải đi ngang tích lũy với volume thấp, rồi bứt phá lên trên vùng kháng cự.
- Hiện tại chưa đủ dữ liệu để kết luận. Tốt nhất là **đứng ngoài quan sát**. Nếu lỡ mua rồi, phải đặt cảnh báo nếu giá gãy cây nến xanh phá vỡ gần nhất.

**(Gia sư mở rộng):**
- Lúc này, thị trường đang “chưa ngã ngũ”. Việc lao vào lúc này chính là đánh bạc, vì xác suất 50-50. Việc đưa ra hai kịch bản rõ ràng và chờ đợi thị trường tự xác nhận là phong thái của một tay chơi chuyên nghiệp.
- Quan điểm quản lý vị thế đối với người đã lỡ mua (bán nếu gãy hỗ trợ) là cực kỳ quan trọng. Đừng bao giờ "gồng lỗ" với hy vọng mơ hồ.

**Câu hỏi tự kiểm tra:**
Để kịch bản “tích lũy” ở FPT có xác suất xảy ra cao hơn, bạn cần thấy những bằng chứng nào về giá và khối lượng?

**Key takeaway:** Khi thị trường đang ở ngã ba đường, hãy khoanh tay đứng nhìn. Đừng cố gắng trở thành người hùng dự đoán tương lai, hãy là người khôn ngoan chờ đợi sự xác nhận.

---

### 10. `[01:32:03]` Phân tích mã Vinhomes (VHM)

**Nội dung giáo viên giảng:**
- Vốn hóa lớn, đang ở vùng đỉnh lịch sử. Tâm lý "lạnh ít, dữ nhiều".
- Trên khung ngày, xuất hiện nhiều tín hiệu phân phối rất rõ ràng: các cây nến có Stopping Volume, các cây nến tăng nhưng đóng cửa thấp với volume lớn.
- Phân tích Footprint cho thấy lực bán chủ động rất lớn tập trung ở vùng giá đỉnh.
- Kết luận: Khả năng phân phối ở vùng đỉnh này là rất cao. Tuy là cổ phiếu cơ bản tốt, nhưng về mặt kỹ thuật, rủi ro giảm giá là lớn. Không có lý do kỹ thuật nào để mua vào lúc này.

**(Gia sư mở rộng):**
- Một cổ phiếu tốt (VHM) và một điểm mua tốt là hai khái niệm hoàn toàn khác nhau. Bạn có thể mua cổ phiếu của một công ty tuyệt vời nhất thế giới, nhưng nếu mua không đúng thời điểm (đúng lúc các tay to đang phân phối), bạn vẫn có thể thua lỗ.
- Hành vi phân phối này thường đi kèm với tin tức tốt. Hãy tập thói quen "mua tin đồn, bán sự thật" của các "cá mập".

**Câu hỏi tự kiểm tra:**
Ba bằng chứng kỹ thuật rõ ràng nhất cho thấy VHM đang trong vùng phân phối đỉnh là gì?

**Key takeaway:** Phân tích kỹ thuật (phân phối) có thể cảnh báo bạn sớm hơn phân tích cơ bản (tin tốt) về một đợt giảm giá sắp tới.

---

### 11. `[01:41:35]` Giải thích chỉ báo Volume nhiều màu (VSA)

**Nội dung giáo viên giảng:**
- Chỉ báo volume nhiều màu thực chất không khác gì volume thanh bình thường. Nó chỉ tô màu các cột volume để dễ nhận diện sự bất thường hơn.
- Màu tím là volume cao nhất, sau đó là đỏ, cam, xanh lam, và cuối cùng là màu xám cho volume thấp nhất.
- Mục đích duy nhất là trực quan hóa: làm nổi bật những cột volume "khủng" so với các cột bên cạnh để người dùng nhanh chóng nhận ra tín hiệu bất thường.

**(Gia sư mở rộng):**
- Đây chỉ là công cụ hỗ trợ thị giác. Đừng "tôn thờ" nó. Việc một cây nến có màu tím không tự động có nghĩa là tín hiệu xấu hay tốt. NÓ CHỈ THÔNG BÁO RẰNG "CÓ CHUYỆN GÌ ĐÓ BẤT THƯỜNG XẢY RA". Nhiệm vụ của bạn là phải điều tra, phân tích xem sự bất thường đó là gì: dấu hiệu sức mạnh hay dấu hiệu suy yếu.

**Câu hỏi tự kiểm tra:**
Khi một cây nến hiện lên với volume màu tím (cao nhất), hành động đầu tiên của bạn là gì?

**Key takeaway:** Chỉ báo chỉ là công cụ trực quan. Đừng để màu sắc quyết định lệnh giao dịch; hãy để tư duy phản biện của bạn làm điều đó.

---

### 12. `[01:43:31]` Hướng dẫn lộ trình phân tích và câu hỏi về công cụ VN Order Flow

**Nội dung giáo viên giảng:**
- VN Order Flow là công cụ nội bộ, hiện tại vẫn đang được chia sẻ miễn phí cho học viên và chưa có kế hoạch thu phí. Nếu sau này server quá tải cần nâng cấp, sẽ có chính sách ưu đãi lớn cho học viên.
- Về quy trình phân tích chuẩn, giảng viên đã hướng dẫn rất kỹ trong **buổi học số 8**, gồm các bước: tìm mã từ QMV Monitor -> kiểm tra Volume Profile -> POC -> đưa ra quyết định.
- Do thời gian có hạn, giảng viên khuyên học viên xem lại buổi số 8 và nếu có thắc mắc cụ thể thì hỏi trực tiếp trên group.

**(Gia sư mở rộng):**
- Đây là một nguyên tắc học tập quan trọng: hãy cố gắng tự nghiền ngẫm tài liệu trước, xác định chính xác điểm mình bị "tắc", rồi hãy hỏi. Điều này giúp cả người hỏi và người trả lời đều hiệu quả hơn.
- Lộ trình phân tích trong một hệ thống giao dịch bài bản là một chuỗi các bước lặp đi lặp lại. Mục tiêu là biến nó thành phản xạ tự nhiên.

**Câu hỏi tự kiểm tra:**
Hãy liệt kê 3 bước cốt lõi trong lộ trình phân tích một mã cổ phiếu được giới thiệu trong khóa học KT07?

**Key takeaway:** Nắm vững quy trình là chìa khóa của sự nhất quán. Hãy dành thời gian xem lại bài giảng và thực hành nó một cách có kỷ luật.

---

### 13. `[01:47:15]` Phân tích mã VCB

**Nội dung giáo viên giảng:**
- VCB cũng xuất hiện các cây nến tăng mạnh với volume cực lớn ở vùng đỉnh, là dấu hiệu của **tái phân phối**.
- Hành vi giá cho thấy người bán ở vùng cao rất sốt ruột, họ không chờ giá lên lại đỉnh cũ mà sẵn sàng bán ở những mức thấp hơn ngay khi giá vừa hồi phục.
- Dù là cổ phiếu ngân hàng đầu ngành, có vốn nhà nước lớn và nhiều quỹ quan tâm (nên khó giảm sâu như cổ phiếu thao túng), nhưng vùng này vẫn rất nguy hiểm.
- Ví dụ từ SSI: Kết quả kinh doanh quý 3/2015 là kỷ lục, nhưng đó cũng chính là lúc các "tay to" lợi dụng tin tốt để phân phối mạnh nhất.

**(Gia sư mở rộng):**
- Tin tức tốt là "bình phong" hoàn hảo nhất cho việc phân phối. Khi một cổ phiếu công bố KQKD vượt kỳ vọng, nhà đầu tư nhỏ lẻ thường hưng phấn mua vào, và đó chính là lúc "cá mập" có thanh khoản để bán ra số lượng lớn.
- Nguyên tắc bất di bất dịch: Hãy giao dịch theo những gì bạn **thấy** trên biểu đồ (cấu trúc, hành vi dòng tiền), đừng giao dịch theo những gì bạn **nghĩ** (tin tức, hy vọng).

**Câu hỏi tự kiểm tra:**
Tín hiệu nào trên biểu đồ VCB cho thấy phe bán đang "sốt ruột" muốn thoát hàng?

**Key takeaway:** Hãy luôn hoài nghi những nhịp tăng ở vùng đỉnh, đặc biệt khi chúng đi kèm với tin tức tốt và khối lượng giao dịch đột biến.

---

### 14. `[01:56:03]` Cách kết hợp Ichimoku (KT06) và Wyckoff (KT07)

**Nội dung giáo viên giảng:**
- Ichimoku và Wyckoff bổ trợ cho nhau rất tốt.
- **Ichimoku** là hệ thống theo xu hướng, cho góc nhìn trực quan, bắt được các xu hướng lớn. Tín hiệu Mua/Bán thường rất trễ (khi Tenkan cắt Kijun, Chikou cắt giá, giá vượt Kumo).
- **Wyckoff** là hệ thống phân tích cấu trúc và hành vi dòng tiền, cho phép phát hiện sớm hơn các pha tích lũy/phân phối và đưa ra quyết định sớm hơn.
- Kết hợp cả hai: Dùng Wyckoff để phát hiện sớm sự thay đổi hành vi (tích lũy) và Ichimoku để xác nhận xu hướng đã thực sự bắt đầu, qua đó tăng độ chính xác, vào lệnh hiệu quả và thoát lệnh kịp thời hơn.

**(Gia sư mở rộng):**
- Hãy hình dung bạn đang lái xe. Wyckoff giống như **radar** giúp bạn phát hiện sớm các chướng ngại vật hoặc khúc cua từ xa. Ichimoku giống như **hệ thống dẫn đường** giúp bạn đi đúng làn đường và chỉ báo khi nào nên rẽ.
- Dùng Wyckoff để "đọc vị" các pha A, B, C, D giúp bạn tìm ra "vùng giá hấp dẫn". Dùng tín hiệu của Ichimoku (giá vượt Kumo, Tenkan cắt Kijun) để bóp cò, xác nhận rằng xu hướng đã thực sự thay đổi.

**Câu hỏi tự kiểm tra:**
Mô tả một kịch bản kết hợp lý tưởng giữa Wyckoff và Ichimoku để mua vào.

**Key takeaway:** Kết hợp sự thấu hiểu (Wyckoff) và sự xác nhận (Ichimoku). Đừng dùng chúng để đối chọi nhau, hãy dùng chúng để cùng kể một câu chuyện.

---

### 15. `[02:02:05]` Phân tích mã SHB

**Nội dung giáo viên giảng:**
- SHB có hành vi biến động mạnh, giống nhóm chứng khoán hơn là ngân hàng.
- Áp dụng Ichimoku và Wyckoff cùng lúc, thấy rõ: SHB đã phân phối ở đỉnh, sập xuống dưới mây Kumo. Giá vẫn nằm dưới mây, Tenkan nằm dưới Kijun.
- Chưa có dấu hiệu thay đổi hành vi hay tích lũy. Giá cần một giai đoạn rập rình dưới mây, sau đó mới leo lên và xác nhận thì mới an toàn để vào lệnh.

**(Gia sư mở rộng):**
- Khi cả hai hệ thống phân tích đều cho cùng một kết luận (“chưa có tín hiệu mua”), mức độ tin cậy của kết luận đó là rất cao. Đây là lúc kiên nhẫn là một lợi thế cạnh tranh cực lớn.
- Đừng vội vàng "thử vận may" với một cổ phiếu chỉ vì nó đã giảm sâu. Giảm sâu không phải là lý do để mua. Cần có một cấu trúc kỹ thuật ủng hộ.

**Câu hỏi tự kiểm tra:**
Dấu hiệu đầu tiên trên biểu đồ Ichimoku của SHB cho thấy xu hướng giảm đang yếu đi và có thể chuyển sang đi ngang là gì?

**Key takeaway:** Kiên nhẫn chờ đợi sự kết thúc của một quá trình (giảm giá) và sự khởi đầu của một quá trình mới (tích lũy) là chìa khóa để giao dịch thuận theo dòng tiền lớn.

---

### 16. `[02:05:14]` Phân tích mã KLB

**Nội dung giáo viên giảng:**
- KLB có tính chu kỳ rõ rệt: Tăng mạnh -> sập về vùng cũ -> Tích lũy -> Tăng mạnh.
- Phân tích Wyckoff: Nhịp tăng cuối cùng có dấu hiệu phân phối rất rõ (volume lớn ở vùng giá cao). Sau đó là một pha sập mạnh khỏi vùng phân phối.
- Nhịp hồi phục hiện tại có volume rất thấp. Khi giá chạm vùng kháng cự gần, volume bán lại tăng lên. Điều này cho thấy người bán không còn chờ giá lên cao như trước, họ sẵn sàng bán ở mức giá thấp hơn.
- Kết luận: Đây là hành vi của phân phối. Rủi ro khi mua ở đây là rất lớn vì giá có thể đang ở đỉnh của một nhịp tăng và sắp bước vào một pha giảm dài hạn.

**(Gia sư mở rộng):**
- Hành vi “chấp nhận bán ở giá thấp hơn” là một manh mối rất tinh tế. Nó cho thấy sự cấp bách của phe bán, một đặc điểm của phân phối. Phe tích lũy thì ngược lại, họ thường bình tĩnh, mua gom ở các vùng giá thấp và không vội vàng đẩy giá lên.
- Mua tại đây là hành vi "FOMO" cực kỳ nguy hiểm, vì bạn đang mua vào đúng lúc phe "cá mập" đang rời bữa tiệc.

**Câu hỏi tự kiểm tra:**
Bằng chứng nào trên biểu đồ KLB cho thấy phe bán đang trở nên "cấp bách" hơn?

**Key takeaway:** Phân biệt sự bình tĩnh của phe tích lũy và sự cấp bách của phe phân phối là kỹ năng "đọc vị" dòng tiền ở đẳng cấp cao.

---

### 17. `[02:10:50]` Phân tích mã DPM và Vinamilk (VNM)

**Nội dung giáo viên giảng:**
- **Vinamilk (VNM):** Có vẻ đang ở cuối giai đoạn tái tích lũy. Dấu hiệu tích cực: Stopping Volume ở vùng thấp, volume thấp khi hồi lên, không có phân phối ở vùng cao. Ichimoku cũng cho tín hiệu ủng hộ (Mây chuyển xanh, giá vượt Kumo, Tenkan cắt Kijun). Cần thêm thời gian để hấp thụ lực bán và bứt phá.
- **DPM (Đạm Phú Mỹ):** Rất khác. Đang có vùng phân phối rất lớn ở phía trên. Hiện tại, giá đang hồi phục chạm vào vùng kháng cự là mây Kumo đang dày và đỏ. Cả Wyckoff và Ichimoku đều không ủng hộ việc mua vào lúc này. Cần một quá trình tích lũy dài và rõ ràng hơn mới có thể xem xét.

**(Gia sư mở rộng):**
- So sánh VNM và DPM là một bài học tuyệt vời. Cả hai đều đã giảm từ đỉnh, nhưng cấu trúc và hành vi dòng tiền hiện tại hoàn toàn khác nhau: một bên đang cho thấy nỗ lực của phe mua (hấp thụ), một bên vẫn đang bị kiểm soát bởi phe bán.
- Đừng bao giờ mua một cổ phiếu chỉ vì nó "rẻ" hoặc "đã giảm nhiều". Hãy mua khi nó bắt đầu cho thấy dấu hiệu của sức mạnh (VNM) và tuyệt đối tránh khi nó chưa chứng minh được điều đó (DPM).

**Câu hỏi tự kiểm tra:**
Hai điểm khác biệt quan trọng nhất về phân tích Wyckoff giữa VNM và DPM ở thời điểm hiện tại là gì?

**Key takeaway:** Cùng một bối cảnh giảm từ đỉnh, nhưng biểu đồ sẽ kể những câu chuyện khác nhau. Nhiệm vụ của bạn là đọc đúng câu chuyện của từng mã, không áp đặt.

---

### 18. `[02:17:02]` Tổng kết và kết thúc

**Nội dung giáo viên giảng:**
- Buổi học đã trả lời rất nhiều câu hỏi. Những thắc mắc còn lại, học viên tiếp tục trao đổi trên group hoặc có thể inbox riêng.
- Sau khi room đóng, mọi người vẫn có thể inbox trao đổi với giảng viên.
- Chúc mọi người ngủ ngon và ngày mai giao dịch thành công.

**Key takeaway:** Hành trình học tập là liên tục. Hãy tận dụng cộng đồng và giảng viên ngay cả khi khóa học đã kết thúc.

---

## TỔNG KẾT BÀI HỌC
- Cốt lõi của VSA/Wyckoff là phân tích mối quan hệ giữa nỗ lực (volume) và kết quả (spread của nến) để xác định sức mạnh thực sự của cung và cầu.
- "Bất thường" chính là tín hiệu. Các cặp đôi quan trọng cần ghi nhớ: nến dài - volume nhỏ (yếu), nến ngắn - volume lớn (lực cản), nến tăng mạnh - volume cực lớn ở đỉnh (phân phối).
- Luôn phân tích đa khung thời gian. Khung lớn vẽ bối cảnh (bức tranh toàn cảnh), khung nhỏ tìm điểm vào chi tiết.
- Trong giao dịch, quản trị rủi ro (chia vốn 3 lần, cắt lỗ khi cấu trúc gãy) quan trọng hơn việc dự đoán chính xác đỉnh/đáy.
- Tin tức tốt ở vùng đỉnh thường là "bình phong" cho các hoạt động phân phối của dòng tiền lớn.
- Kết hợp Wyckoff (đọc vị hành vi) và Ichimoku (xác nhận xu hướng) tạo ra một hệ thống phân tích mạnh mẽ, giảm thiểu sai lầm và tăng lợi thế.
- Tính kiên nhẫn là một lợi thế cạnh tranh. Chờ đợi thị trường tự xác nhận kịch bản của bạn thay vì lao vào đặt cược.
- Đừng để màu sắc hay các chỉ báo quyết định thay bạn. Hãy luôn đặt câu hỏi "câu chuyện đằng sau cây nến này là gì?".

## THUẬT NGỮ
- **VSA / VPA:** Phân tích Khối lượng và Chênh lệch giá (Volume Spread Analysis / Volume Price Analysis).
- **Wyckoff:** Phương pháp phân tích kỹ thuật dựa trên việc xác định các pha tích lũy, phân phối và hành vi của "hợp đồng thông minh" (composite operator).
- **Ichimoku:** Hệ thống chỉ báo toàn diện xác định xu hướng, hỗ trợ và kháng cự.
- **Spread:** Biên độ dao động của một cây nến (từ đáy đến đỉnh).
- **SMA 20 của volume:** Đường trung bình động đơn giản 20 phiên của khối lượng giao dịch.
- **Stopping Volume:** Cây nến có khối lượng cực lớn, thường xuất hiện ở cuối xu hướng, báo hiệu một lực lượng lớn đang vào cuộc ngược với xu hướng.
- **Cạn cung / Cạn cầu:** Trạng thái khi khối lượng giao dịch giảm cực thấp trong một đợt điều chỉnh/hồi phục, cho thấy phe đối lập không còn hứng thú giao dịch.
- **POC (Point of Control):** Mức giá có khối lượng giao dịch lớn nhất trong một khoảng thời gian (trên Volume Profile).
- **Footprint:** Biểu đồ thể hiện chi tiết khối lượng mua chủ động và bán chủ động tại từng mức giá.
- **CVD (Cumulative Volume Delta):** Chỉ báo hiển thị tổng tích lũy của sự chênh lệch giữa khối lượng mua chủ động và bán chủ động.
- **Spring:** Cú giảm "rũ hàng" cuối cùng trong pha C của sơ đồ tích lũy Wyckoff, thường phá đáy trước đó với khối lượng lớn rồi bật lên nhanh chóng.
- **Upthrust After Distribution (UTAD):** Cú tăng "bẫy" cuối cùng trong vùng phân phối, thường phá đỉnh trước đó với khối lượng thấp rồi sập xuống.
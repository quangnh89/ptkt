## Thông tin chung
- Tên bài học: Trading hạ giá vốn và quản lý vị thế
- Giảng viên: Đức Lê
- Tổng thời lượng: ~2:54:42
- Mục tiêu bài học: Giúp người học hiểu rõ bản chất của việc "trading để hạ giá vốn" (cost basis reduction), phân biệt nó với "rebalancing", và xây dựng tư duy quản lý vị thế như một tổ chức, kết hợp phân tích kỹ thuật với Volume Profile và Footprint để tối ưu hóa hiệu suất đầu tư dài hạn.
- Tóm tắt nội dung: Quang Nguyễn


---

## PHẦN 1 – MỤC LỤC THEO THỜI GIAN

1. `[0:00:00]` Thao tác biểu đồ nhanh
2. `[0:04:56]` Phân biệt "Rebalancing" và "Trading hạ giá vốn"
3. `[0:10:57]` Mục tiêu & Tư duy cốt lõi: Quản lý vị thế, không gồng lỗ
4. `[0:20:45]` Cái bẫy "Trung bình giá xuống" (DCA down)
5. `[0:24:31]` Bài học từ các case study thua lỗ
6. `[0:28:26]` Chiến lược cốt lõi: Phân chia vị thế (Core vs Trading)
7. `[0:32:31]` Nguyên tắc "Chỉ đánh Core ở vùng nền giá"
8. `[0:34:58]` Hiểu đúng cơ chế "Cá mập bảo vệ vị thế"
9. `[0:39:50]` Công cụ 1: Volume Profile – Xác định vùng giá trị
10. `[0:49:00]` Hành động trong vùng Trading Range
11. `[0:52:15]` Case Study: Phân tích cổ phiếu SAB (Sabeco)
12. `[0:54:46]` Case Study: Phân tích cổ phiếu FPT
13. `[1:03:01]` Kỹ thuật phân tích từng nhịp sóng bằng Volume Profile
14. `[1:09:06]` Vận dụng quy tắc Value Area trong Trading Range
15. `[1:10:21]` Case Study: Phân tích cổ phiếu Vinamilk (VNM)
16. `[1:22:31]` Case Study: Phân tích cổ phiếu Sabeco (SAB)
17. `[1:31:03]` Case Study: Phân tích cổ phiếu DGC (Đức Giang)
18. `[1:42:36]` Công cụ 2: Footprint Chart – Đọc dòng tiền chi tiết
19. `[1:51:43]` Mất cân bằng xếp chồng (Stacked Imbalance) & Ứng dụng
20. `[1:53:08]` Phân kỳ Delta và Giao dịch chưa hoàn tất (Unfinished Business)
21. `[1:58:25]` Case Study Thực hành: Phân tích và lên kịch bản giao dịch với HPG (Hòa Phát)
22. `[2:09:02]` Luôn chuẩn bị đa kịch bản và Quản trị rủi ro (Stop-loss)
23. `[2:10:27]` Tổng kết bài học: Tư duy tổ chức -> Kỹ thuật -> Thực hành
24. `[2:11:31]` Hỏi đáp (Q&A)

---

## PHẦN 2 – GIA SƯ GIẢI THÍCH CHUYÊN SÂU

### `[0:00:00]` Thao tác biểu đồ nhanh

**Nội dung giáo viên giảng:**
- **Điều chỉnh trục Y (Giá):** Di chuột vào trục giá. Kéo ở giữa để di chuyển đồ thị. Kéo ở phần trên/dưới để phóng to/thu nhỏ nến theo chiều cao.
- **Điều chỉnh trục X (Thời gian):** Tương tự, kéo ở giữa trục thời gian để di chuyển, kéo ở hai đầu để nén/giãn số lượng nến.
- **Phím tắt:** Bấm nút "Auto" để đưa đồ thị về mặc định. Sử dụng phím mũi tên trái/phải để di chuyển từng nến. Giữ `Shift` + mũi tên để di chuyển nhanh 5 nến. Bấm phím `N` để về nến đầu tiên.
- **Zoom tỷ lệ:** Hộp thoại Zoom cho phép phóng to/thu nhỏ theo trục Y với các tỉ lệ có sẵn (50%, 100%, 150%, 200%).

**(Gia sư mở rộng):**
- Việc kéo ở hai đầu trục giá (Y) thực chất là thay đổi tỷ lệ hiển thị của biểu đồ, không làm thay đổi dữ liệu giá gốc. Nó giúp bạn nhìn rõ hơn các cây nến nhỏ khi thị trường sideway hoặc ngược lại.
- Hãy tập sử dụng thuần thục phím tắt thay vì dùng chuột kéo thả, nó sẽ giúp bạn phân tích nhanh hơn rất nhiều, đặc biệt là khi cần rà soát lịch sử giá.

**Câu hỏi tự kiểm tra:** Làm thế nào để di chuyển biểu đồ sang trái nhanh 10 cây nến mà không cần dùng chuột?

**Key takeaway:** Thuần thục phím tắt và thao tác biểu đồ là bước cơ bản nhất nhưng cực kỳ quan trọng để phân tích kỹ thuật hiệu quả.

### `[0:04:56]` Phân biệt "Rebalancing" và "Trading hạ giá vốn"

**Nội dung giáo viên giảng:**
- **Rebalancing (Tái cân bằng):** Là hành động của một quỹ đầu tư nhằm đưa tỷ trọng các tài sản trong danh mục về đúng mục tiêu ban đầu. Ví dụ, quỹ có mục tiêu 50% cổ phiếu A và 50% trái phiếu B. Khi cổ phiếu A tăng mạnh, tỷ trọng thay đổi (ví dụ 75/50), quỹ sẽ bán bớt cổ phiếu A và mua thêm trái phiếu B để đưa về cân bằng.
- **Trading hạ giá vốn (Cost Basis Reduction):** Chúng ta đã nắm giữ một mã cổ phiếu với giá vốn ban đầu (ví dụ 50.000 đồng/cp). Lợi dụng nhịp tăng lên đỉnh, ta bán bớt một phần. Khi giá điều chỉnh giảm, ta dùng tiền đó mua lại chính cổ phiếu đó. Kết quả: số lượng cổ phiếu nắm giữ không đổi, nhưng giá vốn được kéo xuống thấp hơn (ví dụ còn 45.000 đồng/cp).
- **Sự khác biệt cốt lõi:** Rebalancing là thay đổi cơ cấu tài sản trong danh mục. Trading hạ giá vốn là hành động mua đi bán lại trên cùng một mã để giảm giá vốn mà không thay đổi cơ cấu.

**(Gia sư mở rộng):**
- Instructor nhấn mạnh rằng việc dùng từ nào không quan trọng bằng việc hiểu đúng bản chất. "Trading hạ giá vốn" là một kỹ thuật chủ động, đòi hỏi bạn phải phân tích kỹ thuật để tìm điểm mua/bán, trong khi "Rebalancing" thường mang tính thụ động và theo chu kỳ.
- Hãy hình dung bạn đang "lướt sóng" trên chính con sóng của cổ phiếu mình nắm giữ dài hạn. Bạn vẫn có "core" (phần lõi) nắm giữ lâu dài, nhưng dùng một phần nhỏ hơn để "trading" nhằm cải thiện giá vốn.

**Câu hỏi tự kiểm tra:** Sự khác biệt cốt lõi về mục đích giữa "Rebalancing" và "Trading để hạ giá vốn" là gì?

**Key takeaway:** "Trading hạ giá vốn" là một hành động mang tính kỹ thuật và chủ động, khác hoàn toàn với việc "tái cân bằng danh mục" thụ động của các quỹ.

### `[0:10:57]` Mục tiêu & Tư duy cốt lõi: Quản lý vị thế, không gồng lỗ

**Nội dung giáo viên giảng:**
- Mục tiêu của bài học là chuyển đổi tư duy từ một người "gồng lỗ" (cố giữ cổ phiếu đang thua lỗ với hy vọng về bờ) sang tư duy của một "người quản lý vị thế".
- Chúng ta cần phân biệt rõ ràng hai loại vị thế: **Vị thế gốc (Core/ Long-term)** và **Vị thế trading (Trading position)**. Core là phần nắm giữ dài hạn, còn Trading là phần linh hoạt để vào ra thị trường.
- Triết lý quan trọng: Chỉ mua thêm (nhồi lệnh) khi thị trường đang đi đúng hướng (có lãi), tuyệt đối không nhồi lệnh khi đang thua lỗ (trung bình giá xuống).
- Ông Warren Buffett có câu: "Khi bạn phát hiện ra mình đang ở trong một cái hố, việc đầu tiên cần làm là ngừng đào". Khi thấy sai, hãy dừng ngay việc mua thêm vào.

**(Gia sư mở rộng):**
- Bài học này nhấn mạnh vào kỷ luật và tâm lý. Việc "gồng lỗ" bắt nguồn từ việc chúng ta quá tự tin vào phân tích của mình và không chấp nhận sai lầm. Tư duy "quản lý vị thế" đòi hỏi bạn phải có kế hoạch rõ ràng: đâu là phần vốn bạn "ngủ" cùng doanh nghiệp (Core), đâu là phần vốn bạn "chiến đấu" với thị trường (Trading).
- Hãy coi việc cắt lỗ (stop-loss) như một chi phí của việc kinh doanh, giống như bạn trả tiền thuê mặt bằng vậy. Nó là cần thiết để bạn tồn tại lâu dài.

**Câu hỏi tự kiểm tra:** Theo triết lý của bài giảng, chúng ta chỉ nên mua thêm khi nào?

**Key takeaway:** Hãy là người quản lý vị thế một cách chủ động và kỷ luật, thay vì là một nhà đầu tư thụ động đang "gồng lỗ" với hy vọng.

### `[0:20:45]` Cái bẫy "Trung bình giá xuống" (DCA down)

**Nội dung giáo viên giảng:**
- "Bình quân giá xuống" là hành động mua thêm khi cổ phiếu đang giảm để kéo giá vốn trung bình xuống thấp hơn, với kỳ vọng khi giá hồi phục sẽ nhanh chóng hòa vốn hoặc có lãi.
- Đây là một cái bẫy tâm lý. Khi chúng ta đã phân tích sai, thị trường đang chống lại vị thế của mình, việc mua thêm chỉ làm gia tăng mức độ thua lỗ.
- Nguy hiểm hơn, đôi khi việc trung bình giá thành công một vài lần lại tạo ra một thói quen nguy hiểm, khiến bạn tự tin và "nhồi" thêm vào những lần sau, cho đến khi gặp một sự kiện "thiên nga đen" (black swan) và cháy tài khoản.
- Nhà đầu tư chuyên nghiệp chỉ mua thêm khi giá đang tăng (trung bình giá lên), họ không mua thêm khi giá đang giảm.

**(Gia sư mở rộng):**
- Đây là lỗi tâm lý kinh điển và phổ biến nhất của nhà đầu tư nhỏ lẻ. Về mặt toán học, việc DCA (Trung bình giá) chỉ hiệu quả khi tài sản đó có giá trị nội tại và cuối cùng sẽ tăng trưởng trở lại. Tuy nhiên, bạn không thể biết chắc điều gì sẽ xảy ra. Việc "nhồi" thêm vào mã đang giảm cũng giống như bạn đang cố gắng dập lửa bằng xăng vậy.
- "Thiên nga đen" ở đây là những sự kiện bất ngờ, có tác động cực lớn và chỉ có thể giải thích được sau khi nó đã xảy ra. Một cổ phiếu có thể giảm 90% hoặc về 0.

**Câu hỏi tự kiểm tra:** Tại sao việc "trung bình giá xuống" thành công một vài lần lại được coi là cực kỳ nguy hiểm?

**Key takeaway:** Tuyệt đối tránh xa cái bẫy "trung bình giá xuống". Đây là con đường ngắn nhất dẫn đến thua lỗ nặng nề.

### `[0:24:31]` Bài học từ các case study thua lỗ

**Nội dung giáo viên giảng:**
- **Trường hợp ông Bầu Kiên (ACB):** Khi giá vàng tăng mạnh, ông Kiên dùng đòn bẩy lớn để bán khống (short) với kỳ vọng giá vàng sẽ giảm. Tuy nhiên, giá vàng tiếp tục tăng, ông tiếp tục "trung bình giá" bằng cách bán khống thêm. Hành vi này tương tự như việc mua thêm khi cổ phiếu giảm. Kết quả cuối cùng là thua lỗ không thể xoay sở.
- **Ví dụ minh họa trực quan:** Phân tích một mã cổ phiếu giảm từ vùng giá 76-80 về gần 8 (mất ~90% giá trị). Kéo dài từ 2023 đến 2026 vẫn chưa hồi phục.
- **Trường hợp HDC:** Một cổ phiếu khác cũng có những nhịp tăng tạo niềm tin rồi lại sập xuống. Giá chia tách và giảm xuống chỉ còn 1/3 so với đỉnh. Niềm tin "sắp tăng" hay "nhân 2" của một số nhà đầu tư đã hoàn toàn sai.

**(Gia sư mở rộng):**
- Câu chuyện về Bầu Kiên là một ví dụ kinh điển về việc ngay cả "cá mập" với nguồn lực khổng lồ cũng có thể bị quét sạch nếu đi ngược xu hướng và liên tục nhồi thêm vị thế thua lỗ.
- Điểm mấu chốt ở đây không phải là việc chúng ta phân tích sai, mà là cách chúng ta phản ứng khi biết mình sai. Việc cắt lỗ sớm và chấp nhận sai lầm là dấu hiệu của một trader/nhà đầu tư chuyên nghiệp.

**Câu hỏi tự kiểm tra:** Điểm chung trong cách xử lý vị thế thua lỗ của ông Bầu Kiên và một nhà đầu tư nhỏ lẻ "trung bình giá xuống" là gì?

**Key takeaway:** Thị trường không quan tâm bạn là ai, nó chỉ phản ứng lại hành vi của bạn. Sai lầm trong quản trị rủi ro sẽ dẫn đến hậu quả tương tự cho tất cả mọi người.

### `[0:28:26]` Chiến lược cốt lõi: Phân chia vị thế (Core vs Trading)

**Nội dung giáo viên giảng:**
- Để tránh bẫy "trung bình giá xuống" và tối ưu hóa lợi nhuận, chúng ta phải cơ cấu danh mục thành hai phần rõ ràng cho mỗi cổ phiếu:
    - **Core Position (Vị thế gốc, dài hạn):** Phần này sẽ được giữ rất lâu dài, không chịu tác động bởi các giao động ngắn hạn. Chúng ta không bao giờ thực hiện "trung bình giá xuống" trên phần Core này. Tỷ lệ có thể là 60%, 70% hoặc 80% tùy khẩu vị.
    - **Trading Position (Vị thế giao dịch, linh hoạt):** Phần này dùng để tận dụng các nhịp giao động của thị trường, mua bán chủ động để hạ giá vốn.
- Sau khi phân bổ xong Core vào vùng giá thấp (tích lũy), khi thị trường đi lên, chúng ta sẽ dùng phần Trading để "đánh" tiếp. Khi thị trường lên đến vùng kháng cự, chúng ta sẽ bán phần Trading này ra. Khi giá quay về vùng hỗ trợ, chúng ta mua lại.

**(Gia sư mở rộng):**
- Đây là một chiến lược lai giữa đầu tư giá trị dài hạn và giao dịch chủ động. Nó không chỉ giúp bạn giảm giá vốn mà còn giúp ổn định tâm lý. Bạn biết rằng phần Core của mình đã ở vùng giá an toàn, nên việc trading trở nên nhẹ nhàng và ít áp lực hơn.
- Việc phân bổ này giống như bạn có một đội quân chủ lực (Core) đóng giữ thành trì, và một đội du kích (Trading) liên tục ra vào tập kích. Đội du kích có thua cũng không ảnh hưởng đến sự an toàn của thành trì.

**Câu hỏi tự kiểm tra:** Chức năng chính của "Core Position" và "Trading Position" trong chiến lược này là gì?

**Key takeaway:** Phân chia rạch ròi vốn thành Core và Trading là nền tảng của tư duy quản lý vị thế chuyên nghiệp.

### `[0:32:31]` Nguyên tắc "Chỉ đánh Core ở vùng nền giá"

**Nội dung giáo viên giảng:**
- **Tuyệt đối không phân bổ Core Position khi cổ phiếu đang ở vùng giá cao.** Chúng ta chỉ phân bổ Core vào những cổ phiếu đang hình thành nền giá (tích lũy) ở vùng đáy. Chỉ những cổ phiếu có nền tích lũy kéo dài (nhiều tháng, thậm chí nhiều năm) thì khi bứt phá mới đi được xa và bền vững.
- **Cảnh giác với đáy chữ V:** Những pha phục hồi hình chữ V thường không bền. Thị trường cần thời gian để "xây nền", tức là tích lũy lại. Đáy càng dài thì tiềm năng tăng trưởng càng lớn.
- **Ở vùng giá cao, chúng ta chỉ nên trading.** Cổ phiếu nào không có nền, chúng ta kiên quyết không phân bổ Core. Nếu trading và bị lỗ, phải cắt lỗ ngay.

**(Gia sư mở rộng):**
- "Nền giá" ở đây chính là các pha B trong cấu trúc Wyckoff. Đây là giai đoạn các tổ chức lớn (cá mập) âm thầm gom hàng. Việc mua vào khi nền giá đang hình thành giúp bạn có được mức giá vốn tương đương với "cá mập", tăng tỷ lệ chiến thắng trong dài hạn.
- Tránh FOMO (tâm lý sợ bỏ lỡ) khi thấy cổ phiếu tăng mạnh mà chưa có nền. Lỡ mất cơ hội còn hơn là mất tiền.

**Câu hỏi tự kiểm tra:** Tại sao chúng ta không nên phân bổ vị thế "Core" dài hạn khi cổ phiếu đã tăng lên vùng giá cao?

**Key takeaway:** Core Position chỉ nên được xây dựng trong những vùng nền giá vững chắc sau một thời gian dài tích lũy.

### `[0:34:58]` Hiểu đúng cơ chế "Cá mập bảo vệ vị thế"

**Nội dung giáo viên giảng:**
- Có một quan niệm phổ biến là "cá mập" sẽ bảo vệ vùng giá họ đã mua vào. Thực tế, động lực của họ sâu xa hơn.
- Các quỹ lớn có cổ đông và hội đồng quản trị. Portfolio Manager (PM) có thể bị sa thải nếu hiệu suất (performance) quỹ quá kém. Thậm chí, hội đồng quản trị cũng chịu áp lực từ cổ đông (cổ đông rút vốn là cách sa thải đơn giản nhất).
- Do đó, khi giá về vùng họ đã tính toán là vùng có thể đầu tư dài hạn, họ buộc phải mua vào để bảo vệ hiệu suất quỹ (NAV), tránh bị thua lỗ quá nặng hoặc để cổ đông rút vốn. Đó không hẳn là "bảo vệ" một cách máy móc, mà là hành động để sinh tồn.

**(Gia sư mở rộng):**
- Hiểu được động cơ này sẽ giúp bạn tin tưởng hơn vào các vùng Value Area Low hay POC trên Volume Profile. Đó không chỉ là những con số kỹ thuật, mà phản ánh hành vi của những người chơi lớn trên thị trường, những người có động lực rất lớn để hành động tại các vùng giá quan trọng đó.
- Áp lực từ NAV và dòng tiền rút ra là có thật, nó giải thích tại sao nhiều vùng hỗ trợ trên lý thuyết lại thực sự hoạt động hiệu quả.

**Câu hỏi tự kiểm tra:** Động cơ thực sự và sâu xa nhất khiến các quỹ lớn thường mua đỡ khi giá cổ phiếu về vùng giá họ đã mua là gì?

**Key takeaway:** Hành vi "bảo vệ vị thế" của tổ chức lớn không xuất phát từ lòng tốt mà từ áp lực sinh tồn và hiệu suất.

### `[0:39:50]` Công cụ 1: Volume Profile – Xác định vùng giá trị

**Nội dung giáo viên giảng:**
- Volume Profile là công cụ thể hiện khối lượng giao dịch tại từng mức giá, giúp xác định các vùng quan trọng.
    - **Value Area (VA):** Khu vực tập trung 70% tổng khối lượng giao dịch.
    - **Value Area High (VAH) & Value Area Low (VAL):** Biên trên và dưới của Value Area.
    - **Point of Control (POC):** Mức giá có khối lượng giao dịch lớn nhất.
    - **High Volume Node (HVN):** Vùng giá có khối lượng giao dịch cao. Đây là vùng "thành trì", nơi giao dịch sôi động, thường là hỗ trợ/kháng cự mạnh.
    - **Low Volume Node (LVN):** Vùng giá có khối lượng giao dịch thấp. Đây là "khoảng trống", giá có xu hướng đi rất nhanh qua những vùng này.
- Đặc biệt, các POC chưa được retest (kiểm tra lại) là những nơi rất đáng quan sát.

**(Gia sư mở rộng):**
- Hãy hình dung Volume Profile như một bức ảnh chụp X-quang của thị trường, cho bạn thấy "xương thịt" của cuộc chiến mua bán nằm ở đâu.
- POC là mức giá "công bằng" nhất, nơi mua và bán gặp nhau nhiều nhất. Khi giá quay lại vùng này, nó thường gây ra phản ứng mạnh mẽ (bật lên hoặc bị đẩy xuống). Đây là những level cực kỳ quan trọng để đặt lệnh.
- LVN trái lại, như những khoảng không vô trọng lực. Khi giá rơi vào LVN, nó thường trượt rất nhanh vì không có lực cản giao dịch nào đáng kể. Đừng bao giờ cố gắng "bắt dao rơi" trong một LVN.

**Câu hỏi tự kiểm tra:** Sự khác biệt cơ bản về hành vi giá tại vùng High Volume Node (HVN) và Low Volume Node (LVN) là gì?

**Key takeaway:** Volume Profile giúp chúng ta nhìn thấy "chiến trường" của giá, xác định đâu là thành trì (HVN) và đâu là khoảng trống (LVN).

### `[0:49:00]` Hành động trong vùng Trading Range

**Nội dung giáo viên giảng:**
- Chúng ta không đoán thị trường, mà quan sát và hành động theo phản ứng của giá tại các vùng quan trọng.
- Sử dụng Volume Profile: Quan sát phản ứng của giá tại POC, VAH, VAL. Nếu giá bị từ chối mạnh ở VAH hoặc POC phía trên, đó có thể là điểm bán. Nếu giá bị từ chối ở VAL hoặc POC phía dưới và bật lên, đó có thể là điểm mua.
- Phân tích VN-Index: Giảng viên chỉ ra các dấu hiệu suy yếu khi giá bị POC từ chối và không thể vượt qua. Cảnh báo về việc giá có thể giảm nhanh qua vùng LVN phía dưới do không có lực cản.
- **Nguyên tắc:** Nếu đang có vị thế, có thể tận dụng các nhịp lên xuống này để trading hạ giá vốn (mua ở hỗ trợ, bán ở kháng cự). Nếu chưa có vị thế, không phân bổ Core vào những vùng trading range rập rình, nguy hiểm như thế này.

**(Gia sư mở rộng):**
- Đây là tư duy phản ứng (reactive) thay vì dự đoán (predictive). Thay vì cố gắng đoán xem giá sẽ lên hay xuống, bạn chuẩn bị sẵn các kịch bản (kế hoạch A, kế hoạch B) và chờ giá xác nhận.
- Việc giá không thể giữ được trên POC hoặc một HVN là một tín hiệu rất xấu, cho thấy bên bán đang áp đảo và vùng "thành trì" trước đó giờ đã bị thất thủ.

**Câu hỏi tự kiểm tra:** Khi quan sát một vùng Trading Range, điều gì quan trọng hơn việc dự đoán hướng đi tiếp theo của giá?

**Key takeaway:** Hãy là một người phản ứng chậm rãi nhưng chắc chắn trước các tín hiệu của thị trường, thay vì một người dự đoán nhanh nhưng ẩu.

### `[0:52:15]` Case Study: Phân tích cổ phiếu SAB (Sabeco)

**Nội dung giáo viên giảng:**
- SAB có một vùng tích lũy rất dài, khoảng 2 năm, với Volume Profile hình chữ "D" (volume tập trung ở giữa, loe rộng ở giữa). Đây là dạng tích lũy điển hình.
- Giá tôn trọng các biên của Value Area. Mỗi khi giá chạm VAL (biên dưới) hoặc VAH (biên trên), nó đều có phản ứng rõ ràng (bật lên hoặc bị đẩy xuống).
- Giảng viên chỉ ra các điểm mua tiềm năng ở gần VAL/POC khi giá có phản ứng bật lên. Ngay cả ở vùng giá hiện tại (đã tăng lên một chút so với đáy tích lũy), nếu có tín hiệu tốt vẫn có thể bắt đầu tham gia.

**(Gia sư mở rộng):**
- SAB là một ví dụ đẹp về một pha B của Wyckoff (tích lũy). Dạng Volume Profile chữ "D" (dạng chuông) thường xuất hiện trong các pha tích lũy hoặc phân phối, cho thấy sự cân bằng giữa cung và cầu.
- Khi một cổ phiếu được "cá mập" gom hàng trong một thời gian dài như vậy, đà tăng sau khi bứt phá khỏi nền thường rất mạnh mẽ và bền vững. Đây là kiểu cổ phiếu phù hợp để phân bổ Core Position.

**Câu hỏi tự kiểm tra:** Dạng Volume Profile chữ "D" thường là đặc điểm của giai đoạn nào trên thị trường?

**Key takeaway:** Nền tích lũy càng dài và rõ ràng trên Volume Profile, tiềm năng tăng trưởng sau khi phá vỡ càng lớn.

### `[0:54:46]` Case Study: Phân tích cổ phiếu FPT

**Nội dung giáo viên giảng:**
- Đây là trường hợp ngược lại với SAB: một vùng phân phối. Volume Profile cho thấy sự suy yếu rõ rệt:
    - Volume lớn tập trung ở phía trên của vùng giá đi ngang.
    - Giá có những pha "phá vỡ giả" (Upthrust) lên trên VAH nhưng thất bại và nhanh chóng rơi trở lại.
    - Ban đầu, giá duy trì trên VAH rất lâu. Nhưng sau đó, thời gian giá nằm dưới VAL ngày càng dài hơn, cho thấy lực bán đang mạnh dần lên và lực mua đang yếu đi.
- Kết luận: Đây là một cổ phiếu yếu, chưa đủ điều kiện để vào. Chúng ta cần chờ đợi một quá trình tích lũy mới hình thành rõ ràng trước khi nghĩ đến việc mua vào.

**(Gia sư mở rộng):**
- Đây là một minh họa tuyệt vời cho pha Distribution (phân phối) của Wyckoff. "Cá mập" đang âm thầm bán hàng ra cho đám đông. Các pha Upthrust được tạo ra để thu hút người mua, tạo thanh khoản cho "cá mập" xả hàng.
- Tín hiệu "thời gian nằm dưới VAL nhiều hơn" là một cảnh báo sớm rất quan trọng mà Volume Profile mang lại. Nó cho thấy sự dịch chuyển trong cán cân cung-cầu.

**Câu hỏi tự kiểm tra:** Dấu hiệu nào trên Volume Profile cho thấy một cổ phiếu đang trong giai đoạn phân phối yếu dần?

**Key takeaway:** Nhận biết giai đoạn phân phối quan trọng không kém gì nhận biết giai đoạn tích lũy. Nó giúp bạn tránh xa những cổ phiếu "bẫy".

### `[1:03:01]` Kỹ thuật phân tích từng nhịp sóng bằng Volume Profile

**Nội dung giáo viên giảng:**
- Để phân tích sâu hơn một vùng Trading Range, chúng ta chia nó thành các nhịp sóng nhỏ (legs). Phân tích Volume Profile của riêng từng nhịp tăng và nhịp giảm.
- Phương pháp này cho thấy rõ bản chất của từng con sóng:
    - Trong ví dụ VN-Index, volume của các nhịp tăng (sóng 1, 3) lại tập trung ở phía trên (phân phối).
    - Volume của các nhịp giảm (sóng 2, 4) lại tập trung ở phía trên, còn khi xuống dưới thì volume rất thấp (LVN), cho thấy lực mua ở dưới không đáng kể.
- Việc "bóc tách" này cho phép chúng ta có một cái nhìn đa chiều và thận trọng hơn, thay vì chỉ nhìn vào Volume Profile tổng thể của cả một vùng lớn (có thể gây nhiễu).

**(Gia sư mở rộng):**
- Kỹ thuật này giống như việc bạn soi từng thớ gỗ của một thân cây, thay vì chỉ nhìn vỏ ngoài. Nó cho bạn biết dòng tiền thực sự đã hành động như thế nào trong từng nhịp đẩy lên hay đạp xuống.
- Nếu trong tất cả các nhịp tăng, volume đều tập trung ở đỉnh, và trong tất cả các nhịp giảm, volume đều thấp ở đáy, thì đó là một tín hiệu rất nhất quán của phân phối. Khả năng cao đây chỉ là những pha hồi kỹ thuật trước khi giảm tiếp.

**Câu hỏi tự kiểm tra:** Tại sao việc phân tích Volume Profile cho từng nhịp sóng nhỏ lại cho kết quả chính xác hơn là phân tích cả một vùng lớn?

**Key takeaway:** Kỹ thuật "bóc tách" Volume Profile theo từng nhịp sóng là chìa khóa để "giải phẫu" và hiểu rõ bản chất của một vùng giá đi ngang.

### `[1:09:06]` Vận dụng quy tắc Value Area trong Trading Range

**Nội dung giáo viên giảng:**
- Một quy tắc xác suất cao (80%) trong Trading Range: Khi giá "thò" ra khỏi VA một chút rồi ngay lập tức bị đẩy ngược vào trong, thì có đến 80% khả năng nó sẽ di chuyển sang phía biên đối diện của Value Area.
- Đây chính là nền tảng để chúng ta thực hiện các giao dịch "trading hạ giá vốn" một cách an toàn.
- Cách làm:
    1. **Xác định Trading Range:** Nhận diện vùng đi ngang với VAH và VAL rõ ràng.
    2. **Chờ tín hiệu:** Chờ giá chọc thủng VAL một chút rồi bật lên lại (Spring/Shakeout) hoặc vượt qua VAH rồi sập xuống (Upthrust).
    3. **Vào lệnh ở khung nhỏ:** Sau khi có tín hiệu trên, vào khung thời gian nhỏ hơn (M30) để tìm điểm vào lệnh cụ thể.

**(Gia sư mở rộng):**
- Quy tắc 80% này dựa trên xác suất và hành vi của đám đông. Một cú chọc thủng nhẹ qua VAH mà thất bại thường là một cái bẫy tăng giá, khiến những người mua FOMO bị kẹt và buộc phải bán ra sau đó, tạo lực đẩy giá về phía VAL.
- Đây không phải là một quy tắc cứng nhắc 100%, nhưng nó cung cấp một lợi thế xác suất (edge) rất lớn. Quản trị rủi ro vẫn luôn là yếu tố then chốt.

**Câu hỏi tự kiểm tra:** Quy tắc "80%" của Value Area được ứng dụng như thế nào trong một vùng Trading Range?

**Key takeaway:** Sự thất bại trong việc phá vỡ biên của Value Area thường dẫn đến một sự di chuyển ngược lại về phía biên đối diện.

### `[1:10:21]` Case Study: Phân tích cổ phiếu Vinamilk (VNM)

**Nội dung giáo viên giảng:**
- VNM đang trong một quá trình chuyển đổi hành vi (change of character) sau một thời gian dài giảm giá.
- Các tín hiệu ban đầu cho thấy sự tích lũy đang bắt đầu:
    - Phân tích từng nhịp sóng cho thấy Volume lớn đang dần hình thành ở vùng đáy, trong khi các nhịp hồi lên có volume thấp.
    - Giá bắt đầu phản ứng (bật lên) tại các vùng hỗ trợ như VAL, POC.
- Tuy nhiên, đây mới chỉ là giai đoạn đầu của quá trình tích lũy (chuyển từ pha A sang pha B của Wyckoff). "Cuộc chiến còn kéo dài". Chúng ta nên bắt đầu vào dần dần với số lượng nhỏ bên dưới range, nhưng phải chủ động "trading hạ giá vốn" bằng cách bán ra ở biên trên và mua lại ở biên dưới.
- Việc "mua nhiều" (phân bổ Core mạnh tay) chỉ nên diễn ra ở các giai đoạn sau khi nền tích lũy đã rõ ràng hơn.

**(Gia sư mở rộng):**
- Instructor muốn nhấn mạnh sự khác biệt giữa "bắt đầu có dấu hiệu" và "đã sẵn sàng". Giai đoạn này của VNM là lúc để kiên nhẫn gom hàng từ từ và thực hiện các giao dịch nhỏ để giảm giá vốn, chứ không phải là lúc để "all-in".
- Việc nhận diện pha A (ngừng giảm) và đầu pha B (xây nền) là rất quan trọng. Nó giúp bạn đi trước đám đông một bước, nhưng cũng đòi hỏi sự kiên nhẫn tối đa.

**Câu hỏi tự kiểm tra:** Tại sao không nên vội vàng phân bổ toàn bộ vốn Core ngay khi có những tín hiệu tích lũy đầu tiên như ở VNM?

**Key takeaway:** Quá trình tích lũy là một cuộc chiến kéo dài. Hãy kiên nhẫn, vào vị thế từ từ và tận dụng các nhịp giao động để hạ giá vốn.

### `[1:22:31]` Case Study: Phân tích cổ phiếu Sabeco (SAB)

**Nội dung giáo viên giảng:**
- Phân tích tương tự VNM, SAB cho thấy một quá trình tích lũy rõ ràng và nhất quán hơn qua các nhịp sóng:
    - Volume lớn tập trung ở phần dưới của range.
    - Giá liên tục bị từ chối và bật lên khi chạm VAL và các vùng hỗ trợ, ngay cả khi xuyên qua POC.
- Cuối cùng, giá đã có một cú Spring (phá đáy cũ với volume thấp rồi bật lên) và sau đó là pha tái tích lũy (Re-accumulation) ở phía trên. Đây là vùng rất tốt để bắt đầu phân bổ Core Position một cách nghiêm túc (70%).
- Giảng viên cũng dựa vào các yếu tố cơ bản và câu chuyện về nhóm cổ đông Thái Lan để củng cố niềm tin vào tiềm năng tăng trưởng dài hạn của SAB.

**(Gia sư mở rộng):**
- So sánh với VNM, SAB đang ở giai đoạn chín muồi hơn của quá trình tích lũy. Các tín hiệu kỹ thuật đã rõ ràng và thuyết phục hơn để thực hiện việc phân bổ vốn lớn.
- Việc kết hợp phân tích kỹ thuật với phân tích cơ bản (câu chuyện đầu tư) là một cách tiếp cận toàn diện. Kỹ thuật cho bạn điểm vào lệnh, còn cơ bản cho bạn niềm tin để nắm giữ.

**Câu hỏi tự kiểm tra:** Sự kiện "Spring" trong cấu trúc Wyckoff có ý nghĩa gì và tại sao nó lại là một tín hiệu mua quan trọng?

**Key takeaway:** Khi các tín hiệu tích lũy trên Volume Profile trở nên nhất quán và đi kèm với các sự kiện kỹ thuật như Spring, đó là thời điểm vàng để hành động.

### `[1:31:03]` Case Study: Phân tích cổ phiếu DGC (Đức Giang)

**Nội dung giáo viên giảng:**
- Đây là một case study hoàn hảo về phân phối. Giảng viên chỉ ra tất cả các dấu hiệu của một đỉnh thị trường:
    - Xuất hiện Change of Character (CHoCH) - sự thay đổi hành vi từ tăng sang giảm.
    - Volume Profile dạng "Double Distribution" (phân phối kép).
    - Các nỗ lực tăng giá (Upthrust) đều thất bại và volume tập trung ở vùng giá cao.
    - Giá bị POC đẩy xuống liên tục.
    - Xuất hiện "Break the Ice" - phá vỡ đường hỗ trợ cứng với nến đỏ mạnh, volume lớn.
    - Các nhịp hồi phục sau đó chỉ là những pha "tái phân phối" (Redistribution) với volume tập trung ở phía trên, không có tích lũy ở dưới.
- Kết luận: Rất nguy hiểm để bắt đáy DGC ở giai đoạn này vì chưa có dấu hiệu tích lũy nào. Đây chỉ là những pha hồi kỹ thuật. Cần phải chờ đợi một quá trình tích lũy kéo dài ở phía dưới.

**(Gia sư mở rộng):**
- Đây là một bài giảng mẫu mực về cách đọc biểu đồ Wyckoff. Mỗi sự kiện (PS, BC, AR, ST, SOW, LPSY) đều có thể được ánh xạ vào các hành động giá và volume mà instructor mô tả.
- "Break the Ice" là một khái niệm cực kỳ quan trọng. Nó là sự kiện phá vỡ một vùng hỗ trợ cứng mà trước đó thị trường rất tôn trọng. Nó xác nhận sự thay đổi từ xu hướng tăng/đi ngang sang xu hướng giảm.

**Câu hỏi tự kiểm tra:** Sự kiện "Break the Ice" trong cấu trúc Wyckoff có đặc điểm nhận dạng là gì?

**Key takeaway:** Một cổ phiếu đã trải qua quá trình phân phối kéo dài và có tín hiệu "Break the Ice" là một "vùng cấm" để bắt đáy.

### `[1:42:36]` Công cụ 2: Footprint Chart – Đọc dòng tiền chi tiết

**Nội dung giáo viên giảng:**
- Nếu Volume Profile cho chúng ta biết "trận chiến diễn ra ở đâu", thì Footprint Chart cho chúng ta biết "ai đang thắng" trong từng lát cắt của trận chiến đó.
- Footprint hiển thị khối lượng giao dịch tại mỗi mức giá trong một cây nến, chia thành hai bên:
    - `Bid` (cột bên trái): Khối lượng của người mua chủ động (Aggressive Buyers) - họ sẵn sàng mua theo giá thị trường.
    - `Ask` (cột bên phải): Khối lượng của người bán chủ động (Aggressive Sellers) - họ sẵn sàng bán theo giá thị trường.
- **Cách đọc (đọc chéo):** So sánh khối lượng `Bid` ở một mức giá với khối lượng `Ask` ở mức giá ngay phía trên nó.
    - Nếu `Bid` **lớn hơn** `Ask`: Bên mua đang áp đảo, giá có xu hướng tăng.
    - Nếu `Ask` **lớn hơn** `Bid`: Bên bán đang áp đảo, giá có xu hướng giảm.

**(Gia sư mở rộng):**
- Đây là công cụ đọc "order flow" (dòng lệnh) trực tiếp nhất mà không cần đến bảng điện tử (DOM). Nó cho bạn thấy sự hung hăng của phe nào tại từng thời điểm.
- Hãy tưởng tượng bạn đang xem một trận đấu vật. Volume Profile cho bạn biết khán giả đang tập trung ở đâu, còn Footprint cho bạn thấy từng đòn vật, ai đang đẩy ai, ai đang yếu thế.
- Khi bạn thấy một vùng giá mà `Bid` áp đảo liên tục nhưng giá không thể tăng lên được, đó là dấu hiệu của sự hấp thụ (absorption) - bên bán đang "dội bom" và hấp thụ toàn bộ lực mua. Đây là tín hiệu cực kỳ xấu.

**Câu hỏi tự kiểm tra:** Làm thế nào để so sánh lực mua và lực bán chủ động trên Footprint Chart?

**Key takeaway:** Footprint Chart cho phép chúng ta nhìn thấy sự áp đảo của bên mua hoặc bên bán ở cấp độ chi tiết nhất, từ đó đưa ra quyết định giao dịch nhanh chóng và chính xác.

### `[1:51:43]` Mất cân bằng xếp chồng (Stacked Imbalance) & Ứng dụng

**Nội dung giáo viên giảng:**
- Mất cân bằng xếp chồng (Stacked Imbalance) là hiện tượng ở nhiều mức giá liên tiếp, khối lượng bên `Bid` áp đảo hoàn toàn bên `Ask` (trong xu hướng tăng). Điều này cho thấy lực mua cực kỳ hung hăng, "quét" sạch các lệnh bán.
- Ngược lại, trong xu hướng giảm, `Ask` sẽ áp đảo liên tiếp.
- **Ứng dụng:** Những vùng Stacked Imbalance này thường sẽ trở thành các vùng hỗ trợ/kháng cự mạnh trong tương lai. Khi giá quay lại (retest) vùng này, những người đã lỡ mua (hoặc bán) trước đó sẽ có xu hướng hành động để bảo vệ vị thế hoặc tìm kiếm cơ hội, tạo ra phản ứng giá tại đó.

**(Gia sư mở rộng):**
- Đây là biểu hiện của một bên hoàn toàn mất kiểm soát. Nó tạo ra những "lỗ hổng" thanh khoản trên biểu đồ.
- Hãy nghĩ về Stacked Imbalance như một cuộc tấn công blitzkrieg. Quân đội tấn công nhanh đến mức bỏ lại phía sau những vùng đất chưa được củng cố. Sau đó, họ thường phải quay lại để "dọn dẹp" và thiết lập phòng tuyến tại những vùng chiến lược này.

**Câu hỏi tự kiểm tra:** Điều gì khiến một vùng "Stacked Imbalance" có khả năng trở thành hỗ trợ hoặc kháng cự trong tương lai?

**Key takeaway:** Stacked Imbalance là dấu ấn của dòng tiền lớn. Các vùng này thường là nam châm thu hút giá quay trở lại kiểm tra.

### `[1:53:08]` Phân kỳ Delta và Giao dịch chưa hoàn tất (Unfinished Business)

**Nội dung giáo viên giảng:**
- **Phân kỳ Delta:** So sánh sự thay đổi của Delta (Bid - Ask) tích lũy với diễn biến giá. Nếu giá tạo đáy thấp hơn nhưng Delta lại tạo đáy cao hơn (ít tiêu cực hơn), đó là phân kỳ dương, cho thấy sự hấp thụ và khả năng đảo chiều tăng.
- **Giao dịch chưa hoàn tất (Unfinished Business):** Đây là những vùng giá mà tại đó giao dịch đang diễn ra rất sôi động (volume lớn) nhưng bị gián đoạn bởi một cú đẩy giá bất ngờ.
    - Khi giá bị đẩy xuống nhanh dù lượng mua chủ động (`Bid`) đang rất lớn, rất có thể giá sẽ còn quay lại vùng đó để "hoàn thành nốt công việc" của bên mua.
    - Ứng dụng: Đừng vội vàng "bắt đáy" ngay ở nhịp đầu tiên khi thấy Unfinished Business. Thường sẽ có một nhịp quay lại (retest) vùng đó để cạn cung, và đó mới là điểm vào lệnh an toàn hơn.

**(Gia sư mở rộng):**
- Unfinished Business giống như một cuộc họp bị hoãn giữa chừng vì có hỏa hoạn. Mọi người đều muốn quay lại để giải quyết nốt những vấn đề còn dang dở.
- Sự kết hợp giữa Unfinished Business và hiện tượng "cạn cung" (volume ở đáy 2 thấp hơn hẳn đáy 1) là một setup giao dịch đảo chiều có xác suất thành công rất cao.

**Câu hỏi tự kiểm tra:** Tại sao chúng ta không nên vội mua ngay tại vùng "Unfinished Business" đầu tiên khi giá bắt đầu hồi phục?

**Key takeaway:** Kiên nhẫn chờ đợi tín hiệu "cạn cung" và nhịp retest của "Unfinished Business" sẽ mang lại điểm vào lệnh an toàn hơn nhiều so với việc "bắt dao rơi".

### `[1:58:25]` Case Study Thực hành: Phân tích và lên kịch bản giao dịch với HPG (Hòa Phát)

**Nội dung giáo viên giảng:**
- HPG đang trong một pha phân phối kéo dài với khối lượng lớn, có tín hiệu "Break the Ice" rất rõ ràng. Vì vậy, việc "mua mới" (mở vị thế Core) ở vùng này là rất nguy hiểm.
- **Kịch bản dành cho người đã có hàng sẵn từ vùng giá thấp (có lãi lớn):**
    1.  Dùng phần Trading để tận dụng các nhịp hồi kỹ thuật, mua ở đáy nhỏ và bán ở các vùng kháng cự (POC, VAH cũ).
    2.  Việc này giúp kiếm thêm lợi nhuận và hạ giá vốn cho phần Core nắm giữ.
    3.  **Quy trình vào lệnh chi tiết:** Chờ tín hiệu trên Volume Profile (cạn cung ở đáy 2, volume thấp hơn đáy 1). Vào khung M30 và dùng Footprint để xác nhận: tìm các vùng giá có Stacked Imbalance theo hướng tăng sau khi cung đã cạn.
    4.  **Quản trị rủi ro:** Điểm Stop-loss được đặt ngay dưới đáy của nhịp hồi. Nếu giá sập xuống dưới đó, phải lập tức bán toàn bộ phần vừa mua (sử dụng chính cổ phiếu Core đang nắm giữ để bán).

**(Gia sư mở rộng):**
- Đây là đỉnh cao của sự kết hợp các công cụ. Bạn dùng Volume Profile để xác định bối cảnh lớn (phân phối -> không được mua Core). Bạn dùng Volume Profile ở khung nhỏ để thấy "cạn cung". Bạn dùng Footprint để tìm điểm vào lệnh chính xác.
- Hành động dùng cổ phiếu có sẵn để "cover" cho lệnh mua mới là một kỹ thuật phòng vệ rất tinh tế. Nó biến một giao dịch rủi ro thành một giao dịch có kiểm soát, giúp bạn luôn ở thế chủ động.

**Câu hỏi tự kiểm tra:** Tại sao việc có sẵn cổ phiếu Core lại là một lợi thế lớn khi thực hiện các giao dịch Trading hạ giá vốn trong một xu hướng giảm?

**Key takeaway:** Thành thạo sự kết hợp Volume Profile, Footprint và quản lý vị thế chính là chìa khóa để trading chuyên nghiệp.

### `[2:09:02]` Luôn chuẩn bị đa kịch bản và Quản trị rủi ro (Stop-loss)

**Nội dung giáo viên giảng:**
- Đầu tư tài chính và trading là câu chuyện của xác suất, không có gì là chắc chắn 100%. Luôn có khả năng chúng ta sai.
- Do đó, trước mỗi quyết định, cần phải có ít nhất hai kịch bản (kế hoạch A và kế hoạch B): Nếu giá đi lên, chúng ta làm gì? Nếu giá đi xuống, chúng ta làm gì?
- Việc chuẩn bị trước giúp chúng ta không bị lúng túng và hành động theo cảm xúc khi thị trường biến động.
- Cần có kỷ luật cắt lỗ (stop-loss). Khi giá vi phạm các ngưỡng kỹ thuật quan trọng đã xác định (ví dụ: đáy của nhịp hồi), chúng ta phải thoát lệnh ngay lập tức.

**(Gia sư mở rộng):**
- Đây là sự khác biệt cơ bản giữa một trader chuyên nghiệp và một con bạc. Trader chấp nhận rằng mình sẽ có những lệnh thua, và họ lên kế hoạch cho nó từ trước. Con bạc chỉ nghĩ đến việc thắng.
- Việc đặt mình vào tình huống xấu nhất trước khi vào lệnh là một bài tập tâm lý tuyệt vời. Nó giúp bạn quản lý kỳ vọng và đưa ra mức cắt lỗ hợp lý, không bị chi phối bởi lòng tham hay nỗi sợ hãi.

**Câu hỏi tự kiểm tra:** Tại sao việc vi phạm một vùng đáy quan trọng, dù chỉ một chút, cũng là tín hiệu để chúng ta kích hoạt lệnh cắt lỗ?

**Key takeaway:** Luôn có kế hoạch cho cả kịch bản xấu nhất và đặt lệnh cắt lỗ kỷ luật. Đây là nguyên tắc sống còn.

### `[2:10:27]` Tổng kết bài học: Tư duy tổ chức -> Kỹ thuật -> Thực hành

**Nội dung giáo viên giảng:**
- Ba trụ cột để thành công:
    1.  **Tư duy như tổ chức:** Phân bổ vốn rõ ràng, có chiến lược (Core vs Trading), không gồng lỗ, không trung bình giá xuống.
    2.  **Kiến thức kỹ thuật:** Nắm vững các công cụ đã học (Volume Profile, Footprint, Wyckoff) để đọc hiểu thị trường, biến chúng thành lợi thế.
    3.  **Thực hành liên tục:** Chỉ có luyện tập thường xuyên thì kiến thức mới trở thành kỹ năng.

**(Gia sư mở rộng):**
- Đây là một lộ trình phát triển hoàn chỉnh: Từ tư duy đúng đắn, bạn sẽ học các công cụ phù hợp. Từ công cụ, bạn bắt tay vào thực hành. Và chính thực hành sẽ lại củng cố và làm sâu sắc thêm tư duy ban đầu.
- Ba yếu tố này tạo thành một vòng tròn phát triển liên tục. Nếu thiếu một trong ba, bạn khó có thể tiến xa trên thị trường tài chính.

**Câu hỏi tự kiểm tra:** Ba yếu tố then chốt để chuyển hóa kiến thức thành kỹ năng giao dịch là gì?

**Key takeaway:** Thành công đến từ sự kết hợp của tư duy đúng, kiến thức vững và kỷ luật thực hành.

---

## TỔNG KẾT BÀI HỌC
- Cốt lõi của bài giảng là thay đổi tư duy từ "gồng lỗ và hy vọng" sang "chủ động quản lý vị thế" thông qua việc phân chia vốn thành Core và Trading.
- "Trading hạ giá vốn" (Cost Basis Reduction) là một kỹ thuật chủ động để tối ưu hóa lợi nhuận trên chính cổ phiếu đang nắm giữ, khác biệt hoàn toàn với "Rebalancing" (Tái cân bằng danh mục).
- Bẫy tâm lý nguy hiểm nhất cần tuyệt đối tránh là "trung bình giá xuống" (DCA Down), vì nó có thể dẫn đến cháy tài khoản khi gặp sự kiện "thiên nga đen".
- Chỉ phân bổ vị thế Core dài hạn vào những cổ phiếu đã có nền tích lũy (pha B của Wyckoff) vững chắc, kéo dài hàng tháng đến hàng năm.
- Volume Profile là công cụ tối quan trọng để xác định "chiến trường": đâu là vùng hỗ trợ/kháng cự mạnh (HVN, POC, VA), đâu là "khoảng trống" (LVN) nơi giá dễ trượt nhanh.
- Kỹ thuật "bóc tách" Volume Profile theo từng nhịp sóng cho phép giải phẫu chính xác bản chất của một vùng giá (tích lũy hay phân phối).
- Footprint Chart là công cụ đọc dòng lệnh chi tiết, giúp xác định điểm vào lệnh chính xác bằng cách so sánh lực mua/bán chủ động và nhận biết các vùng mất cân bằng (Imbalance) hoặc cạn cung/cầu.
- Luôn chuẩn bị sẵn các kịch bản ứng phó khác nhau cho mọi tình huống thị trường và đặt lệnh cắt lỗ một cách kỷ luật.

## THUẬT NGỮ
- **Trading hạ giá vốn (Cost Basis Reduction):** Kỹ thuật mua/bán trên cùng một cổ phiếu nhằm kéo giá vốn xuống thấp hơn, không làm thay đổi số lượng cổ phiếu nắm giữ.
- **Rebalancing (Tái cân bằng):** Hành động điều chỉnh tỷ trọng tài sản trong danh mục đầu tư về đúng mục tiêu đã định.
- **Value Area (VA):** Vùng giá chứa 70% tổng khối lượng giao dịch trong một phiên/khoảng thời gian.
- **Point of Control (POC):** Mức giá có khối lượng giao dịch lớn nhất.
- **High Volume Node (HVN):** Vùng giá có khối lượng giao dịch nổi trội. Đây thường là hỗ trợ/kháng cự mạnh.
- **Low Volume Node (LVN):** Vùng giá có khối lượng giao dịch rất thấp. Giá thường đi qua vùng này rất nhanh.
- **Break the Ice:** Sự kiện giá phá vỡ một ngưỡng hỗ trợ/kháng cự cứng với khối lượng lớn, xác nhận sự thay đổi xu hướng.
- **Unfinished Business:** Vùng giá có giao dịch mua/bán sôi động bị gián đoạn đột ngột, có xu hướng thu hút giá quay trở lại để "hoàn thành nốt".
- **Stacked Imbalance:** Chuỗi các mức giá liên tiếp trên Footprint cho thấy lực mua hoặc bán chủ động áp đảo hoàn toàn.

## BÀI TẬP / VIỆC CẦN LÀM
- Buổi học tiếp theo vào tối mai (8 giờ) sẽ có nội dung về "danh mục" và "chiến lược phân bổ của một quỹ".

## TÀI LIỆU THAM KHẢO
- _Không có tài liệu nào được đề cập cụ thể trong buổi học._
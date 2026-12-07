# Ánh xạ phương pháp → nguồn

Mỗi luật nghiệp vụ mà hệ thống cài đặt đều phải trỏ về một dòng cụ thể trong `materials/`.
File này là **hợp đồng** giữa code và giáo trình: khi sửa một con số trong code mà không sửa dòng tương ứng ở đây, nghĩa là đang đi lệch khỏi phương pháp mà không ghi lại.

Quy ước tag nguồn gốc: `AGENTS.md` §4.1. Mọi dữ kiện dưới đây là ✅ **REPO** trừ khi ghi khác.

Viết tắt đường dẫn:

| Viết tắt | Đường dẫn thật |
|---|---|
| `K7` | `materials/kt07/KT07-Phuong-phap-tong-hop.md` |
| `SKILL` | `materials/kt07/ai-assistant/claude-skill/kt07-chart-analyst/SKILL.md` |
| `bai*` | `materials/kt06/bai*.md` |
| `proto/` | `materials/kt06/screener/` |

---

## 1. Bộ lọc sân chơi (gates)

Cài ở `ptkt/decision/gates.py`. Tham số ở `.env` (`MIN_*`).

| Luật | Ngưỡng | Nguồn |
|---|---|---|
| Vốn hoá | > 1.000 tỷ VND — loại mã dễ bị thao túng và penny | `bai7.md:205-207` |
| Giá | > 10.000 VND — loại mã "trà đá" | `bai7.md:209-211` |
| Thanh khoản | GTGD bình quân 20 phiên > 10 tỷ VND, tính bằng `Volume × Price` chứ không chỉ volume | `bai7.md:213-216` |
| Độ dài dữ liệu | ≥ 250 nến D (KT07 cần cửa sổ bối cảnh dài) | `SKILL:45`; prototype chỉ đòi 60 (`proto/ichimoku.py:320`) |
| Khung tuần | Giá đi dưới Tenkan **và** Kijun tuần → tín hiệu ngày "thường giả" | `bai8.md:400-401` |
| Chưa có CHoCH #1 | Không mua | `K7:1798` |
| Nghiêng phân phối / đã Break the Ice / đang markdown | Dừng, không bắt đáy | `K7:1801` |
| Bối cảnh thị trường chung | ~80% biến động cổ phiếu do xu hướng chung; downtrend mạnh thì thu hẹp mua mới | `K7:1548`, `K7:1781` |

⭐ **Vì sao ba gate đầu quan trọng nhất:** áp chúng vào backtest làm drawdown từng giao dịch giảm từ 60–100% xuống 15–26%, SQN hầu hết lên ≥ 2,0 và số mã từ 1.600+ còn **175** (`bai7.md:218-240`).

---

## 2. KT06 — Ichimoku

### 2.1 Năm loại tín hiệu mua

Cài ở `ptkt/kt06/signals.py`. Định nghĩa: `bai7.md:111-132`.

| Mã | Điều kiện | Dòng |
|---|---|---|
| `early` (Mua sớm) | Tenkan cắt lên Kijun **và** Chikou cắt lên giá | `bai7.md:113-116` |
| `KM1` (Mua hoàn hảo) | `early` + giá breakout lên khỏi Kumo **lần đầu** | `bai7.md:118-120` |
| `KM2` | Breakout Kumo → retest Kumo → bật lên lần 2. Tin cậy hơn KM1 | `bai7.md:122-124` |
| `KJ1` | Giá break lên Kijun khi **mây còn ở trên** → retest Kijun → bật lên | `bai7.md:126-128` |
| `KJ2` | Giá **đã trên mây** → break lên Kijun → retest Kijun → bật lên | `bai7.md:130-132` |

❗KJ1/KJ2 là tín hiệu do giảng viên phát triển, **không** có trong Ichimoku cổ điển, và chúng cho kết quả vượt trội (`bai7.md:190-193`). Prototype `proto/ichimoku.py` ⛔ **không cài** cái nào trong số này.

### 2.2 Thứ tự tam hợp chí mạng — bắt buộc

Nguồn: `bai8.md:361-391`, `bai-4.md:53-74`.

```
(Tenkan×Kijun  ∨  Chikou×Giá)  →  Giá×Kumo
         hai cái này có thể đảo       PHẢI sau cùng
```

| Trường hợp | Kết luận | Dòng |
|---|---|---|
| Tenkan×Kijun → Chikou×Giá → Giá×Kumo | ✓ Đúng | `bai8.md:370` |
| Chikou×Giá → Tenkan×Kijun → Giá×Kumo | ✓ Đúng | `bai8.md:371` |
| Giá×Kumo → Tenkan×Kijun → Chikou×Giá | ✗ **giả 99%** | `bai8.md:372` |
| Giá×Kumo + Tenkan×Kijun nhưng Chikou chưa cắt | ✗ Sai | `bai8.md:373` |

Prototype đã enforce đúng tinh thần này (`proto/ichimoku.py:166-224`) nhưng chỉ trả về **lần xuất hiện cuối cùng**; bản mới phải trả về mọi lần để backtest dùng được.

### 2.3 Mười tín hiệu theo thứ tự, và cái nào dùng được

Nguồn: `bai5.md:84-105`.

Thứ tự giảm: Giá×Tenkan → Giá×Kijun → Tenkan×Kijun → Chikou×Giá → Giá×SpanA → SpanA×SpanB → Giá×SpanB → Tenkan×SpanB → Kijun×SpanB → Song song. Tăng thì ngược lại.

| Nhóm | Đánh giá | Dòng |
|---|---|---|
| #1–2 | Nhiễu; #2 chỉ OK nếu có điều kiện đáy | `bai5.md:101-102` |
| #3+4 | Sớm — **BẮT BUỘC** phải có | `bai5.md:103` |
| #7 | Tam hợp (#3+4+7) | `bai5.md:104` |
| #8–10 | Muộn | `bai5.md:105` |

### 2.4 Bốn giai đoạn thị trường

Cài ở `ptkt/kt06/stage.py`. Nguồn: `bai5.md:60-79`.

| Giai đoạn | Đánh giá | Lý do | Dòng |
|---|---|---|---|
| Đáy (San-sen) | **TỐT NHẤT** | ATR thấp → stop nhỏ; full 3 unit OK | `bai5.md:62-66` |
| Tạm nghỉ 1–2 | Tốt | Vào được, kỳ vọng sóng ngắn | `bai5.md:67-70` |
| Tạm nghỉ 3 | **RỦI RO** | "Chỉ cho người nghiện" | `bai5.md:72-74` |
| Đỉnh (Sanzan) | **TRÁNH** | ATR cao → stop lớn, tiềm năng nhỏ, reward/risk kém | `bai5.md:76-78` |

⭐ Chỉ vào lệnh ở giai đoạn đáy làm số giao dịch giảm từ 4.000+ xuống ~25–50 trong 15 năm, win rate 50–70%, expectancy cao nhất 4R+, drawdown cao nhất 26% (`bai7.md:242-274`). Đây là biến có ảnh hưởng lớn thứ hai sau gates.

### 2.5 Điều kiện cần — cấu trúc chuẩn bị và Sakata

Cài ở `ptkt/kt06/structure.py`.

| Luật | Chi tiết | Dòng |
|---|---|---|
| Cấu trúc chuẩn bị | Sóng N → San-Poh → đáy cao hơn. **Perfect**: đáy sau > đáy 1 và cách **≤ 26 phiên**. **OK**: ≥ đáy 1 nhưng > 26 phiên | `bai5.md:115-118` |
| San-Poh hai phạm vi | Hẹp: 3 nến/sóng. Rộng: 3 sóng/trend | `bai5.md:123-126` |
| Mô hình đáy Sakata | 1 trong 4 biến thể Ba Đáy; daily ưu tiên hơn weekly | `bai5.md:111-113` |
| Bốn mô hình tạo đáy | Ba đáy bằng nhau · vai-đầu-vai đảo · hai đáy · ba sóng dào | `bai8.md:766-789` |
| MACD phân kỳ dương | Bonus, không bắt buộc | `bai5.md:120-121` |

### 2.6 Trailing stop

Cài ở `ptkt/decision/targets.py`.

| Luật | Chi tiết | Dòng |
|---|---|---|
| Khi nào **bắt đầu** trailing | Kijun bắt đầu đi lên (không còn ngang), xu hướng đã rõ, giá liên tục được Tenkan/Kijun đỡ | `bai8.md:745-748` |
| ❗Điều kiện cứng | **Tenkan và Kijun đều phải TRÊN Span B** mới bắt đầu trailing | `bai8.md:758` |
| Khi nào **không** trailing | Kijun đi ngang → giữ nguyên stop 2N | `bai8.md:755-757` |
| Ba mức | Mức 1 an toàn: theo Kijun · Mức 2 mạnh: theo Tenkan · Mức 3 yếu: theo Span B | `bai8.md:750-753` |
| Thoát | Đóng dưới trailing stop tương ứng mức | `bai8.md:760-764` |
| Cách kéo cụ thể | Theo Kijun: mỗi ngày đặt lại Sell Stop = Kijun mới. Theo nến: đáy nến breakout − 1 giá; đầu xu hướng cách 2 nến, cuối xu hướng cách 1 nến | `bai6.md:777-791` |

Backtest ba loại trailing: `bai7.md:134-147`, `bai7.md:426-441`.

---

## 3. KT07 — Volume Profile, Wyckoff, VSA, Order Flow

### 3.1 Volume Profile

Cài ở `ptkt/indicators/volume_profile.py`. Nguồn: `K7:462-474`.

| Thành phần | Định nghĩa | Dòng |
|---|---|---|
| POC | Mức giá có tổng khối lượng lớn nhất trong phạm vi; nam châm hút giá; **luôn là vùng hoạt động của tổ chức** | `K7:468` |
| VA | Vùng quanh POC chứa 70–80% tổng khối lượng | `K7:469` |
| VAH / VAL | Biên trên/dưới của VA | `K7:470` |
| HVN | Vùng phình to — "thành trì" của tổ chức; giá đi **chậm** qua | `K7:471` |
| LVN | Vùng lõm, thanh khoản mỏng; giá **trượt rất nhanh** | `K7:472` |
| nPOC | POC cũ mà giá **chưa quay lại chạm**; lần chạm đầu thường bị từ chối mạnh | `K7:473` |
| Developing POC/VA | Đường POC/VAH/VAL thay đổi theo thời gian. VAH và VAL **đi ngang song song lâu** = dòng tiền tổ chức đang tham gia | `K7:474` |

Cài đặt: Rows ≈ 100, VA 70% mặc định (`K7:485`, chốt ở `K7:2117`).

Hình dạng profile — `K7:505-518`:

| Hình | Ý nghĩa | Dòng |
|---|---|---|
| Chữ D | Cân bằng; tương đương **pha B** Wyckoff; đánh reversion hai biên, ⛔ không giao dịch ở giữa | `K7:507` |
| Chữ P | Bụng phình nửa trên; cuối nhịp tăng → thường là **phân phối**; ⛔ không mua ở "vai" | `K7:508`, `K7:515` |
| Chữ b | Bụng phình nửa dưới; sau cú sập → **hấp thụ/tích lũy**; nhưng ⛔ không vội | `K7:509`, `K7:516` |
| Phân phối kép | Hai HVN, eo LVN mỏng ở giữa; ⛔ không đánh chặn đầu ở eo | `K7:510` |

### 3.2 Năm pha Wyckoff tích lũy

Cài ở `ptkt/kt07/wyckoff.py`. Nguồn: `K7:705-793`. Sơ đồ hành động: `K7:720`.

| Pha | Sự kiện | Hành động | Dòng |
|---|---|---|---|
| A — Dừng trend giảm | PS, SC, AR, ST. Kết thúc = CHoCH #1 | ⛔ **KHÔNG mua** — chưa biết là tích lũy hay trạm dừng | `K7:725-738` |
| B — Xây nguyên nhân | UA, ST as SOW. Volume giảm dần, biên độ thu hẹp | ⛔ **KHÔNG giao dịch** — "lò xay thịt của trader thiếu kiên nhẫn" | `K7:740-753` |
| C — Thử nghiệm | Spring / Shakeout / Test. Volume cạn | **POE #1** sau Test thành công | `K7:755-776` |
| D — Bứt phá trong range | SOS/JAC, LPS, BUEC. CHoCH #2 | **POE #2, #3** | `K7:778-787` |
| E — Markup | Ngoài range | Giữ, dời SL | `K7:789-793` |

Tiêu chí nhận diện Phase A chi tiết (bảng): `K7:729-734`. Đáng chú ý: **SC thường đóng cửa xa đáy nến** (bấc dưới dài), ⛔ không phải đóng ở đáy (`K7:732`).

**Spring — 4 tiêu chí, cài ở `ptkt/kt07/wyckoff.py`** (`K7:767-772`):

1. Volume nhỏ so với vùng trước, **hoặc** có stopping volume rồi về trạng thái thanh khoản thấp.
2. Giá **rút lên, chui lại vào trong range**; volume tăng nhẹ khi bật.
3. Nhịp **Test** sau đó: volume nhẹ, thân nến hẹp, có nến cạn cung.
4. ❗**Xác nhận chính thức:** nến xanh **vượt đỉnh cục bộ** của nhịp Test. Thiếu bước này thì **chưa** xác nhận — "vạn sự cụ bị, chỉ khiếm Đông phong" (`K7:772`).

**Schematic #1 vs #2** (`K7:797-802`): #2 **không có Spring**, chiếm khoảng **40%**, và điểm mua khả thi duy nhất là ở **BUEC**.

### 3.3 Tích lũy hay phân phối — bảng 10 tiêu chí

Cài ở `ptkt/kt07/accum_vs_dist.py`. Nguồn: `K7:878-890`.
⚠️ Đây là "chén thánh" của Wyckoff, người học lâu năm vẫn nhầm (`K7:876`) → output phải là **điểm có dấu + từng tiêu chí**, ⛔ không phải một nhãn.

| # | Tiêu chí | Tái tích lũy | Phân phối |
|---|---|---|---|
| 1 | Volume ở nhịp điều chỉnh | Giảm dần, cạn kiệt | Tăng, nổ lớn |
| 2 | Biên độ nhịp điều chỉnh | Hẹp | Rơi biên độ lớn |
| 3 | Kiểu giảm | Từ tốn, "kiểu creek" | Mạnh, dứt khoát |
| 4 | Hình dạng VP của range | Volume dồn **nửa dưới** (b) | Volume dồn **nửa trên** (P) |
| 5 | Delta / màu profile | Mua chủ động ở nửa dưới | Bán chủ động nhiều ở đỉnh |
| 6 | Hành vi phe bán | Bình tĩnh | **Sốt ruột**, bán thấp hơn ngay khi giá hồi |
| 7 | Nến tăng volume đột biến kèm tin tốt ở đỉnh | Không có | Có — "bình phong" để xả |
| 8 | Sự kiện pha C–D | Spring, Test volume thấp, SOS/JAC, BUEC | UTAD, SOW, LPSY, Break the Ice |
| 9 | D-POC / VA | Dời lên theo giá | Không dời, hoặc tụt; thời gian dưới VAL tăng |
| 10 | Đáy nhịp giảm | Có stopping volume / hấp thụ | Không có |

### 3.4 VSA / VPA

Cài ở `ptkt/kt07/vsa.py`.

**Ma trận nỗ lực – kết quả** (`K7:948-951`) — chỉ có hai trạng thái: Xác nhận hoặc Bất thường.

| | Volume thấp | Volume cao |
|---|---|---|
| **Nến rộng** | ⚠️ Bất thường — "kết quả lớn từ nỗ lực nhỏ"; dễ là fakeout | ✅ Xác nhận. ⚠️ Ngoại lệ: nến tăng dài volume **quá lớn ở vùng đỉnh** → Buying Climax |
| **Nến hẹp** | ✅ Xác nhận (yếu). Sau nhịp mạnh: **cạn cung / cạn cầu** | ⚠️ Bất thường — "nỗ lực lớn, kết quả nhỏ"; có **tường** hấp thụ = **Stopping Volume** (đáy) hoặc **Climax** (đỉnh) |

| Luật | Chi tiết | Dòng |
|---|---|---|
| Volume là **tương đối** | ⛔ Không có con số tuyệt đối. So với 5–20 nến trước. SMA20 là neo; ~**2×** SMA20 = cao | `K7:937-940` |
| Nghịch lý màu nến | Ở đỉnh: sức yếu ẩn trong nến **tăng** (SOW). Ở đáy: sức mạnh ẩn trong nến **giảm** (SOS) | `K7:959-964` |
| Công thức nhanh | Volume đột biến + đỉnh cũ = nghi phân phối; volume đột biến + đáy cũ = nghi tích lũy | `K7:966` |
| Stopping Volume | Sau một nhịp **dài** đang chạy đều, đột nhiên volume lớn nhảy vào **ngược chiều** | `K7:972` |
| ⛔ Phân biệt | Nến **bứt phá khỏi trading range** với volume lớn thì **không** gọi là SV | `K7:973` |
| Cạn cung / cạn cầu | Thân ngắn + volume cực nhỏ. **Màu nến không quan trọng, vị trí mới quan trọng** | `K7:979-985` |
| Xác nhận sau test cạn cung | Nến xanh **vượt đỉnh cục bộ** của nhịp test | `K7:986` |
| ❗"Giá giảm + volume thấp" | **Hai nghĩa ngược nhau.** Phân biệt bằng: **đã có CHoCH chưa?** CO chỉ Test khi giá đã đi ngang trong range | `K7:992-997` |
| Sức khoẻ xu hướng | 5 mẫu chuỗi nến: volume tăng dần = khoẻ; đỉnh cao hơn + volume giảm dần = phân kỳ âm | `K7:1001-1007` |

### 3.5 Order Flow

Cài ở `ptkt/data/sources/vnorderflow.py` (nhập liệu tay) + `ptkt/indicators/cvd.py` (proxy).

| Luật | Chi tiết | Dòng |
|---|---|---|
| ❗Quy ước đọc footprint | **Trái (Bid) = bán chủ động, phải (Ask) = mua chủ động.** `bai7.md` của KT07 ghi ngược — đã được chốt lại | `K7:2118` |
| Thứ tự bất biến | Footprint **luôn là bước CUỐI** | `K7:1073-1085` |
| COT | Mức giá cam kết nhiều nhất | `K7:1147-1153` |
| Stacked Imbalance | Mất cân bằng xếp chồng | `K7:1166-1171` |
| Absorption | Vùng hấp thụ | `K7:1179-1187` |
| Cạn kiệt vs tường chặn | Phân biệt để hành động đúng | `K7:1188-1205` |
| CVD | Anchor Period = Week, xem phân kỳ ở khung D/W | `K7:2100` |
| D-POC xác nhận breakout | | `K7:1250-1256` |
| ⛔ Không dùng footprint đơn độc | Case Hoà Phát: có hấp thụ ở đáy nhưng thiếu **vùng tích lũy thật** → người mua thành trapped traders | `K7:1288` |

⚠️ Dữ liệu VNOrderFlow chưa truy cập được (xem `memory/MEMORY.md`). Khi thiếu, CVD tính **proxy từ nến** và báo cáo phải ghi rõ là xấp xỉ.

---

## 4. Quản trị vị thế

### 4.1 Position sizing — hai khung, lấy MIN

Cài ở `ptkt/decision/risk.py`. Quyết định của người dùng 2026-12-07: lấy MIN của cả hai.

**Khung KT06** (`bai8.md:330-336`, công thức chi tiết `bai6.md:760-775`):

```
N            = ATR(ATR_PERIOD)
2N           = khoảng cách stop loss
Rủi ro/unit  = Vốn × 0.3%
Khối lượng   = Rủi ro ÷ 2N
```

**Khung KT07** (`K7:1588-1595`):

```
Rủi ro mỗi cp            = Giá vào (POE) − Giá stop-loss
Khối lượng theo rủi ro   = (Vốn × % rủi ro) / Rủi ro mỗi cp      # 1–2%
Khối lượng theo tỷ trọng = (Vốn × 10%) / Giá vào
Khối lượng tối đa        = MIN(hai con số trên)
```

**Ví dụ số dùng làm test** — `ptkt/decision/risk.py` phải tái hiện đúng:

| Nguồn | Đầu vào | Kết quả |
|---|---|---|
| `bai8.md:685-706` | NAV 100tr, ATR 600, entry 45.500 | SL 44.300; ~250 cp → **300 cp** (lô 100) |
| `K7:1599-1607` | NAV 1 tỷ, rủi ro 2%, POE 50.000, SL 46.000 | Theo rủi ro 5.000 cp; theo tỷ trọng **2.000 cp** → chọn 2.000 |
| `K7:1610` | NAV 1 tỷ, entry 30.000, SL 28.000, 2% | Theo rủi ro 10.000 cp; theo tỷ trọng ~3.333 → **≈3.300 cp** |
| `K7:1611` | NAV 500tr, entry 25.000, SL 23.000, 2% | Theo rủi ro 5.000; theo tỷ trọng **2.000 cp** |

### 4.2 Giới hạn danh mục

| Luật | Giá trị | Dòng |
|---|---|---|
| Tối đa unit/mã | 3 | `bai8.md:347` |
| Tối đa số mã | 10 | `bai8.md:348` |
| Tối đa unit tổng | 30 (thường hết vốn ở 20–25) | `bai8.md:349` |
| Tổng rủi ro | ≤ 10% vốn | `bai8.md:350` |
| Tỷ trọng một mã | ≤ 10% NAV | `K7:1584` |
| Rủi ro mỗi lệnh | 1–2% tổng vốn | `K7:1583`; ⚠️ slide bị trích xuất sai thành "12%", xem `K7:2121` |

### 4.3 Giải ngân 3 đợt và POE

Cài ở `ptkt/kt07/poe.py` + `ptkt/decision/risk.py`. Nguồn: `K7:1620-1628` (bảng thống nhất), `K7:810-814`.

| Đợt | Vị trí | Điều kiện | Stop-loss sau khi vào | Tỷ trọng |
|---|---|---|---|---|
| POE #1 | Phase C, sau Test of Spring thành công, giá vượt đỉnh test | Test volume thấp | Dưới đáy Spring (thấp hơn một chút, ⛔ không đặt sát) | 30–40% |
| POE #2 | Phase D, LPS / pullback về vùng Backup | Đã vượt kháng cự cũ (JAC), điều chỉnh volume thấp, **đợt 1 đang lãi** | Kéo **toàn bộ** stop lên dưới đáy LPS | 30–40% |
| POE #3 | Cuối Phase D, bứt khỏi vùng Backup | Volume cạn dần rồi phá lên; footprint vượt tường sell tốt | Kéo toàn bộ stop lên dưới vùng backup, hoặc hoà vốn | Phần còn lại |

❗**Chỉ giải ngân đợt sau khi đợt trước đã có lãi** — tức chỉ trung bình giá **lên** (`K7:1615`). ⛔ Không bao giờ mua thêm khi đang lỗ (`K7:1832`).

Tỷ lệ mặc định **40–30–30** (`K7:1617`, chốt ở `K7:2120`).

**Ba nguyên tắc chốt của Wyckoff** (`K7:818`): ⛔ không mua ở Spring · ⛔ không mua ngay nến breakout đầu tiên · ưu tiên Backup thành công với volume thấp. "Bắt đáy Test, không bắt đáy Spring."

### 4.4 Stop-loss

Cài ở `ptkt/decision/risk.py`. Nguồn: `K7:1355-1363`.

| Loại | Vị trí | Ghi chú |
|---|---|---|
| Theo giá vốn tổ chức | Ngay **dưới vùng HVN** | ⛔ Không đặt quá sát, dễ bị quét bởi nhiễu |
| Theo nến Test | Dưới đáy nến Test | "Rất logic" — lý do bắt đáy Test chứ không bắt đáy Spring |
| Theo Spring | Dưới đáy nến Spring, thấp hơn một chút | ⛔ Không đặt sát râu |
| Vi mô | Ẩn sau vùng Trapped Traders / Stacked Imbalance | Ngắn nhưng có cơ sở |
| KT06 | `entry − 2×ATR` | `bai8.md:334` |

Quy tắc hành vi: rủi ro tối đa cho vị thế lướt 1–2% tổng vốn; ⛔ không tăng lệnh khi stop bị chọc; bị phá cấu trúc thì rời lệnh ngay (`K7:1363`).

Sàn ATR cho stop cấu trúc: `MIN_STOP_ATR_MULT` trong `.env`.

### 4.5 Chốt lời — ⛔ KHÔNG phát ra price target

❗Ràng buộc quan trọng nhất của toàn hệ thống:

| Nguồn | Nội dung |
|---|---|
| `K7:896` | Point & Figure để đo mục tiêu: giảng viên cho rằng độ chính xác không cao, **không khuyến khích** |
| `K7:897` | Thay vào đó: chừng nào chưa thấy phân phối thì cứ giữ; thấy vùng phân phối thì mới thoát |
| `K7:1643` | R:R là **la bàn, không phải cái lồng**; ⛔ không chốt lời cứng theo tỷ lệ R:R (độ chính xác ước lượng reward ~50%) |
| `bai8.md:824-826` | Khi giá đạt target → **cảnh giác**, ⛔ KHÔNG tự động bán ở target |
| `SKILL:52` | **KHÔNG đưa giá mục tiêu** |

→ Hệ thống phát ra **thang chốt lời từng phần** thay cho một con số:

1. **Vùng cảnh giác** (chỉ quan sát): VAH, HVN phía trên, nPOC chưa test (`K7:473`), target E/N/V/NT (`bai8.md:815-826`).
2. **Luật thoát từng phần** (`bai5.md:187-190`): 1/3 theo Tenkan/Kijun (sớm) · 1/3 theo Span B (dài) · 1/3 theo nến breakout (linh hoạt).
3. **Tín hiệu chốt lời từng phần** (`K7:1837-1844`): 7 dấu hiệu phân phối.
4. **Tín hiệu cắt ngay** (`K7:1846-1850`): phá stop cấu trúc · BUEC thất bại · Break the Ice có volume · nến breakout bị "kill".
5. **Tín hiệu tiếp tục giữ** (`K7:1852-1853`): nhịp điều chỉnh biên độ hẹp, volume cạn → tái tích lũy.

### 4.6 Tầng drawdown danh mục

Cài ở `ptkt/decision/portfolio.py`. Nguồn: `K7:1657-1661`.

| Drawdown | Hành động |
|---|---|
| −5% | Dừng mở vị thế Satellite mới; đánh giá khẩn |
| −10% | Giảm quy mô vị thế xuống 50% chuẩn; tổng cổ phiếu ≤ 50% NAV |
| −15% | **Chế độ bảo vệ vốn:** tiền mặt ≥ 70% NAV, tạm dừng giao dịch 1–2 tuần |

Toán học phục hồi: lỗ `L%` cần lãi `L / (100 − L)` (`K7:1646-1653`).

---

## 5. Backtest và xếp hạng

Cài ở `ptkt/backtest/`. Nguồn: `bai7.md:74-107` (SQN), `bai7.md:154-171` (ma trận 15 kịch bản).

```
SQN = (Expectancy / Standard Deviation) × √số giao dịch
```

| SQN | Nghĩa | Dòng |
|---|---|---|
| ≥ 3,0 | Xuất sắc | `bai7.md:100` |
| ≥ 2,0 | Tốt, dùng được | `bai7.md:101` |
| < 2,0 | Cần cân nhắc | `bai7.md:102` |

**15 kịch bản** = 5 tín hiệu mua × 3 tín hiệu thoát (`bai7.md:152`).

Thứ hạng của giáo trình, dùng làm **giá trị khởi tạo** cho trọng số score — ⚠️ phải đo lại trên dữ liệu của repo này trước khi tin:

| Bối cảnh | Thứ hạng | Dòng |
|---|---|---|
| Toàn bộ, 175 mã đã lọc | KJ1+Kijun #1 (drawdown 15,5%) → KJ2+Kijun #2 → KM2+Kijun/Kumo | `bai7.md:227-235` |
| **Chỉ vùng đáy** | KJ2 → KJ1 → KM2 → KM1 → perfect → early | `bai7.md:262-268` |

❗Ở vùng đáy, **KJ2 và KJ1 đảo vai trò** so với toàn bộ (`bai7.md:263`).

⚠️ Backtest của giáo trình **không** tính điều kiện cần (Sakata, trend/pre-trend) — chỉ tín hiệu Ichimoku thuần (`bai7.md:148-151`).

---

## 6. Quy trình vận hành

Cài ở `ptkt/decision/` + `ptkt/bot/`. Nguồn: `K7:1750-1859` (sơ đồ + 6 checklist A–F), `K7:1536-1546` (top-down 5 bước), `bai8.md:301-313` (top-down QMV).

Format output của bot theo mục 0–10 của `SKILL:15-28`. Thứ tự phân tích bắt buộc: `SKILL:11` — (1) bối cảnh W/D → (2) Volume Profile → (3) trading range + sự kiện Wyckoff → (4) VSA 1 nến → 4–8 nến → toàn khung → (5) Order Flow nếu có.

Câu bắt buộc ở cuối mọi tin nhắn (`SKILL:28`):

> Đây là phân tích theo phương pháp để bạn tự kiểm chứng, không phải khuyến nghị đầu tư.

---

## 7. Điểm không nhất quán trong giáo trình — và cách hệ thống xử lý

| # | Chủ đề | Xung đột | Hệ thống dùng |
|---|---|---|---|
| 1 | Chu kỳ ATR | `bai8.md:332` ghi 14; `bai6.md:762` ghi 20; prototype dùng 20 | **20**, tham số `ATR_PERIOD` |
| 2 | Đơn vị giá | `proto/ichimoku.py:325` lọc `10_000_000` trong khi `bai7.md:213` nói 10 tỷ — chỉ khớp nếu giá tính bằng **nghìn đồng** | Chuẩn hoá về VND tại ingest; tham số `PRICE_UNIT`; kiểm tra khởi động |
| 3 | Tỷ lệ Value Area | `K7` buổi 2 khuyên 80%; slide ghi 70–80%; buổi 7 dùng 70% | **70%** (`K7:2117`) |
| 4 | Cột Bid/Ask footprint | `bai7.md` của KT07 ghi ngược nghĩa | Trái = **bán** chủ động, phải = **mua** chủ động (`K7:2118`) |
| 5 | Tỷ lệ giải ngân | 1/3-1/3-1/3 · 40-30-30 · 30-30-40 · 40-35-25 | **40-30-30** (`K7:2120`) |
| 6 | Rủi ro mỗi lệnh | Slide hiện "12%" do lỗi trích xuất | **1–2%** (`K7:2121`) |
| 7 | Core/Trading | 60–80% · 70/30 · 50/50 | **70/30** (`K7:2122`) |
| 8 | Volume của Spring | `K7:762` (ACB 3/2020) volume rất cao; `K7` DC 11/08 nói phải thấp | Cả hai đều được; nhưng nhịp **Test sau đó bắt buộc volume thấp** (`K7:2124`) |
| 9 | Khung rủi ro KT06 vs KT07 | 0,3%/unit (≈0,9%/mã) vs 1–2%/lệnh | **MIN của cả hai** — quyết định người dùng 2026-12-07 |

---

## 8. Chỗ phương pháp tự giới hạn chính nó

Những câu này ⛔ không được bỏ qua khi tự động hoá — chúng là lý do output phải có nhãn "chưa đủ xác nhận" và tối thiểu hai kịch bản:

| Nội dung | Dòng |
|---|---|
| "Wyckoff là **khung tư duy, không phải hệ thống tín hiệu**" | `K7:684-693` |
| Tái tích lũy vs phân phối là "chén thánh"; người học lâu năm vẫn nhầm; giai đoạn đầu của hai loại range **rất giống nhau** | `K7:876` |
| "⛔ Không vẽ dự báo một chiều" — với STB giảng viên đưa **3 kịch bản** | `K7:892` |
| PTKT là công cụ **đánh giá tình hình hiện tại** rồi ước lượng xác suất, ⛔ không phải "phán như thánh" | `K7:1387` |
| "Thực tế các sự kiện **không bao giờ** xuất hiện đủ và đúng thứ tự như hình mẫu" | `K7:723` |
| "Linh hoạt trong hình dạng, cứng nhắc trong logic cung–cầu" | `K7:804` |
| Hình dạng profile ⛔ không bao giờ đúng sách giáo khoa hoàn hảo | `K7:503` |
| "⛔ Không bị thiên kiến vào bất kỳ quan điểm nào. ⛔ Không tiên đoán. Luôn quan sát và **tái đánh giá**" | `K7:1383` |

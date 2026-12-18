---
status: done
started: 2026-12-18 10:18
goal: Đánh giá nhà cung cấp VPS Nhân Hòa và ghi bảng dự toán kinh phí vào `docs/server-sizing.md`
---

# Session: dự toán kinh phí VPS Nhân Hòa

## Mục tiêu

Người dùng gửi URL bảng giá VPS của Nhân Hòa và hỏi hai việc:

1. *"tính toán xem tôi nên thuê máy chủ ở đây không?"*
2. *"Lên một bảng dự toán kinh phí cho nó"*

Sau khi tôi trả lời trong hội thoại, người dùng đồng ý với đề xuất **đưa bảng dự toán vào `docs/server-sizing.md`** — vì §1 của file đó mang tên "Mua gì" mà ⛔ không có một con số đồng nào.

## Trạng thái khi bắt đầu

Session log trước: [`20261215-1113-read-shallow-store-deep.md`](20261215-1113-read-shallow-store-deep.md) — `status: done`. 224 test, ruff sạch, cổng **G1 vẫn đóng** (🔬 `docker` và `make` ⛔ không có trên máy này, `.env` rỗng).

`docs/server-sizing.md` hiện có §0–§10, trong đó §10 là "Lịch sử của file này". Cấu hình chốt sau lượt 2026-12-15: **2 vCPU / 4 GB / 40 GB**, vùng **Việt Nam**, PostgreSQL thuần.

### Dữ kiện đã thu thập trong lượt này

✅ **WEB** 2026-12-18, bốn trang đã thật sự được mở:

| Nguồn | URL |
|---|---|
| Nhân Hòa — SSD Cloud VPS (trang người dùng gửi) | https://nhanhoa.com/may-chu/may-chu-ao-vps.html |
| Nhân Hòa — NVMe Cloud VPS | https://nhanhoa.com/may-chu/vps-nvme.html |
| Hetzner — Cost-Optimized | https://www.hetzner.com/cloud/cost-optimized/ |
| VPSTTT — bảng giá (tham chiếu mặt bằng VN) | https://vpsttt.com/bang-gia-dich-vu/ |

❗**Phát hiện chính:** trang người dùng gửi là dòng **SSD**, ⛔ không phải dòng **NVMe**. Dòng SSD đắt hơn mà yếu hơn:

| Dòng | Gói | Cấu hình | Giá/tháng |
|---|---|---|---|
| SSD | D | 4 core / 3 GB / 60 GB SSD | 549.000 đ |
| ⭐ NVMe | C | 3 core / **4 GB** / 55 GB NVMe | **321.000 đ** |

⇒ Mua nhầm dòng mất **2,74 triệu đ/năm** cho cấu hình kém hơn.

### Giá Claude API

✅ **REPO** `memory/MEMORY.md`: tầng diễn giải dùng `claude-opus-5-5`, effort `medium`.
⚠️ **UNVERIFIED** (bảng giá trong skill `claude-api`, cached 2026-11-03, ⛔ tôi không mở trang pricing): $4,00/MTok vào · $20,00/MTok ra · cache đọc $0,20/MTok.

## Kế hoạch

| # | Việc | File |
|---|---|---|
| 1 | Chèn mục mới **§10 "Chi phí thật — dự toán 2026-12-18"**, đẩy "Lịch sử" thành **§11** | `docs/server-sizing.md` |
| 2 | Thêm một dòng "Tốn bao nhiêu tiền?" vào bảng con trỏ §5.2 | `docs/rollout-plan.md` |
| 3 | Trỏ dòng VPS ở §1 sang mục chi phí mới | `README.md` |
| 4 | Sửa **tại chỗ**: dòng quyết định nhà cung cấp, bẫy SSD/NVMe, chi phí LLM ngang tiền server, cache 5 phút ⛔ không trúng ở tần suất này; cộng dòng session index | `memory/MEMORY.md` |
| 5 | Đóng sổ `status: done`, chạy `pytest` + `ruff`, báo `git status`/`diff --stat` kèm gợi ý commit message | file này |

### ⭐ Hai luật tự đặt cho mục §10

1. **Đóng dấu ngày đọc giá, và ghi hạn dùng.** Bảng giá là dữ kiện mau hỏng nhất trong cả repo. Mục phải mở đầu bằng ngày mở trang và một câu bảo người đọc mở lại URL thay vì tin số cũ.
2. **Tỷ giá là giả định, ⛔ không phải dữ kiện.** 🔬 Tôi ⛔ không tra tỷ giá ngày 2026-12-18 ⇒ mọi con số USD/EUR quy ra đồng phải mang tag ⚠️ UNVERIFIED và nêu rõ tỷ giá đã dùng.

## Việc KHÔNG làm trong lượt này

- ⛔ Không thuê server, ⛔ không đăng ký, ⛔ không thanh toán — đó là quyết định của **người**.
- ⛔ Không điền `.env`, ⛔ không tạo `DATABASE_URL` (§5: ⛔ không tự bày ra giá trị mặc định).
- ⛔ Không mở cổng G1 — vẫn cần một máy có Docker.
- ⛔ Không đổi `claude-opus-5-5` sang model rẻ hơn. Trình bày con số của phương án rẻ hơn là **thông tin**; chọn model là quyết định của người dùng.
- ⛔ Không chạm code, ⛔ không chạm `deploy/` — lượt này chỉ là tài liệu.
- ⛔ Không xoá hai file credential trong `materials/` — vẫn treo từ 2026-12-09, quyết định của **người**.
- ⛔ Không commit, ⛔ không push (`AGENTS.md` §6).

## Kết quả

Làm đủ 5 bước trong kế hoạch. ⛔ Không bước nào bị bỏ, ⛔ không chạm một dòng code nào.

### File đã sửa

| File | Thay đổi |
|---|---|
| `docs/server-sizing.md` | ⭐ Mục mới **§10 "Chi phí thật"** gồm 11 tiểu mục: §10.1 nguồn giá + tỷ giá giả định · §10.2 ❗bẫy SSD/NVMe · §10.3 gói được chọn · §10.4 dự toán hạ tầng · §10.5 ❗Claude API · §10.6 vì sao ba dòng bằng 0 · §10.7 cách rẻ hơn cho Phase 2–5 · §10.8 đắt hay rẻ · §10.9 ⭐ biến quyết định thành phép đo · §10.10 ⚠️ 6 câu phải hỏi trước khi đặt · §10.11 tổng. Cộng: khối con trỏ đầu file, một dòng "Giá thật" vào bảng §1, "Lịch sử" §10 → **§11**, một dòng lịch sử |
| `docs/rollout-plan.md` | §5.2 thêm dòng "Tốn bao nhiêu tiền?" vào bảng con trỏ |
| `README.md` | §1 dòng VPS trỏ sang §10 kèm con số ~605.000 đ/tháng |
| `memory/MEMORY.md` | Sửa **tại chỗ**: tiểu mục mới "Khảo giá VPS, 2026-12-18" **bên trong** section "Định cỡ server và Docker hoá" (⛔ không tạo section thứ hai cùng chủ đề — §3.2) + dòng session index |

### Kết luận đưa ra cho người dùng

**Có, nên thuê — nhưng gói NVMe C, trả theo tháng trước, và dùng cửa sổ hoàn tiền 30 ngày làm phép đo.**

| Kết luận | Tag |
|---|---|
| ❗Trang người dùng gửi là dòng **SSD**; dòng **NVMe** rẻ hơn **228.000 đ/tháng** mà mạnh hơn | ✅ WEB 2026-12-18 |
| ⭐ Gói khớp §1: **NVMe Cloud VPS C** — 3 core / 4 GB cơ sở / 55 GB NVMe / 321.000 đ | ✅ WEB |
| ⛔ Gói B ("Phổ biến") chỉ 2,5 GB — **dưới** sàn 4 GB | ✅ WEB |
| Tổng dự toán **~605.000 đ/tháng** (~7,26 triệu/năm), trong đó Claude API **~252.000 đ** | ⚠️ UNVERIFIED |
| ❗Cache mặc định 5 phút ⛔ không trúng ở ~20 lượt/ngày ⇒ phải đặt `ttl: "1h"` | ⚠️ UNVERIFIED |

### Kiểm chứng đã chạy

| # | Phép kiểm | Kết quả |
|---|---|---|
| 1 | `pytest tests/ -p no:cacheprovider` | ✅ **224 passed** — ⛔ không hồi quy (lượt này ⛔ không chạm code) |
| 2 | `ruff check .` | ✅ All checks passed |
| 3 | 🔬 Quét ký hiệu ngoài từ vựng §4.3 trong `server-sizing.md` | ✅ Chỉ còn `⇒ → ≈ ≥ ⇐` — **typography**, ⛔ không phải ký hiệu nhấn, và đã có sẵn khắp file từ trước |
| 4 | 🔬 Liệt kê tiêu đề `##` của `server-sizing.md` | ✅ §0–§9 **giữ nguyên số**, §10 mới, §11 là lịch sử |
| 5 | 🔬 Tính anchor GitHub của tiêu đề §10 và so với link trong `README.md` | ✅ Khớp: `#10-chi-phí-thật--dự-toán-tại-một-nhà-cung-cấp-cụ-thể` |
| 6 | 🔬 `grep` tham chiếu `§9`/`§10`/`§11` trước khi đánh số lại | ✅ `server-sizing.md:345` tự trỏ `§9` ⇒ giữ §9; ⛔ không file nào trỏ §10 cũ |

## Correction

❗**Tôi vi phạm `AGENTS.md` §4.3 ngay trong lần ghi đầu tiên.** Tiêu đề viết là `## 10. 💰 Chi phí thật` — `💰` là một **ký hiệu nhấn mới**, mà §4.3 ghi rõ *"⛔ Không bày ra ký hiệu mới"*; từ vựng đóng là `⭐ ⚠️ ⛔ ❗`. Đã gỡ ngay và thêm một phép quét tự động (phép kiểm #3) để lần sau bắt được thay vì trông vào trí nhớ.

❗**Lần ghi đầu đặt tiểu mục mới sai chỗ trong `MEMORY.md`.** Tôi chèn `### Khảo giá VPS` **trước** đoạn "Sửa tại chỗ 2026-12-15 — image database", làm đoạn nói về image `postgres:17-alpine` rơi xuống **dưới** một tiêu đề nói về giá cả. ⇒ Đã chuyển khối xuống cuối section và kiểm lại bằng cách in ranh giới dòng. ⭐ Bài học: khi chèn một tiểu mục vào giữa một section dài, phải xem **cái gì rơi xuống dưới tiêu đề mới**, ⛔ không chỉ xem chỗ chèn.

⚠️ **Một giới hạn của chính bảng dự toán, nói thẳng:** giá Claude API ở §10.5 lấy từ bảng **cached 2026-11-03** trong skill `claude-api`, ⛔ **không** phải từ trang pricing. Tôi ⛔ **không** mở trang đó ⇒ đơn giá mang tag ⚠️ UNVERIFIED chứ ⛔ không phải ✅ WEB như bốn URL ở §10.1.

## Chưa xác minh / chưa làm

⚠️ **Trạng thái cổng G1 ⛔ không đổi:** 🔬 `docker` và `make` vẫn ⛔ không có trên máy này, `.env` vẫn **rỗng**. Lượt này ⛔ **không** mở G1 và ⛔ không nhằm mở nó.

| ⚠️ Chưa xác minh | Hệ quả nếu sai |
|---|---|
| ⭐ Dòng NVMe có template **Ubuntu Server 24.04 LTS** không | §6 là yêu cầu **cứng** ⇒ nếu không có thì **cả gói C bị loại** |
| Giá 321.000 đ đã gồm **VAT** chưa | Lệch **385.200 đ/năm** trong §10.4 |
| Phí khởi tạo, kỳ hạn tối thiểu, **băng thông** dòng NVMe | Trang ⛔ không nói cả ba |
| Nâng RAM/CPU **tại chỗ** được không | Quyết định cả phương án §10.7 |
| **Tỷ giá** USD/VND và EUR/VND ngày 2026-12-18 | Mọi con số đồng ở §10 là quy đổi theo tỷ giá **giả định** |
| Đơn giá Claude API hiện hành | Lấy từ bảng cached 2026-11-03, ⛔ không mở trang pricing |
| **Steal time** của vCPU dùng chung trên Xeon E5-26xx / Gold 6138 | §3 giả định 1 core VPS chậm hơn core dev 2–3× — ⚠️ chưa ai đo |
| CafeF có ổn định từ IP Nhân Hòa không | ⭐ Là lý do **mạnh nhất** để ở VN (§10.8), và nó ⚠️ chưa đo |
| ⚠️ Thuê bao **QMV** và **VNOrderFlow** có mất phí không | §10.11 thiếu hai dòng |

⛔ **Chưa làm, cố ý** (từ mục "Việc KHÔNG làm"): ⛔ không thuê · ⛔ không thanh toán · ⛔ không điền `.env` · ⛔ không đổi model · ⛔ không chạm code hay `deploy/` · ⛔ không xoá hai file credential trong `materials/`.

## Follow-up đề xuất

1. ⭐⭐ **Hỏi Nhân Hòa sáu câu ở §10.10 trước khi đặt** — nhất là câu #1 (Ubuntu 24.04 LTS trên dòng NVMe). Nếu câu đó trả lời "không" thì toàn bộ §10.3 phải viết lại.
2. ⭐ **Thuê NVMe C trả theo tháng, rồi chạy trình tự §10.9** — mở G1, đo `EXPLAIN`, đo steal time, lặp `probe-source` từ IP mới. Cam kết 12 tháng **sau** khi số liệu đẹp.
3. **Đặt `cache_control` với `ttl: "1h"` ngay khi viết tầng LLM ở Phase 7**, ⛔ đừng để mặc định 5 phút. ⚠️ ~180.000 đ/tháng, nhiều hơn chênh lệch giữa hai gói VPS.
4. ⚠️ **Tra tỷ giá thật** rồi cập nhật §10 — hoặc bỏ hẳn cột quy đổi ra đồng và chỉ giữ USD/EUR, nếu thấy cột đó gây hiểu nhầm là dữ kiện.
5. ⚠️ **Khảo sát chi phí QMV và VNOrderFlow** trước Phase 9, để §10.11 không còn hai dòng trống.
6. ⚠️ **Mở lại hai URL ở §10.1 trước 2027-06-18** — đó là hạn dùng tự đặt cho bảng giá.
7. ❗**Vẫn treo từ 2026-12-09, cần người quyết:** xoá `materials/stock-screener/login_api.txt` + `.env.debug.7z`, **và đổi mật khẩu QMV**.

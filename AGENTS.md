# AGENTS.md - sổ tay vận hành cho workspace này

**Đọc file này trước khi làm bất cứ việc gì trong repo.**

Phạm vi của file: nó quy định **bộ nhớ dự án** - `memory/MEMORY.md` và `memory/sessions/` - cùng những quy ước tối thiểu mà hai thứ đó phụ thuộc vào: tag nguồn gốc, ngôn ngữ, hình thức, và git.

⚠️ Luật về **nội dung** của project (nó làm gì, chạy thế nào, đọc tài liệu theo thứ tự nào) sẽ nằm ở `README.md` và `docs/` **khi chúng tồn tại**.

Thứ tự ưu tiên giữa file này và một chỉ thị của user: **§2**.

---

## 1. Thói quen làm mọi thứ còn lại hoạt động

⭐ **Viết ra điều sắp làm, trước khi làm.** Mỗi session giữ một sổ (§3.3). Kế hoạch vào sổ trước khi công việc bắt đầu; kết quả vào sổ sau khi nó kết thúc. Một hành động không được ghi lại thì coi như đã không xảy ra, vì không ai - session sau, user, hay chính agent tuần sau - dựng lại được nó.

---

## 2. Thứ tự ưu tiên

Một **chỉ thị trực tiếp của user trong session hiện tại thắng file này.** Mọi thứ còn lại - thói quen, sự tiện tay, quy ước của một project khác, phán đoán của chính agent về việc gì nhanh hơn - thua.

Nếu một chỉ thị của user có vẻ xung đột với file này theo cách làm hỏng dấu vết công việc (§3) thì **nói ra trong một câu rồi để user quyết định**.

⛔ **Đừng đánh số lại §1–§6.** `memory/` và mọi tài liệu thêm sau sẽ tham chiếu các section này bằng số (`§3.2`, `§4.1`, `§6`…); đánh số lại là biến mọi tham chiếu đó thành tham chiếu treo.

---

## 3. Bộ nhớ dự án

### 3.1 Vì sao memory nằm trong repo

Bộ nhớ của project này nằm **trong repo**, không nằm trong kho riêng của bất kỳ agent nào, để nó sống sót qua các công cụ khác nhau, qua máy khác và qua một bản clone mới. Memory riêng của một agent thì vô hình với user, vô hình với công cụ tiếp theo, và vô hình với bản clone; repo thì không.

⇒ Hệ quả: hai file dưới đây là **cùng một cơ chế cho mọi agent** làm việc trong repo (Claude Code, opencode, hay người). Không agent nào được giữ một bộ nhớ song song của riêng mình về project này.

### 3.2 `memory/MEMORY.md` - file dữ kiện bền

`memory/MEMORY.md` là **file memory bền duy nhất**. Nó chứa:

- **Các section dữ kiện bền**: ràng buộc, quyết định có hậu quả lâu dài, trạng thái của repo - bất cứ thứ gì session sau cần mà **không suy ra được** từ code hay lịch sử git.
- **Session index** ở cuối file: một dòng cho mỗi session log, mới nhất ở dưới cùng.

Luật:

- **Đọc `memory/MEMORY.md` đầu tiên, ở mỗi session**, trước khi chạm vào code hay sinh dữ liệu. Rồi đọc một hoặc hai session log mới nhất mà nó trỏ tới, để biết lượt trước vừa làm gì.
- **Sửa một section đã cũ tại chỗ.** Không bao giờ thêm section thứ hai về cùng một chủ đề - hai section về một chủ đề là cách một repo bắt đầu tự nói dối.
- **Không ghi vào đây** những gì code hay lịch sử git đã ghi. `MEMORY.md` dành cho thứ **không** suy ra được.
- ⭐ **Xác minh trước khi tin.** Một memory ghi lại điều đã đúng *vào lúc nó được viết*. Nếu nó nêu tên một file, flag, thư mục, biến môi trường hay lệnh, hãy kiểm tra thứ đó còn tồn tại không trước khi hành động theo, và sửa section nếu không.

### 3.3 Session log

Session log là **lịch sử chỉ-thêm-vào**. Không bao giờ viết lại log cũ của một session khác; nếu nó sai, phần sửa nằm ở log của session hiện tại **và** ở `MEMORY.md`.

Mỗi session ghi log của mình **hai lần** - một lần trước khi làm, một lần sau khi làm:

1. **Trước khi bắt đầu**, tạo `memory/sessions/<YYYYMMDD-HHMM>-<tóm-tắt-ngắn>.md` với `status: planned`, mục tiêu, và kế hoạch. `YYYYMMDD-HHMM` là giờ địa phương lúc session bắt đầu; `<tóm-tắt-ngắn>` là 3–6 từ kebab-case, **không dấu vì là tên file**, nhưng là tiếng Anh hoặc viết tắt chứ ⛔ không phải tiếng Việt mất dấu. Ví dụ: `20261109-1402-memory-mechanism-bootstrap.md`.
2. **Khi công việc kết thúc**, cập nhật **chính file đó**: việc gì đã xảy ra thật, quyết định nào đáng giữ, phần sửa sai, cái gì trên đĩa đã bị thay đổi, kết quả, và việc còn lại. Đặt `status: done` hoặc `status: abandoned`.

⭐ **Nói thẳng ra cái gì chưa được xác minh.** Một log đọc như thể mọi thứ đều chạy tốt thì tệ hơn không có log, vì session sau sẽ xây lên trên nó.

Với **mọi lượt chạy lệnh**, log đồng thời là **sổ hành động** (§1): mỗi lệnh được ghi trước khi chạy, kèm biến môi trường đã dùng, để một output sai truy lại được đúng chuỗi đã sinh ra nó.

### 3.4 Khung một session log

```markdown
---
status: planned | done | abandoned
started: YYYY-MM-DD HH:MM
goal: một câu, mục tiêu của lượt này
---

# Session: <tiêu đề ngắn>

## Mục tiêu
## Trạng thái khi bắt đầu          <!-- trỏ tới session log trước, nêu cái gì đã có trên đĩa -->
## Kế hoạch                        <!-- viết trước khi làm -->
## Việc KHÔNG làm trong lượt này   <!-- ranh giới tự đặt ra, để lượt sau biết -->

## Kết quả                         <!-- từ đây trở xuống: viết sau khi làm -->
## Correction                      <!-- gồm cả sai lầm của chính lượt này -->
## Chưa xác minh / chưa làm
## Follow-up đề xuất
```

### 3.5 Promotion

Khi một session kết thúc: thêm hoặc cập nhật dòng của nó trong session index ở `MEMORY.md`, và đẩy những gì đáng nhớ lâu dài thành một section trong `MEMORY.md`.

> Session log là **lịch sử**. `MEMORY.md` là **những gì session sau cần biết**.

### 3.6 Khoá và bí mật

Giữ khoá ra ngoài cả hai file. Nêu **tên key** trong `.env`, không bao giờ nêu giá trị (§5).

---

## 4. Quy ước khi ghi vào hai file đó

### 4.1 Tag nguồn gốc - bắt buộc cho mỗi dữ kiện

**Không mẩu thông tin nào được ghi mà thiếu tag.** Nếu không chắc tag nào đúng, dùng ⚠️ **UNVERIFIED** - đó luôn là lựa chọn hợp lệ và không bao giờ là lỗi. Khẳng định một điều mà không có tag mới là lỗi.

| Tag | Nghĩa | Điều kiện dùng |
|---|---|---|
| ✅ **REPO** | Từ một file hoặc metadata trong repo này | **Phải nêu tên file**, nêu cả số dòng khi có thể |
| 🔬 **MEASURED** | **Đo thật** bằng cách chạy một lệnh trên máy | Phải nêu: ngày, lệnh đã chạy, và phiên bản + cấu hình của công cụ liên quan (bao gồm model hay dataset nếu con số phụ thuộc vào chúng). Thiếu những thứ đó thì hạ xuống ⚠️ **UNVERIFIED** |
| ✅ **WEB** | Trang ngoài, tài liệu nhà cung cấp, paper | **Trang gốc đã thật sự được mở**, kèm URL |
| ⚠️ **UNVERIFIED** | Kiến thức nền của model, hoặc nguồn thứ cấp xung đột nhau | **Phải** dùng thay cho một khẳng định trần |

- ⛔ **Không bao giờ suy ra một URL từ quy luật đặt tên.** Trang chưa mở thì tag là ⚠️ **UNVERIFIED**, bất kể URL trông đúng đến đâu.
- Bốn token này là **toàn bộ từ vựng**. Không dịch, không viết tắt, không bày ra token thứ năm - tag là dấu hiệu máy đọc được, và nó giữ nguyên dạng tiếng Anh cả trong văn tiếng Việt (§4.2).
- Tag mô tả **dữ kiện được lấy bằng cách nào**, không mô tả người viết tự tin đến đâu.
- ⭐ **Luật này áp dụng cả cho câu trả lời cho user, không chỉ cho file.** Một con số hay một khẳng định về trạng thái repo nói ra trong hội thoại mà không nêu nó đến từ đâu là một khẳng định trần. ⛔ Đừng báo một thứ chưa chạy như thể đã chạy; nếu một bước bị bỏ hay một phép kiểm fail, **nói ra**.


### 4.2 Ngôn ngữ

| Tầng | Ngôn ngữ |
|---|---|
| `memory/MEMORY.md`, session log, `AGENTS.md`, `CLAUDE.md`, và mọi file văn xuôi thêm sau | Tiếng Việt **có dấu** |
| Code - comment, chuỗi `print`/log, tên biến, identifier | Tiếng Anh |
| Tên file | ASCII, kebab-case |

- **Giữ nguyên tiếng Anh** cho tên hàm, tên file, tên struct và thuật ngữ kỹ thuật chuẩn. Không dịch chúng.
- ⭐⭐ **Viết hoàn toàn bằng tiếng Anh, hoặc bằng tiếng Việt có dấu.**
  ⛔ **Không bao giờ viết tiếng Việt không dấu.** Áp dụng cho **toàn bộ văn bản trong repo**: Markdown, comment, chuỗi log, docstring, mô tả trong JSON schema, commit message và tên file.
- Trộn ngôn ngữ **giữa các tầng** thì được. Trộn **trong cùng một câu** thì không.

### 4.3 Hình thức

- **Mọi tham chiếu đều kèm đường dẫn hoặc URL.** Một khẳng định không có nguồn là nợ kỹ thuật.
- Backtick cho identifier: `memory/sessions/`, `status: planned`, `git diff --stat`.
- ⭐ **Ngày viết dạng `YYYY-MM-DD`, một dạng duy nhất cho toàn repo** - cùng dạng với dấu thời gian trong tên session log, và sort được. ⛔ Đừng bày ra dạng thứ hai (`dd/mm/yyyy`) ở bất kỳ file nào thêm sau; một repo dùng hai dạng ngày là một repo sẽ bị đọc sai một lần.
- ⛔ **Không bao giờ dùng ngày tương đối** ("tháng trước", "gần đây") - chúng mất nghĩa ngay khi file được đọc lại về sau.
- **Bảng** cho dữ liệu có cấu trúc; **bullet** cho lập luận.
- **Ký hiệu nhấn, dùng tiết kiệm:** `⭐` ưu tiên cao · `⚠️` cảnh báo hoặc chưa chắc · `⛔` ngoài phạm vi hoặc bị cấm · `❗` chỗ hay sai. ⛔ Không bày ra ký hiệu mới; emoji tag ở §4.1 là tag, không phải ký hiệu nhấn.

---

## 5. Cấu hình và bí mật: `.env`

- Config phụ thuộc máy và mọi khoá sống ở **`.env`**, và `.env` bị `.gitignore` loại.
- **`.env.example` mô tả mọi key và được commit.** Nó là nơi một key mới được công bố.
- ⭐ **Được đọc `.env` mà không cần hỏi** khi nó tồn tại: ưu tiên đọc nó hơn là hỏi user hay hardcode giá trị.
- Giữ khoá và đường dẫn máy ra khỏi mọi file được commit - **nêu tên key thay cho giá trị**.
- Không in toàn bộ nội dung `.env` ra output trừ khi user yêu cầu. Nêu những key đã dùng, để user thấy một hành động đã phụ thuộc vào đầu vào nào.
- Nếu thiếu một key cần thiết, thêm nó vào `.env.example` kèm mô tả rồi hỏi user giá trị. ⛔ Không tự bày ra một giá trị mặc định.

---

## 6. Git

- ⭐ **`memory/` phải được commit.** `.gitignore` hiện **không** loại nó - giữ nguyên như vậy, và chính file đó mở đầu bằng một khối cảnh báo về việc này. Loại `memory/` khỏi git là xoá bỏ toàn bộ cơ chế ở §3.
- Agent CHỈ Gợi ý commit message. Commit message phải đảm bảo ngắn gọn. Commit message viết tiếng Anh hoặc tiếng Việt có dấu (§4.2). Dòng đầu **≤ 72 ký tự** và mô tả **thay đổi về dữ liệu hoặc nội dung**, không mô tả thao tác file. Tốt: `memory: ghi lại cơ chế session log và luật tag nguồn gốc`. Dở: `update md`.
- ⭐⭐ **Agent không bao giờ commit.** Commit, push và mở pull request là quyết định của người. Agent được chạy `git add`, `git diff`, `git status`, `git stash` để **chuẩn bị** và **tự kiểm** một thay đổi, nhưng **không bao giờ** chạy `git commit` hay `git push`, và không mở PR. 
- Khi một thay đổi đã xong, agent **dừng lại và báo cho người**, gợi ý commit message, kèm output của `git status` và `git diff --stat`.

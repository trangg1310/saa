# Bài 187 – SQS: FIFO Queue

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về **Amazon SQS FIFO queue**. **FIFO** nghĩa là **First In, First Out** (vào trước, ra trước), liên quan tới **thứ tự message** trong queue.

Khi producer gửi message theo thứ tự 1, 2, 3, 4, consumer poll từ SQS FIFO queue sẽ đọc **đúng thứ tự đó**. Đây là **đảm bảo** của FIFO queue, nhưng **không đúng** với SQS queue thường (Standard) – ở đó message có thể nhận sai thứ tự.

Vì có đảm bảo thứ tự nên có **giới hạn throughput**: khoảng **300 message/giây không batching**, và **3.000 message/giây có batching**.

FIFO queue còn có khả năng **exactly-once send** (gửi đúng một lần): các bản trùng lặp được loại bỏ ngay tại queue. Để làm vậy, mỗi message gửi đi kèm một **deduplication ID**; nếu ID này xuất hiện hai lần trong **khoảng 5 phút**, bản trùng sẽ bị loại. Rất tiện khi muốn đảm bảo không trùng trong 5 phút.

Message được consumer xử lý **theo thứ tự**, và đảm bảo thứ tự ở cấp **message group ID**. Bạn cần gửi kèm **message group ID** mỗi khi gửi message vào FIFO queue, và mọi message trong cùng group ID sẽ đúng thứ tự.

### Demo trên console
Create queue → chọn **FIFO**: first-in-first-out delivery, giữ nguyên thứ tự message. Đặt tên **`DemoQueue.fifo`** – tên **bắt buộc kết thúc bằng `.fifo`**, nếu không sẽ không tạo được.

Cấu hình gần giống trước, nhưng có thêm **Content-based deduplication**: loại trùng nếu cùng một nội dung được gửi hai lần trong cửa sổ 5 phút. Access policy, encryption giữ nguyên. Create queue.

**Send and receive messages**: body "Hello World 1", **message group ID** = "demo" (dùng chung cho cả demo), **deduplication ID** = "1". Gửi. Rồi "Hello World 2" cùng group ID, dedup ID "2"; tương tự cho message 3 và 4.

Có 4 message available. Poll → nhận cả 4. Thoạt nhìn danh sách hiển thị ngược, nhưng message dưới cùng (nhận đầu tiên) là "Hello World 1", tiếp theo "Hello World 2", "Hello World 3", "Hello World 4" – đúng thứ tự. Đó là đảm bảo nhờ FIFO queue. Sau đó xóa message là xong.

---

## 2. Phân tích & tóm tắt kiến thức

### Standard vs FIFO

| | **Standard** | **FIFO** |
|---|---|---|
| Thứ tự | Best-effort | **Đảm bảo** (theo **Message Group ID**) |
| Giao nhận | At-least-once (có thể trùng) | **Exactly-once processing** (dedup trong 5 phút) |
| Throughput | **Không giới hạn** | **300 msg/s** (không batch), **3.000 msg/s** (batch) |
| Tên queue | Tùy ý | **Bắt buộc đuôi `.fifo`** |

> 📝 Ghi chú: AWS đã ra **High Throughput mode** cho FIFO queue, cho phép throughput cao hơn nhiều (hàng chục nghìn message/giây tùy region). Tuy nhiên trong đề SAA, con số kinh điển vẫn là **300 / 3.000**.

### Hai cách khử trùng (deduplication)
1. **Deduplication ID** do producer gửi kèm message.
2. **Content-based deduplication**: SQS tự tính **SHA-256** của body làm dedup ID.

Cửa sổ khử trùng: **5 phút**.

### Message Group ID
- Thứ tự được đảm bảo **trong cùng một group**.
- Các group khác nhau có thể được nhiều consumer xử lý song song → muốn song song mà vẫn giữ thứ tự theo từng thực thể (ví dụ theo `customer_id`), dùng mỗi thực thể một group ID.

### 💡 Mẹo thi SAA
- Đề yêu cầu **"đúng thứ tự"** + **"không trùng lặp"** → **SQS FIFO**.
- Đề yêu cầu throughput cực lớn, không cần thứ tự → **Standard**.
- Chuyển Standard → FIFO: **không đổi được**, phải **tạo queue mới**.
- Nhớ đuôi **`.fifo`**.

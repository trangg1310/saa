# Bài 184 – SQS: Thực hành Standard Queue

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cùng thực hành Amazon SQS. Vào **SQS console** và **Create queue**.

### Tạo queue
Có hai loại queue: **Standard** và **FIFO**. Ta chọn **Standard**, đặt tên **DemoQueue**. FIFO sẽ học sau.

Phần **Configuration** – các mục sẽ học ở bài sau: **visibility timeout**, **delivery delay**, **receive message wait time**, **retention period** (dùng **4 ngày**), **maximum message size** là **256 KB** – mức tối đa cho phép trong SQS.

**Encryption** – có nhiều lựa chọn:
- Tắt mã hóa hoàn toàn;
- Mặc định bật với **Amazon SQS key**, gọi là **SSE-SQS** – tương tự **SSE-S3** của S3;
- Hoặc dùng **KMS**: chọn **CMK**, ví dụ key mặc định của AWS **`alias/aws/sqs`**, và đặt **data key reuse period** (ví dụ 5 phút) để giảm số lần gọi API tới KMS.
Ta giữ **SSE-SQS**.

**Access policy**: định nghĩa qua giao diện – ai được **gửi** message (chỉ queue owner, hay một danh sách account/user/role), ai được **nhận**. Giao diện sinh ra một **JSON document** rất giống **S3 bucket policy** – đây là **resource policy** của SQS, hoạt động tương tự.

**Redrive / Dead-letter queue**: học sau. Bấm **Create queue**.

### Gửi và nhận message
Queue đã tạo, bấm **Send and receive messages** (góc trên bên phải). Phần trên để gửi, phần dưới để nhận. Hiện có **0 message available**.

Nhập **"hello world!"** vào message body và **Send message** → message đã gửi, sẵn sàng được nhận. **Messages available: 1**.

Bấm **Poll for messages** → nhận được message. Có **message ID**; bấm vào để xem chi tiết: nhiều metadata như hash của message, người gửi, **số lần đã nhận (receive count)** – hiện là 1, kích thước (byte). Xem **Body** thấy đúng "hello world!" đã gửi. Nếu đã tạo **message attributes** (cặp key-value) thì cũng đọc được ở đây.

Rất đơn giản: gửi gì nhận nấy. Nhưng ta đã **decouple**: producer gửi thông tin, consumer nhận thông tin.

Ta thấy message đã được nhận **hai lần** vì **không xử lý kịp**: sau **30 giây**, message quay lại queue và ta nhận lại. Poll lần nữa, **receive count = 3**.

Để kết thúc – giả sử đã xử lý xong "hello world!" – chọn message và **Delete**. Xóa message là báo cho SQS rằng message **đã xử lý thành công** → queue còn 0 message. Poll lại sẽ không nhận lại nữa.

Có thể gửi nhiều message: "hello world", "hello world 2", "hello world 3"… Refresh thấy **3 messages available**, poll sẽ nhận cả 3, rồi xóa để báo đã xử lý. (Message attributes nằm ngoài phạm vi đề thi.)

### Các tùy chọn khác của queue
- **Edit**: sửa mọi cấu hình đã thấy.
- **Purge**: **xóa toàn bộ message** trong queue – gõ "purge" để xác nhận. Rất hữu ích khi phát triển, nhưng không nên làm trên production.
- **Monitoring**: số message trong queue, **approximate age of oldest message** (tuổi message cũ nhất) – cũng có thể là một metric để scale ASG đọc từ queue.
- **Access policy**, **Encryption** (đang dùng SSE-SQS, có thể sửa), **Dead-letter queue redrive status** (khi có DLQ).

---

## 2. Phân tích & tóm tắt kiến thức

### Các lựa chọn mã hóa SQS

| Kiểu | Mô tả | Tương tự S3 |
|---|---|---|
| **SSE-SQS** | Key do SQS quản lý, mặc định | SSE-S3 |
| **SSE-KMS** | Dùng KMS key (`alias/aws/sqs` hoặc CMK của bạn), có **data key reuse period** để giảm API call | SSE-KMS |
| Không mã hóa | Có thể tắt | – |

### Vòng đời message trong lab
```text
Send "hello world!"  →  Available = 1
Poll (receive #1)    →  ẩn 30s (visibility timeout)
Không Delete         →  hết 30s quay lại queue → receive #2, #3 ...
Delete               →  Available = 0, không nhận lại nữa
```

### Metric hữu ích để scale consumer
- **`ApproximateNumberOfMessages`** – số message đang chờ.
- **`ApproximateAgeOfOldestMessage`** – message cũ nhất đã chờ bao lâu.

### 💡 Mẹo thi SAA
- **Receive count** tăng dần = message bị xử lý lại do **không xóa kịp trong visibility timeout** (bài 185).
- **Purge queue** = xóa toàn bộ message (không xóa queue).
- SQS Access Policy là **resource-based policy** giống bucket policy.
- 📝 Lab dùng giới hạn message cũ **256 KB**; hiện nay tối đa là **1 MiB**.

# Bài 191 – SNS: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cùng thực hành SNS. Vào **Simple Notification Service** và tạo topic đầu tiên, đặt tên **MyFirstTopic**, Next step.

### Hai loại topic
- **Standard topic** (ta sẽ tạo): **best-effort ordering**, **at-least-once delivery**, **throughput cao nhất** về số publish/giây. Subscriber có thể là **SQS, Lambda, HTTPS, SMS, email, mobile application endpoint**.
- **FIFO topic**: **thứ tự được giữ nghiêm ngặt**, **exactly-once delivery**, throughput tới **300 publish/giây**, và subscriber **chỉ có thể là SQS queue**. Tên topic FIFO phải kết thúc bằng **`.fifo`**.

Chọn **Standard**, tên MyFirstTopic. Có thể **mã hóa** message trong topic. Có thể đặt **access policy** – định nghĩa **ai và cái gì được ghi vào SNS topic**, giống **S3 bucket policy** và **SQS access policy**. Ví dụ: cho phép một **S3 bucket** ghi event vào SNS topic, rồi topic gửi tiếp tới SQS… thì cần access policy cho phép S3 ghi vào topic. Giờ chọn **Basic** vì không cần gì phức tạp. **Create topic**.

### Tạo subscription
MyFirstTopic đã tạo, hiện có **0 subscription**. Tạo subscription, chọn **protocol**: **Kinesis Data Firehose, SQS, Lambda, Email, Email-JSON, HTTP, HTTPS, SMS** – cần nhớ những cái này khi đi thi. Để đơn giản, ta chỉ dùng **Email**.

Endpoint là một địa chỉ email – tôi dùng một địa chỉ trên **Mailinator** (dịch vụ email tạm thời, có hộp thư công khai).

Có tùy chọn **subscription filter policy** – không bắt buộc, nhưng giúp **lọc message** gửi tới subscription, rất hữu ích khi nhiều subscriber chỉ cần một phần message. Giờ chưa đặt. **Create subscription**.

Subscription ở trạng thái **Pending confirmation**. Vào Mailinator, nhận được email, bấm **Confirm subscription**. Refresh trang → subscription **Confirmed**. Bấm vào xem: sẽ gửi email tới endpoint này; không có filter policy vì ta muốn mọi message đều tới.

### Test
**Publish message**, nhập "hello world", **Publish**. Message đã vào MyFirstTopic. Quay lại hộp thư → có **AWS Notification Message** từ SNS nội dung "hello world". Rất dễ, rất hay – SNS hoạt động.

Nếu muốn làm **SQS fan-out**, chọn protocol **SQS** và thêm nhiều queue làm subscriber của topic.

**Dọn dẹp:** xóa subscription, rồi vào topic và **Delete** (gõ "delete me" để xác nhận).

---

## 2. Phân tích & tóm tắt kiến thức

### Standard topic vs FIFO topic

| | **Standard** | **FIFO** |
|---|---|---|
| Thứ tự | Best-effort | **Strict ordering** |
| Giao nhận | At-least-once | **Exactly-once** |
| Throughput | Cao nhất | Tới **300 publish/s** (lab) |
| Subscriber | SQS, Lambda, HTTP(S), SMS, Email, Mobile, Firehose | **Chỉ SQS** |
| Tên | Tùy ý | Đuôi **`.fifo`** |

> 📝 Ghi chú: AWS đã nâng giới hạn SNS FIFO lên cao hơn (tới hàng nghìn message/s, và có high-throughput mode). Con số 300 trong bài là giới hạn cũ.

### Các protocol subscription (nhớ khi thi)
`Kinesis Data Firehose` · `SQS` · `Lambda` · `Email` · `Email-JSON` · `HTTP` · `HTTPS` · `SMS` (+ mobile push qua platform application)

### Luồng lab
```text
Create topic (Standard) → Create subscription (Email) → Pending confirmation
→ Confirm qua email → Publish "hello world" → Email nhận được
```

### 💡 Mẹo thi SAA
- Subscription **Email / HTTP(S)** cần **xác nhận (confirm)** trước khi nhận message.
- **Subscription filter policy** đặt **trên từng subscription**, không phải trên topic.
- Access policy của topic quyết định **ai được publish vào** (ví dụ S3, CloudWatch, account khác).

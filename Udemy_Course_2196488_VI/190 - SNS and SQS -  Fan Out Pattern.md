# Bài 190 – SNS + SQS: Fan-Out Pattern

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Fan-out là gì
Ý tưởng: bạn muốn một message được gửi tới **nhiều SQS queue**. Nếu gửi riêng lẻ tới từng queue sẽ có vấn đề: ứng dụng **crash giữa chừng**, **giao không thành công**, hoặc sau này **thêm queue mới**. Vì thế ta dùng **fan-out pattern**.

Ta **push một lần** vào **SNS topic**, rồi **subscribe bao nhiêu SQS queue cũng được** vào topic đó. Các queue là subscriber và đều nhận message gửi vào SNS.

Ví dụ: buying service muốn gửi message tới hai SQS queue. Thay vào đó, nó gửi **một message vào SNS topic**; các queue là subscriber của topic, nên **fraud service** và **shipping service** đọc toàn bộ message từ **queue riêng của mình**.

Lợi ích:
- Mô hình **tách rời hoàn toàn** và **không mất dữ liệu**.
- SQS cho ta **lưu trữ bền vững (persistence)**, **xử lý trễ (delayed processing)**, và **thử lại (retry)**.
- Có thể **thêm SQS queue** làm subscriber theo thời gian.
- Cần đảm bảo **SQS access policy** cho phép SNS topic **ghi vào queue** – thêm một use case nữa cho queue access policy.
- **Cross-region delivery**: SNS topic ở một region hoàn toàn có thể gửi message tới SQS queue ở region khác nếu cấu hình bảo mật cho phép.

### Ứng dụng 1: S3 Events tới nhiều queue
Giới hạn của **S3 event rule**: với một tổ hợp **loại sự kiện** (ví dụ object created) và **prefix** (ví dụ `images/`), chỉ có **một** S3 event rule. Nếu muốn gửi cùng một S3 event notification tới **nhiều SQS queue**? → Dùng **fan-out**.

S3 object created → gửi event vào **SNS topic** → subscribe nhiều SQS queue vào topic. Cũng có thể subscribe loại ứng dụng khác: email, Lambda… Kết quả: sự kiện từ S3 đi tới **nhiều đích** nhờ fan-out.

### Ứng dụng 2: SNS → Amazon S3 qua Kinesis Data Firehose
SNS tích hợp trực tiếp với **KDF**, nên buying service gửi dữ liệu vào SNS topic → **Kinesis Data Firehose** nhận → từ KDF gửi vào **S3 bucket** hoặc bất kỳ đích nào KDF hỗ trợ. Rất linh hoạt để **lưu trữ (persist)** message từ SNS topic.

### Ứng dụng 3: SNS FIFO + SQS FIFO
Fan-out cũng áp dụng được với **FIFO topic**. SNS có tính năng **FIFO** (first in first out) cho **thứ tự message trong topic**. Producer gửi 1, 2, 3, 4 và subscriber – hiện **chỉ có thể là SQS FIFO queue** – nhận 1, 2, 3, 4 đúng thứ tự.

SNS FIFO có đặc điểm giống SQS FIFO:
- **Thứ tự theo Message Group ID**;
- **Khử trùng** bằng **Deduplication ID** hoặc **Content-based deduplication**;
- Subscriber có thể là **SQS Standard và FIFO**;
- Throughput **bị giới hạn**, giống SQS FIFO.

Khi nào cần? Khi muốn **fan-out + thứ tự + khử trùng**. Buying service gửi vào **SNS FIFO topic**, fan-out tới **hai SQS FIFO queue**, fraud service và shipping service đọc từ các FIFO queue.

### Ứng dụng 4: Message Filtering
Tính năng rất hữu ích với fan-out: **lọc message** trong SNS. Đó là một **JSON policy** dùng để lọc message gửi tới **subscription** của topic. Subscription **không có filter policy** sẽ nhận **mọi message** – hành vi mặc định.

Ví dụ: buying service gửi giao dịch vào SNS topic, dạng: order number, product (ví dụ bút chì), quantity 4, **state: Placed**.
- Muốn một SQS queue **chỉ cho đơn Placed**: subscribe queue vào topic và áp **filter policy** JSON với `State = Placed` → chỉ message khớp mới vào queue.
- Một SQS queue cho **đơn Cancelled** với filter policy riêng, cùng từ topic đó → hai queue Placed và Cancelled **không có cùng message**.
- Dùng chính filter Cancelled để tạo **email subscription** cho đơn bị hủy.
- Filter cho **Declined** với một queue khác.
- Hoặc một SQS queue **không có filter** để nhận **tất cả**.

Kết hợp fan-out, message filtering, FIFO queue và FIFO topic cho rất nhiều khả năng, và **đề thi sẽ cố kiểm tra tất cả**.

---

## 2. Phân tích & tóm tắt kiến thức

### Sơ đồ fan-out cơ bản
```text
                         ┌──► SQS (Fraud)     ──► Fraud service
Buying service ─► SNS ───┤
                         └──► SQS (Shipping)  ──► Shipping service
                         (+ thêm queue bất cứ lúc nào)
```
⚠️ Mỗi SQS queue phải có **Access Policy** cho phép `sns.amazonaws.com` gọi `sqs:SendMessage` từ ARN của topic:
```json
{
  "Effect": "Allow",
  "Principal": { "Service": "sns.amazonaws.com" },
  "Action": "sqs:SendMessage",
  "Resource": "arn:aws:sqs:us-east-1:123456789012:fraud-queue",
  "Condition": { "ArnEquals": { "aws:SourceArn": "arn:aws:sns:us-east-1:123456789012:orders-topic" } }
}
```

### Ví dụ Filter Policy
```json
{ "state": ["placed"] }
```
| Subscription | Filter policy | Nhận |
|---|---|---|
| SQS Placed | `state = placed` | Chỉ đơn Placed |
| SQS Cancelled | `state = cancelled` | Chỉ đơn Cancelled |
| Email Cancelled | `state = cancelled` | Email cho đơn Cancelled |
| SQS All | (không có) | **Tất cả** |

### Tổng hợp các biến thể

| Bài toán | Giải pháp |
|---|---|
| 1 message → nhiều queue, không mất dữ liệu | **SNS + SQS fan-out** |
| 1 S3 event (cùng type + prefix) → nhiều đích | **S3 → SNS → nhiều SQS** |
| Lưu message SNS vào S3 / Redshift | **SNS → Kinesis Data Firehose → S3** |
| Fan-out + thứ tự + khử trùng | **SNS FIFO → SQS FIFO** |
| Mỗi subscriber chỉ nhận một phần message | **SNS Message Filtering** (JSON filter policy) |

### 💡 Mẹo thi SAA
- Thấy **"gửi cùng một thông báo tới nhiều SQS queue"** → **fan-out SNS + SQS**.
- **S3 chỉ cho phép 1 event rule cho cùng event type + prefix** → muốn nhiều đích thì đi qua **SNS**.
- **SNS FIFO** cần thứ tự → subscriber là **SQS** (đề thi: SQS FIFO).
- **Cross-region**: SNS có thể đẩy sang SQS ở region khác.

> 📝 Ghi chú: Hiện nay **S3 Event Notifications** cũng có thể gửi tới **Amazon EventBridge**, từ đó định tuyến tới nhiều đích – một cách khác để vượt giới hạn "một rule".

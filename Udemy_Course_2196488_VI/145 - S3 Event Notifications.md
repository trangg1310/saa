# Bài 145 – S3 Event Notifications

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Event** trong S3 là những việc như: **object được tạo**, **object bị xóa**, **object được khôi phục (restore)**, **replication** xảy ra…
- Có thể **lọc** event – vd. chỉ xét object có đuôi **`.jpg`**.
- **Use case**: **phản ứng tự động** với sự kiện trong S3 – vd. **tạo thumbnail** cho mọi ảnh upload lên S3.

### Đích (destination)
- **SNS topic**
- **SQS queue**
- **Lambda function**
(Sẽ học các dịch vụ này sau.)

- Tạo **bao nhiêu S3 event cũng được**, gửi tới đích tùy ý.
- Event thường được gửi tới đích **trong vài giây**, nhưng đôi khi **mất một phút hoặc lâu hơn**.

### Quyền (IAM permissions)
S3 gửi dữ liệu vào SNS/SQS/Lambda → cần quyền:
- **SNS**: gắn **SNS Resource (Access) Policy** vào topic → cho phép S3 bucket gửi message vào topic.
- **SQS**: gắn **SQS Resource Access Policy** → cho phép dịch vụ S3 gửi dữ liệu vào queue.
- **Lambda**: gắn **Lambda Resource Policy** → cho phép S3 **invoke** function.

→ **Không dùng IAM role cho S3**; thay vào đó định nghĩa **resource access policy** trên SNS topic / SQS queue / Lambda function – hoạt động tương tự S3 bucket policy.

### Tích hợp thứ tư: Amazon EventBridge
- **Mọi event** của S3 bucket đều **đổ vào Amazon EventBridge** (khi bật tích hợp).
- Từ EventBridge, đặt **rules** để gửi event tới **hơn 18 dịch vụ AWS** làm đích → mở rộng khả năng của S3 Event Notifications.
- Lợi ích:
  - **Lọc nâng cao**: theo metadata, **kích thước object**, **tên**…
  - **Nhiều đích cùng lúc**: Step Functions, Kinesis Data Streams, Firehose…
  - Tính năng của EventBridge: **archive event**, **replay event**, **giao nhận tin cậy hơn**.

→ Ý chính: phản ứng với sự kiện S3 bằng cách gửi tới **SQS, SNS, Lambda**, hoặc **EventBridge**.

---

## 2. Tóm tắt kiến thức

| Đích | Quyền cần có |
|---|---|
| **SNS** | SNS **resource access policy** |
| **SQS** | SQS **resource access policy** |
| **Lambda** | Lambda **resource policy** |
| **EventBridge** | Bật tích hợp → rules → **18+ dịch vụ** |

| | S3 Event Notifications trực tiếp | Qua **EventBridge** |
|---|---|---|
| Đích | SNS, SQS, Lambda | **18+ dịch vụ** |
| Lọc | Prefix/suffix | **Metadata, size, name…** |
| Khác | — | **Archive, replay**, nhiều đích, tin cậy hơn |

### Mẹo thi SAA
- "Tạo thumbnail tự động khi upload ảnh" → **S3 Event → Lambda** (hoặc SQS).
- Event không tới được SQS/SNS → thiếu **resource access policy** (không phải IAM role).
- "Gửi tới Step Functions/Kinesis, lọc phức tạp, replay" → **EventBridge**.

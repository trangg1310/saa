# Bài 146 – Thực hành S3 Event Notifications

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo bucket
Tạo bucket `stephane-v3-events-notifications` ở Ireland → Create.

### Hai lựa chọn
Bucket → **Properties** → kéo xuống **Event notifications**:
1. **Create event notification** (sẽ làm ngay).
2. **Amazon EventBridge**: bật **"Send notifications to Amazon EventBridge for all events in this bucket"** → On là xong; sau đó dùng EventBridge để bắt event của bucket.

Giảng viên làm cách đơn giản hơn: tạo event notification gửi tới **SQS**.

### Cấu hình event notification
- Tên **DemoEventNotification**; có thể đặt **prefix**, **suffix** (không dùng).
- **Event types**: **All object create events** – mỗi khi object được tạo sẽ sinh một event. Có thể chọn chi tiết hơn, hoặc thêm **object removal**, **object restore**… (danh sách bên phải cho thấy rất nhiều loại event).
- **Destination**: **Lambda function**, **SNS topic**, **SQS queue** → chọn **SQS queue**. Nhưng cần **tạo queue** và **cho phép S3 publish** message vào đó.

### Tạo SQS queue
Vào **Amazon SQS** → **Create queue** tên **DemoS3Notification** → Create.

### Gặp lỗi quyền
Quay lại S3, refresh, chọn queue **DemoS3Notification** → **Save** → lỗi: **"Unable to validate the following destination configurations"** – SQS queue chưa chấp nhận message từ S3 bucket.

### Sửa access policy của SQS
SQS queue → **Edit** → **Access policy** → dùng **Policy Generator**:
- Type: **SQS Queue Policy**.
- Effect **Allow**, Principal **`*`** (rất rộng, chỉ để demo).
- Action **SendMessage**.
- ARN: copy **ARN của queue**.
- Add statement → Generate policy → dán vào access policy → Save.
(Policy này cho **bất kỳ ai** ghi vào queue – rất permissive nhưng chạy được.)

Quay lại S3 → Save changes → **thành công**.

### Kiểm tra
- SQS → **Send and receive messages** → **Poll for messages**: có một message do S3 gửi – **test event** để kiểm tra kết nối → xóa message này.
- Upload `coffee.jpg` vào bucket.
- Poll lại → có message mới: `"eventName": "ObjectCreated:Put"` và **key** là `coffee.jpg` → event được đẩy vào SQS. (Thực tế có thể xử lý message này để tạo thumbnail.)
- Xóa message.

Nhớ: gửi được tới **SQS, SNS, Lambda**, hoặc gửi **mọi event** tới **EventBridge** để xử lý thêm và tới nhiều đích hơn.

---

## 2. Tóm tắt

| Bước | Thao tác |
|---|---|
| 1 | Bucket → Properties → **Event notifications → Create** |
| 2 | Event types: **All object create events** |
| 3 | Tạo **SQS queue** |
| 4 | Sửa **SQS access policy**: Allow `SendMessage` (tốt nhất giới hạn `aws:SourceArn` = ARN bucket) |
| 5 | Chọn queue làm destination → Save |
| 6 | Upload object → **Poll** SQS → thấy `ObjectCreated:Put` |

### Policy SQS an toàn hơn (thực tế)
```json
{
  "Effect": "Allow",
  "Principal": { "Service": "s3.amazonaws.com" },
  "Action": "sqs:SendMessage",
  "Resource": "arn:aws:sqs:eu-west-1:<account-id>:DemoS3Notification",
  "Condition": { "ArnEquals": { "aws:SourceArn": "arn:aws:s3:::stephane-v3-events-notifications" } }
}
```

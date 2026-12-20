# Bài 189 – Amazon SNS (Simple Notification Service)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về **Amazon SNS**. Nếu lần này bạn muốn gửi **một message** và có **rất nhiều người nhận** thì sao?

Có thể tích hợp trực tiếp: ứng dụng **buying service** gửi email thông báo, rồi gửi message tới **fraud service** (chống gian lận), gửi tới **shipping service**, có khi gửi cả vào một SQS queue. Cách này **cồng kềnh**: mỗi lần thêm service nhận mới, bạn phải viết thêm tích hợp.

Thay vào đó, dùng **Pub/Sub** (**Publish-Subscribe**). Buying service gửi message vào một **SNS topic** – tức **publish** message vào topic. Topic có nhiều **subscriber**, mỗi subscriber nhận được message từ topic và dùng cho mình. Đó là **pattern Pub/Sub**.

### Cách hoạt động
- **Event producer** chỉ gửi message tới **một SNS topic**.
- **Event receiver** (các **subscription**) lắng nghe thông báo từ topic.
- Mỗi subscriber nhận **tất cả** message gửi vào topic – trừ khi dùng tính năng **lọc message (message filtering)**, điều này cũng làm được.

**Giới hạn:** tới **12.000.000+ subscription mỗi topic** – rất nhiều, con số có thể thay đổi theo thời gian. Mỗi account có tới **100.000 topic**, có thể xin tăng. Đề thi **không hỏi** về các giới hạn này, chỉ để bạn có khái niệm.

### Subscriber có thể là gì
- Gửi **email** trực tiếp từ SNS;
- **SMS** và **mobile notification** (thông báo đẩy);
- **HTTP / HTTPS endpoint**;
- Tích hợp với dịch vụ AWS: **SQS** (gửi thẳng vào queue), **Lambda** (chạy code sau khi nhận message), **Kinesis Data Firehose** (để đẩy dữ liệu vào **S3** hoặc **Redshift**).

### Nguồn gửi vào SNS
Rất nhiều dịch vụ AWS gửi thông báo thẳng vào SNS: **CloudWatch Alarms**, **thông báo của ASG**, **thay đổi trạng thái CloudFormation**, **Budgets**, **S3 bucket**, **DMS**, **Lambda**, **DynamoDB**, **RDS events**… Không cần nhớ hết: hễ có thông báo nào đó xảy ra trong AWS, dịch vụ sẽ gửi tới SNS topic được chỉ định.

### Cách publish
- **Topic Publish** (qua SDK): tạo topic → tạo một hoặc nhiều subscription → publish vào topic. Mọi subscriber tự động nhận message.
- **Direct Publish** (cho SDK mobile app): tạo **platform application**, **platform endpoint**, rồi publish vào platform endpoint. Hoạt động với **Google GCM**, **Apple APNS**, **Amazon ADM** – các cách để app mobile nhận thông báo.

### Bảo mật
Giống SQS:
- **Encryption in-flight** mặc định (HTTPS API);
- **Encryption at-rest** bằng **KMS key**;
- **Client-side encryption** nếu client muốn – client tự chịu trách nhiệm mã hóa/giải mã.

**Access control:**
- **IAM policy** là trung tâm – mọi SNS API được điều khiển bởi IAM policy.
- **SNS Access Policy** (giống **S3 bucket policy**): hữu ích cho **cross-account access** tới SNS topic, hoặc cho **dịch vụ khác** như **S3 event** ghi vào SNS topic.

---

## 2. Phân tích & tóm tắt kiến thức

### Tích hợp trực tiếp vs Pub/Sub
```text
Trực tiếp (cồng kềnh):                 Pub/Sub với SNS:
Buying ─► Email                         Buying ─► SNS Topic ─┬─► Email
       ─► Fraud service                                       ├─► Fraud service
       ─► Shipping service                                    ├─► Shipping service
       ─► SQS                                                 └─► SQS
(mỗi receiver mới = sửa code)           (thêm receiver = thêm subscription)
```

### Subscriber của SNS (cần nhớ)

| Nhóm | Subscriber |
|---|---|
| Con người | **Email**, **Email-JSON**, **SMS**, **Mobile push** |
| Web | **HTTP / HTTPS** endpoint |
| Dịch vụ AWS | **SQS**, **Lambda**, **Kinesis Data Firehose** (→ S3, Redshift…) |

### Bảo mật SNS = giống SQS

| Lớp | Cơ chế |
|---|---|
| In-flight | HTTPS (mặc định) |
| At-rest | KMS |
| Client-side | Client tự làm |
| Quyền gọi API | IAM policy |
| Cross-account / dịch vụ khác publish vào | **SNS Access Policy** (resource-based) |

### 💡 Mẹo thi SAA
- **"Một message → nhiều người nhận / nhiều hệ thống"** → **SNS (pub/sub)**.
- SNS **đẩy (push)**, SQS thì consumer **kéo (pull)**.
- SNS **không lưu trữ** message (không persistence) – muốn bền vững thì kết hợp **SNS + SQS (fan-out)**, bài 190.
- **S3 event → SNS** cần SNS Access Policy cho phép S3 publish.

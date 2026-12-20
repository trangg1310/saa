# Bài 362 – Xử lý sự kiện (Event Processing) trên AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Các khả năng xử lý sự kiện trên AWS và ràng buộc đi kèm.

### SQS + Lambda
- Sự kiện được đưa vào **SQS queue**; **Lambda poll** queue.
- Có lỗi → message **quay lại queue**, Lambda **thử lại**… có thể thành **vòng lặp vô hạn**.
- Nếu một message có vấn đề lớn → cấu hình SQS gửi message vào **Dead Letter Queue (DLQ)** sau, ví dụ, **5 lần thử** – lối thoát.

### SQS FIFO + Lambda
- **FIFO** = first in, first out → message được xử lý **theo thứ tự**.
- Lambda thử đi thử lại; vì phải xử lý theo thứ tự, nếu **một message không qua được** → **chặn (blocking)** mãi mãi, **toàn bộ queue bị kẹt**.
- Một lần nữa, dùng **DLQ** để đẩy các message lỗi ra, cho function tiếp tục xử lý.

### SNS + Lambda
- Message qua SNS rồi được gửi **bất đồng bộ (asynchronously)** tới Lambda.
- Lambda có **hành vi retry khác**: không xử lý được thì **retry nội bộ 3 lần**. Vẫn thất bại → **message bị bỏ**, hoặc cấu hình **DLQ** – lần này **ở cấp Lambda service** – gửi message vào ví dụ SQS queue để xử lý sau.

→ Kiến trúc khác nhau: với **SQS**, DLQ **đặt ở phía SQS**; với **Lambda (async)**, DLQ **đặt ở phía Lambda**.

### Fan-out pattern
Làm sao gửi dữ liệu tới **nhiều SQS queue**?
- **Cách 1**: ứng dụng có **AWS SDK**, gửi message vào queue 1, rồi queue 2, rồi queue 3. Chạy được nhưng **không tin cậy**: ứng dụng crash sau khi gửi queue 2 → queue 3 không bao giờ nhận → nội dung các queue khác nhau. Không đẹp.
- **Cách 2 – Fan-out**: **SNS topic** ở giữa, các SQS queue là **subscriber** của topic. Mỗi lần gửi message vào SNS topic, **SNS gửi tới tất cả SQS queue** → **đảm bảo cao hơn**. Ứng dụng chỉ cần **put vào SNS topic**. Mẫu thiết kế **rất phổ biến** trên AWS.

### S3 Event Notifications
- Phản ứng với sự kiện trên bucket: **object được tạo, xóa, restore, replication**…; **lọc theo tên** (prefix/suffix).
- Use case: **tạo thumbnail** cho ảnh upload lên S3.
- Đích: **SNS, SQS, Lambda**; tạo **bao nhiêu S3 event tùy ý**.
- Thường gửi trong **vài giây**, đôi khi **một phút hoặc lâu hơn**.
- Nhớ **ba tích hợp** này.

### S3 + EventBridge
- **Mọi sự kiện** của bucket được gửi tới **Amazon EventBridge**; dùng **rule** gửi tới **hơn 18 dịch vụ AWS** làm đích.
- Vì sao dùng EventBridge:
  - **Lọc nâng cao bằng JSON rule**: metadata, **kích thước object**, tên…;
  - Gửi tới **nhiều đích cùng lúc**: **Step Functions, Kinesis Streams, Data Firehose**…;
  - Khả năng của EventBridge: **archive, replay**, **gửi sự kiện tin cậy**.

### Chặn bắt API call bằng EventBridge + CloudTrail
- **Chặn bắt bất kỳ API call nào** nhờ tích hợp với **CloudTrail**.
- Ví dụ: phản ứng khi user **xóa bảng DynamoDB** (API **DeleteTable**) → API call được ghi trong CloudTrail (mọi API call đều được ghi) → kích hoạt sự kiện trong **EventBridge** → tạo cảnh báo qua **SNS**.

### Sự kiện từ bên ngoài
Ví dụ dùng **API Gateway**: client gửi request vào API Gateway → API Gateway gửi message vào **Kinesis Data Streams** → bản ghi tới **Data Firehose** → dữ liệu vào **S3**.

---

## 2. Phân tích & tóm tắt kiến thức

### DLQ đặt ở đâu?

| Mô hình | Gọi Lambda | Retry | DLQ ở |
|---|---|---|---|
| **SQS → Lambda** | **Poll** (event source mapping) | Đến khi hết `maxReceiveCount` | **Phía SQS** (redrive policy) |
| **SQS FIFO → Lambda** | Poll, **theo thứ tự** | Message lỗi **chặn cả nhóm** | **Phía SQS** |
| **SNS → Lambda** | **Async** | **Lambda tự retry** (mặc định 2 lần thêm) | **Phía Lambda** (DLQ / on-failure destination) |

### Fan-out
```text
         ┌──► SQS queue A ──► consumer A
App ──► SNS topic ──► SQS queue B ──► consumer B
         └──► SQS queue C ──► consumer C
(thay vì App tự gửi 3 lần → có thể lệch dữ liệu khi crash)
```

### S3 Event Notifications vs EventBridge

| | **S3 Event Notifications** | **S3 → EventBridge** |
|---|---|---|
| Đích | **SNS, SQS, Lambda** | **18+ dịch vụ** (Step Functions, Kinesis, Firehose…) |
| Lọc | Prefix / suffix | **JSON rule nâng cao** (metadata, size…) |
| Nhiều đích | Theo từng cấu hình | **Nhiều target / rule** |
| Archive & replay | ❌ | ✅ |

### Các mẫu cần nhớ
```text
CloudTrail (API call) ──► EventBridge rule ──► SNS / Lambda       (phản ứng với hành động)
Client ──► API Gateway ──► Kinesis Data Streams ──► Firehose ──► S3 (ingest sự kiện ngoài)
```

### 💡 Mẹo thi SAA
- **"Gửi một sự kiện tới nhiều hệ thống xử lý độc lập, tin cậy"** → **SNS + SQS fan-out**.
- **"Message lỗi làm kẹt SQS FIFO"** → **DLQ**.
- **"Lọc sự kiện S3 theo kích thước object / gửi tới Step Functions"** → **EventBridge**.
- **"Cảnh báo khi ai đó xóa bảng DynamoDB"** → **CloudTrail + EventBridge + SNS**.

> 📝 Ghi chú: Với Lambda gọi async, mặc định Lambda **thử lại thêm 2 lần** (tổng cộng 3 lần chạy). Ngoài DLQ, AWS khuyến nghị dùng **Lambda Destinations (on-failure)**.

# Bài 266 – CloudWatch Logs

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**CloudWatch Logs** là nơi hoàn hảo để **lưu log ứng dụng** trên AWS.

### Khái niệm
- **Log group**: tên tùy ý, thường đại diện cho **một ứng dụng**.
- **Log stream**: nhiều log stream trong một log group, đại diện cho **instance log** trong ứng dụng, **file log** cụ thể, hoặc **container** cụ thể trong cluster.
- **Chính sách hết hạn (expiration/retention)**: giữ **vĩnh viễn**, hoặc hết hạn từ **1 ngày đến 10 năm**.
- **Đích gửi log**: **export theo lô** vào **S3**, hoặc **stream** vào **Kinesis Data Streams, Kinesis Data Firehose, Lambda, OpenSearch**.
- Mọi log **mã hóa mặc định**; có thể dùng **KMS** với key của mình.

### Nguồn log
- **SDK**, **CloudWatch Logs Agent**, **CloudWatch Unified Agent** (Unified Agent gửi log vào CloudWatch; Logs Agent cũ coi như **đã lỗi thời**);
- **Elastic Beanstalk**: thu log từ ứng dụng;
- **ECS**: log từ container;
- **Lambda**: log từ function;
- **VPC Flow Logs**: metadata lưu lượng mạng VPC;
- **API Gateway**: mọi request tới API Gateway;
- **CloudTrail**: gửi log dựa trên bộ lọc;
- **Route 53**: log mọi truy vấn DNS.

### CloudWatch Logs Insights
Khả năng **truy vấn** trong CloudWatch Logs: viết query, chọn khung thời gian → kết quả dạng **visualization**, xem được các dòng log tạo ra nó; **export** kết quả hoặc **thêm vào dashboard** để chạy lại.
- Nhiều query mẫu: **25 sự kiện gần nhất**, số sự kiện có **exception/error**, tìm theo **IP**…
- **Ngôn ngữ truy vấn chuyên biệt**; các trường được **tự phát hiện**; lọc theo điều kiện, **tính thống kê tổng hợp**, sắp xếp, giới hạn số sự kiện…
- **Lưu query**, thêm vào **dashboard**; query **nhiều log group cùng lúc**, kể cả **ở account khác**.
- Nhớ: Logs Insights là **engine truy vấn**, **không phải real-time** – chỉ query **dữ liệu lịch sử** lúc chạy query.

### Export sang S3
- **Batch export** toàn bộ log vào S3, có thể mất **tới 12 giờ**. API: **`CreateExportTask`**.
- Vì là batch nên **không real-time hay near real-time**.

### Subscription (real-time)
Muốn **stream real-time** → dùng **CloudWatch Logs Subscription** để xử lý và phân tích:
- Gửi tới **Kinesis Data Streams**, **Kinesis Data Firehose**, hoặc **Lambda**.
- **Subscription filter**: chỉ định loại sự kiện log nào được gửi đi.
- **KDS**: tốt nếu muốn tích hợp với Firehose, Kinesis Data Analytics, EC2, Lambda.
- **Firehose**: gửi **gần real-time** vào **S3**, **OpenSearch**…
- **Lambda**: tự viết, hoặc dùng **Lambda managed** gửi real-time vào **OpenSearch**.

### Gom log đa account / đa region
Nhờ subscription filter, có thể **gom (aggregate)** log từ nhiều account và region về **một đích chung**, ví dụ **Kinesis Data Stream** ở một account → **Firehose** → **S3** gần real-time.

**Cơ chế cross-account:**
- Account gửi (sender) và account nhận (recipient).
- Tạo **subscription filter** ở sender, gửi tới **subscription destination** – đại diện ảo cho **Kinesis Data Stream** ở recipient.
- Gắn **destination access policy** cho phép account gửi ghi vào destination.
- Tạo **IAM role** ở recipient có quyền ghi record vào KDS, và đảm bảo role này được account gửi **assume**.

---

## 2. Phân tích & tóm tắt kiến thức

### Cấu trúc
```text
Log group (vd /aws/lambda/HelloWorld)
 ├─ Log stream (instance / file / container)
 │    └─ log events (timestamp + message)
 └─ Retention: never expire | 1 ngày → 10 năm · KMS encryption
```

### Export vs Subscription

| | **Export to S3** | **Subscription Filter** |
|---|---|---|
| Kiểu | **Batch** (`CreateExportTask`) | **Real-time stream** |
| Độ trễ | Tới **12 giờ** | Real-time / near real-time |
| Đích | **S3** | **KDS**, **Firehose**, **Lambda** (→ OpenSearch, S3…) |

### Gom log cross-account
```text
Account A (sender)                                Account B (recipient)
CloudWatch Logs ─► Subscription Filter ─► Subscription Destination ─► Kinesis Data Streams ─► Firehose ─► S3
                                          (Destination Access Policy)   (IAM Role assume bởi A)
```

### 💡 Mẹo thi SAA
- **"Gửi log real-time tới đích khác"** → **Subscription Filter** (không phải export S3).
- **"Lưu trữ log dài hạn rẻ"** → export S3 (batch) hoặc Firehose → S3.
- **"Truy vấn log bằng ngôn ngữ query"** → **Logs Insights** (không real-time).
- **"Tập trung log nhiều account/region"** → **subscription + destination cross-account**.

# Bài 251 – Kiến trúc: Pipeline nạp Big Data

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về một kiến trúc khác: **pipeline nạp big data (Big Data Ingestion Pipeline)**.

### Yêu cầu
- Pipeline **hoàn toàn serverless**, AWS quản lý hoàn toàn;
- **Thu thập dữ liệu thời gian thực**;
- **Biến đổi** dữ liệu;
- **Query** dữ liệu đã biến đổi bằng **SQL**;
- **Báo cáo** tạo từ các query có thể **lưu trong S3**;
- **Nạp vào data warehouse** và **tạo dashboard**.
Tóm lại là các bài toán big data quen thuộc: **ingestion, collection, transformation, querying, analysis**.

### Xây dựng pipeline
**1. Thiết bị IoT → IoT Core.** Giả sử producer là **thiết bị IoT**. AWS có dịch vụ **IoT Core** giúp **quản lý thiết bị IoT** – nhớ điều này khi đi thi. Thiết bị gửi dữ liệu **thời gian thực** tới IoT Core.

**2. IoT Core → Kinesis Data Streams.** IoT Core gửi thẳng vào **Kinesis Data Stream** – cho phép đưa big data **real-time, rất nhanh** vào Kinesis.

**3. Kinesis → Data Firehose → S3 (ingestion bucket).** Kinesis nói chuyện với **Kinesis Data Firehose**; Firehose, ví dụ **mỗi 1 phút**, đổ dữ liệu vào **S3 bucket** – **ingestion bucket**. Vậy là có cả pipeline đưa rất nhiều dữ liệu từ rất nhiều thiết bị theo thời gian thực vào S3 mỗi phút. Ngoài ra có thể **làm sạch/biến đổi nhanh** dữ liệu bằng **Lambda** gắn trực tiếp với Firehose.

**4. S3 → (SQS) → Lambda.** Từ ingestion bucket, có thể kích hoạt **SQS queue** (tùy chọn) → SQS kích hoạt **Lambda**. Nói "tùy chọn" vì S3 có thể **kích hoạt Lambda trực tiếp**, tôi chỉ muốn cho thấy khả năng dùng SQS.

**5. Lambda → Athena.** Lambda kích hoạt **Athena SQL query**, query kéo dữ liệu từ ingestion bucket – hoàn toàn serverless. **Kết quả** đi vào **reporting bucket** – một S3 bucket khác.

**6. Trực quan hóa / data warehouse.** Dữ liệu đã được báo cáo, làm sạch, phân tích:
- **Trực quan hóa trực tiếp** bằng **QuickSight** (dữ liệu trong S3);
- Hoặc **nạp vào data warehouse** đúng nghĩa như **Redshift** để phân tích; Redshift cũng làm **nguồn cho QuickSight**.

### Tổng kết pipeline
- **IoT Core** thu thập dữ liệu từ rất nhiều thiết bị IoT.
- **Kinesis** tuyệt vời cho **thu thập real-time**.
- **Firehose** giúp **giao dữ liệu vào S3 gần thời gian thực** – **1 phút** là tần suất thấp nhất chọn được.
- **Lambda** giúp Firehose **biến đổi dữ liệu**.
- **S3** kích hoạt thông báo tới **SQS, SNS hoặc Lambda**; Lambda có thể subscribe SQS (hoặc nối S3 trực tiếp với Lambda).
- **Athena** là dịch vụ **SQL serverless**, lưu kết quả **trở lại S3**.
- **Reporting bucket** chứa dữ liệu đã phân tích; dùng **QuickSight** để trực quan hóa, hoặc **Redshift** để phân tích sâu hơn.

---

## 2. Phân tích & tóm tắt kiến thức

### Sơ đồ pipeline
```text
IoT devices ─► AWS IoT Core ─► Kinesis Data Streams ─► Data Firehose ─(mỗi ~1 phút)─► S3 (ingestion)
                                                           │                              │
                                                     Lambda (transform)            S3 event
                                                                                      ▼
                                                                         (SQS tùy chọn) ─► Lambda
                                                                                      │
                                                                               Athena SQL query
                                                                                      ▼
                                                                              S3 (reporting)
                                                                                 │        │
                                                                         QuickSight    Redshift ─► QuickSight
```

### Vai trò từng dịch vụ

| Tầng | Dịch vụ | Vai trò |
|---|---|---|
| Thiết bị | **IoT Core** | Quản lý & nhận dữ liệu thiết bị IoT |
| Thu thập real-time | **Kinesis Data Streams** | Ingest nhanh, khối lượng lớn |
| Giao dữ liệu | **Data Firehose** | Đổ vào S3 **near real-time** (+ Lambda transform) |
| Lưu trữ | **S3** (ingestion, reporting) | Data lake |
| Kích hoạt | S3 event → **SQS/SNS/Lambda** | Tự động hóa |
| Truy vấn | **Athena** | SQL serverless, ghi kết quả về S3 |
| Phân tích | **Redshift** | Data warehouse |
| Trực quan | **QuickSight** | Dashboard |

> 📝 Ghi chú: Bài giảng nói Firehose xả tối thiểu mỗi **1 phút**; hiện Firehose hỗ trợ **buffer interval từ 0 giây** (zero buffering) cho một số đích, nhưng đề SAA vẫn coi Firehose là **near real-time**.

### 💡 Mẹo thi SAA
- **"Pipeline big data serverless: thu thập real-time → lưu → query SQL → dashboard"** → **IoT Core / KDS → Firehose → S3 → Athena → QuickSight (+ Redshift)**.
- Thiết bị **IoT** → nghĩ **AWS IoT Core**.

# Bài 221 – Amazon DynamoDB: Tính năng nâng cao

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về các tính năng nâng cao của DynamoDB có thể xuất hiện trong đề.

### 1. DynamoDB Accelerator (DAX)
**Cache in-memory** cho DynamoDB: **fully managed**, **high availability**, **liền mạch**.
- Nếu table có **rất nhiều lượt đọc**, tạo **DAX cluster** để giải quyết **tắc nghẽn đọc** bằng cách **cache dữ liệu**.
- Có **độ trễ micro-giây** cho dữ liệu đã cache – **từ khóa cần để ý** trong đề.
- **Không phải đổi logic ứng dụng**, vì DAX **tương thích với DynamoDB API hiện có**.
- Ứng dụng kết nối tới DAX cluster (gồm vài cache node), phía sau DAX nối với table.
- Cache có **TTL mặc định 5 phút**, có thể đổi.

**Tại sao dùng DAX mà không dùng ElastiCache?** DAX đứng trước DynamoDB, rất hữu ích để cache **từng object**, **query** và **scan**. Nhưng nếu muốn lưu **kết quả tổng hợp (aggregation)** – ví dụ một phép tính lớn trên DynamoDB – thì **ElastiCache** là cách tốt. Chúng **không thay thế nhau** mà **bổ sung cho nhau**. Nhưng phần lớn, để cache trên DynamoDB, dùng **DAX**.

### 2. Stream Processing
Có một **luồng (stream) mọi thay đổi** trên table: **create, update, delete**. Use case:
- **Phản ứng thời gian thực** với thay đổi, ví dụ gửi email chào mừng khi có user mới;
- **Phân tích sử dụng thời gian thực**;
- **Chèn dữ liệu vào table phái sinh**;
- **Nhân bản cross-region**;
- **Gọi Lambda** khi có thay đổi.

Hai loại:
- **DynamoDB Streams**: **retention 24 giờ**, **số consumer giới hạn**, dùng rất nhiều với **Lambda trigger**; hoặc tự đọc bằng **DynamoDB Streams Kinesis Adapter**.
- **Kinesis Data Streams** (gửi thay đổi thẳng vào KDS): **retention tới 1 năm**, **số consumer cao hơn nhiều**, nhiều cách xử lý hơn: Lambda, Kinesis Data Analytics, **Kinesis Data Firehose**, **Glue Streaming ETL**…

**Sơ đồ:** ứng dụng thực hiện create/update/delete trên table → đi vào DynamoDB Streams hoặc Kinesis Data Streams.
- Với **KDS** → **Kinesis Data Firehose** → **Redshift** (phân tích), **S3** (lưu trữ), **OpenSearch** (index & tìm kiếm).
- Với **DynamoDB Streams** → lớp xử lý: **KCL Adapter** chạy trên **EC2** hoặc **Lambda** → gửi thông báo qua **SNS**, lọc/biến đổi vào **table DynamoDB khác**, hoặc gửi vào **OpenSearch**…

### 3. Global Tables
Table được **nhân bản qua nhiều region**, ví dụ us-east-1 và ap-southeast-2, với **nhân bản hai chiều** → có thể **ghi vào table ở cả hai region**.
- Mục đích: DynamoDB truy cập với **độ trễ thấp ở nhiều region**.
- Là nhân bản **Active-Active**: ứng dụng **đọc và ghi ở bất kỳ region nào**.
- Để bật Global Tables, **phải bật DynamoDB Streams trước** – đó là hạ tầng nền để nhân bản.

### 4. Time To Live (TTL)
**Tự động xóa item sau một mốc thời gian hết hạn.** Ví dụ table **SessionData** có attribute **ExpTime** (TTL) chứa **timestamp**. Khi thời gian hiện tại (**Epoch timestamp**) vượt ExpTime, item **hết hạn** và **cuối cùng bị xóa** qua một tiến trình xóa.

Use case:
- Chỉ giữ **item mới nhất**;
- **Tuân thủ quy định**, ví dụ xóa dữ liệu sau 2 năm;
- **Rất phổ biến trong đề**: **quản lý web session** – người dùng đăng nhập, session được giữ ở nơi trung tâm như DynamoDB trong 2 giờ, mọi ứng dụng truy cập được; sau 2 giờ không gia hạn thì hết hạn và bị xóa.

### 5. Backup & Disaster Recovery
- **Continuous backup với Point-in-Time Recovery (PITR)**: bật tùy chọn, cho **35 ngày gần nhất**; khôi phục về **bất kỳ thời điểm nào** trong cửa sổ đó. Khôi phục sẽ **tạo table mới**.
- **On-demand backup**: backup dài hạn, **giữ tới khi bạn xóa**. Backup **không ảnh hưởng hiệu năng hay độ trễ** của table.
- **AWS Backup**: quản lý backup tốt hơn – **lifecycle policy**, **copy backup sang region khác** cho DR. Khôi phục cũng **tạo table mới**.

### 6. Tích hợp với Amazon S3
**Export table ra S3:**
- **Phải bật PITR**; export **thời điểm bất kỳ trong 35 ngày** gần nhất.
- **Không ảnh hưởng read capacity** hay hiệu năng.
- Dùng để **phân tích dữ liệu** (ví dụ query bằng **Athena**), giữ **snapshot cho audit**, hoặc **ETL** lớn trước khi import lại vào table mới.
- Định dạng: **DynamoDB JSON** hoặc **ION**.

**Import từ S3:**
- Định dạng **CSV, JSON, ION** → vào **table DynamoDB mới**.
- **Không tiêu tốn write capacity**, **tạo table mới**.
- Lỗi import được ghi vào **CloudWatch Logs**.

---

## 2. Phân tích & tóm tắt kiến thức

### DAX vs ElastiCache

| | **DAX** | **ElastiCache** |
|---|---|---|
| Đối tượng cache | Item, **query**, **scan** của DynamoDB | **Kết quả tổng hợp**, dữ liệu tùy ý |
| Độ trễ | **Micro-giây** | Sub-ms |
| Đổi code | **Không** (API tương thích DynamoDB) | Có (logic cache trong app) |
| TTL mặc định | **5 phút** | Tùy cấu hình |

### DynamoDB Streams vs Kinesis Data Streams

| | **DynamoDB Streams** | **Kinesis Data Streams** |
|---|---|---|
| Retention | **24 giờ** | **Tới 1 năm** |
| Consumer | **Giới hạn** | **Nhiều hơn** |
| Xử lý | **Lambda trigger**, KCL Adapter | Lambda, Firehose, Flink, Glue Streaming ETL… |
| Dùng cho | Trigger, **Global Tables** | Phân tích, lưu trữ lâu, nhiều consumer |

### Global Tables
```text
us-east-1  DynamoDB table  ◄══ 2 chiều (Active-Active) ══►  ap-southeast-2 DynamoDB table
           (đọc + ghi)          cần bật DynamoDB Streams             (đọc + ghi)
```

### Backup & Export

| Tính năng | Chi tiết |
|---|---|
| **PITR** | 35 ngày, khôi phục tới từng giây → **table mới** |
| **On-demand backup** | Giữ tới khi xóa, không ảnh hưởng hiệu năng |
| **AWS Backup** | Lifecycle policy, **copy cross-region** |
| **Export to S3** | Cần PITR, **không tốn RCU**, DynamoDB JSON / ION |
| **Import from S3** | CSV / JSON / ION, **không tốn WCU**, **table mới**, lỗi → CloudWatch Logs |

### 💡 Mẹo thi SAA
- **"Micro-second latency / read-heavy DynamoDB, không đổi code"** → **DAX**.
- **"Phản ứng khi item thay đổi"** → **DynamoDB Streams + Lambda**.
- **"Multi-region, đọc/ghi độ trễ thấp ở mọi region, active-active"** → **Global Tables**.
- **"Tự xóa dữ liệu cũ / session hết hạn"** → **TTL**.
- **"Phân tích dữ liệu DynamoDB bằng SQL mà không ảnh hưởng table"** → **Export to S3 + Athena**.

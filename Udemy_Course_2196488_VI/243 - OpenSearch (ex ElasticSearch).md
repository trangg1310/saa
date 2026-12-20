# Bài 243 – Amazon OpenSearch Service (trước đây là ElasticSearch)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon OpenSearch Service** – kế nhiệm của **Amazon ElasticSearch** mà bạn có thể đã nghe. Đổi tên vì **vấn đề license**.

### Tại sao cần OpenSearch
So sánh với **DynamoDB**: chỉ query được theo **primary key** hoặc qua **index**. Với **OpenSearch**, như tên gọi, bạn **tìm kiếm trên bất kỳ trường nào**, kể cả **khớp một phần (partial match)**. Rất phổ biến để **cung cấp chức năng tìm kiếm** cho ứng dụng → dùng OpenSearch **bổ sung** cho một database khác.

Ngoài search, dù tên không nói, bạn còn chạy được **query analytics** trên OpenSearch.

### Đặc điểm
- Hai cách provision:
  - **Managed cluster**: instance vật lý được provision cho bạn, bạn thấy chúng;
  - **Serverless**: AWS lo mọi thứ từ scale tới vận hành.
- Có **ngôn ngữ query riêng**, **không hỗ trợ SQL gốc**, nhưng bật được **tương thích SQL qua plugin**.
- **Nguồn dữ liệu**: **Kinesis Data Firehose, IoT, CloudWatch Logs**, hoặc ứng dụng tự viết.
- **Bảo mật**: tích hợp **Cognito**, **IAM**; mã hóa **at-rest** và **in-flight**.
- **OpenSearch Dashboards** để tạo **trực quan hóa** trên dữ liệu.

### Các pattern phổ biến
**1. DynamoDB + OpenSearch:** DynamoDB chứa dữ liệu – nơi người dùng insert/delete/update. Mọi thay đổi vào **DynamoDB Stream** → **Lambda** đọc → **ghi vào OpenSearch theo thời gian thực**. Ứng dụng giờ **tìm kiếm** được item, ví dụ **tìm một phần theo tên** để ra **item ID**, rồi gọi **DynamoDB** lấy **item đầy đủ**. OpenSearch lo tìm kiếm, còn **nguồn dữ liệu chính vẫn là DynamoDB**.

**2. CloudWatch Logs → OpenSearch:**
- **CloudWatch Logs Subscription Filter** → gửi **real-time** tới **Lambda do AWS quản lý** → Lambda ghi vào OpenSearch theo thời gian thực;
- Hoặc Subscription Filter → **Kinesis Data Firehose** đọc → ghi vào OpenSearch **gần thời gian thực**.

**3. Kinesis Data Streams → OpenSearch:**
- Qua **Kinesis Data Firehose** – **near real-time**, tùy chọn biến đổi bằng Lambda;
- Hoặc **Lambda** đọc data stream **real-time**, viết code tùy biến để ghi vào OpenSearch.

Tất cả pattern trên đều hợp lệ – giờ bạn biết gần như mọi kiến trúc khả dĩ với OpenSearch.

---

## 2. Phân tích & tóm tắt kiến thức

### OpenSearch trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Tên cũ | Amazon Elasticsearch Service |
| Mạnh ở | **Full-text search**, **partial match**, search **bất kỳ trường nào** + analytics |
| Chế độ | **Managed cluster** / **Serverless** |
| Query | Ngôn ngữ riêng (DSL); **SQL qua plugin** |
| Nguồn | Data Firehose, IoT, **CloudWatch Logs**, app |
| Bảo mật | Cognito, IAM, KMS, TLS |
| Trực quan hóa | **OpenSearch Dashboards** |

### Các pattern

| Pattern | Luồng | Độ trễ |
|---|---|---|
| Search cho DynamoDB | DynamoDB → **Streams** → Lambda → OpenSearch; tìm ID ở OpenSearch, lấy item ở DynamoDB | Real-time |
| CloudWatch Logs (1) | Subscription Filter → **Lambda (AWS managed)** → OpenSearch | Real-time |
| CloudWatch Logs (2) | Subscription Filter → **Data Firehose** → OpenSearch | Near real-time |
| Kinesis (1) | KDS → **Data Firehose** (+Lambda transform) → OpenSearch | Near real-time |
| Kinesis (2) | KDS → **Lambda** (code tùy biến) → OpenSearch | Real-time |

### 💡 Mẹo thi SAA
- **"Tìm kiếm full-text / partial match / search theo nhiều trường"** → **OpenSearch** (bổ sung cho DB chính).
- **"Thêm tìm kiếm cho dữ liệu DynamoDB"** → **DynamoDB Streams + Lambda + OpenSearch**.
- **"Phân tích & trực quan hóa log"** → CloudWatch Logs → OpenSearch (+ Dashboards).

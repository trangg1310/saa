# Bài 219 – Amazon DynamoDB

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về một database sẽ xuất hiện **khá nhiều trong đề thi** ở góc độ kiến trúc: **Amazon DynamoDB**.

### Đặc điểm
- **Fully managed**, **high availability**, **nhân bản dữ liệu qua nhiều AZ**.
- DynamoDB đặc biệt vì là **cloud native**, do AWS làm ra (**độc quyền**), và là **NoSQL database** – không phải relational như RDS và Aurora, dù vẫn **hỗ trợ transaction**.
- **Scale tới workload khổng lồ** vì database được **phân tán bên trong**: **hàng triệu request/giây**, **hàng nghìn tỷ hàng**, **hàng trăm TB** lưu trữ.
- Cần nhớ: hiệu năng **single-digit millisecond** (vài mili-giây) – nhanh và **ổn định**.
- Bảo mật: **tích hợp IAM** cho security, authorization, quản trị.
- **Chi phí thấp**, có **auto scaling**, **không bảo trì, không patch**, luôn sẵn sàng. Không cần provision database – nó đã có sẵn; chỉ cần **tạo table** và chọn capacity.
- Hai **table class**: **Standard** cho dữ liệu truy cập thường xuyên, và **Standard-IA (Infrequent Access)** cho dữ liệu ít truy cập.

### Cơ bản
- DynamoDB gồm các **table**, nhưng **không cần tạo database** (khác RDS/Aurora – database chính là dịch vụ DynamoDB).
- Mỗi table có **primary key**, quyết định **lúc tạo**.
- Mỗi table có **vô số item** (tương đương **hàng**); mỗi item có **attribute** (gần như **cột**), nhưng **thêm attribute được theo thời gian** và attribute **có thể null**. Đây là khác biệt lớn với RDS/Aurora: thêm cột ở đó phức tạp và khó tiến hóa schema; ở DynamoDB thêm attribute dễ dàng, không cần điều kiện gì.
- **Kích thước item tối đa: 400 KB** → DynamoDB **không dùng để lưu object rất lớn**.
- Kiểu dữ liệu: **Scalar** (String, Number, Binary, Boolean, Null), **Document** (List, Map), **Set**.

→ Trong đề, DynamoDB là lựa chọn tuyệt vời khi **schema cần tiến hóa nhanh** – tốt hơn Aurora/RDS nhiều. Hãy để ý điều này.

### Ví dụ table
Có **partition key**, tùy chọn **sort key** – hai cái hợp thành **primary key** – rồi các attribute. Trông như database, nhưng attribute có thể null hoặc thêm dần – sức mạnh của DynamoDB.

### Capacity mode cho read/write
**1. Provisioned mode (mặc định):**
- **Provision capacity trước**: chỉ định số lần đọc/ghi mỗi giây → đó là capacity của table. Phải **lên kế hoạch trước**.
- Trả tiền cho mỗi **RCU** (Read Capacity Unit) và **WCU** (Write Capacity Unit) đã provision.
- Có thể **tự điều chỉnh** bằng **auto scaling**: tăng/giảm RCU, WCU theo tải.
- Phù hợp khi tải **dự đoán được**, **tăng giảm êm**, muốn **tiết kiệm chi phí**.

**2. On-Demand mode:**
- Capacity đọc/ghi **tự động scale** theo workload; **không cần lên kế hoạch**; **không có khái niệm RCU/WCU**.
- **Trả đúng mức dùng** – mỗi lần đọc, mỗi lần ghi.
- **Đắt hơn nhiều**, nhưng tuyệt vời cho workload **không dự đoán được** hoặc có **đột biến mạnh, bất ngờ**.

**Từ khóa đề thi:**
- Ứng dụng tăng từ **1.000 lên 1 triệu transaction trong chưa tới một phút** → Provisioned **không scale kịp** → dùng **On-Demand**.
- Workload **gần như không có transaction**, tối đa 4–5 lần/ngày → **On-Demand** rất hợp vì chỉ trả cho 4–5 lần đó.

---

## 2. Phân tích & tóm tắt kiến thức

### DynamoDB vs RDS/Aurora

| | **DynamoDB** | **RDS / Aurora** |
|---|---|---|
| Loại | **NoSQL** (key-value, document) | Relational (SQL) |
| Tạo DB | **Không** – chỉ tạo table | Có |
| Schema | **Linh hoạt**, thêm attribute tùy ý | Cố định, đổi schema khó |
| Scale | Hàng triệu req/s, **serverless** | Giới hạn theo instance |
| Latency | **Single-digit ms** | ms, phụ thuộc query |
| Item/row | Tối đa **400 KB** | – |
| Quản trị | **Không patch, không bảo trì** | Có maintenance window |

### Cấu trúc table
```text
Primary Key = Partition Key (bắt buộc) [+ Sort Key (tùy chọn)]

| user_id (PK) | name           | favorite_movie | age |
|--------------|----------------|----------------|-----|
| stephane_123 | Stephane Maarek| Memento        |     |  ← không có age
| alice_456    | Alice Doe      | Pocahontas     | 23  |
```

### Provisioned vs On-Demand

| | **Provisioned** (mặc định) | **On-Demand** |
|---|---|---|
| Lên kế hoạch | Có (RCU/WCU) | **Không** |
| Scale | Auto scaling (chậm hơn) | **Tức thì** |
| Giá | **Rẻ hơn** (on-demand đắt ~2–3×) | Trả theo request |
| Phù hợp | Tải **ổn định, dự đoán được** | Tải **khó đoán, đột biến**, hoặc **rất ít** |

### Table class

| Class | Dùng khi |
|---|---|
| **Standard** | Dữ liệu truy cập thường xuyên |
| **Standard-IA** | Ít truy cập → **lưu trữ rẻ hơn**, đọc/ghi đắt hơn |

### 💡 Mẹo thi SAA
- **"Schema thay đổi nhanh / linh hoạt"**, **"serverless database"**, **"millisecond latency ở quy mô lớn"** → **DynamoDB**.
- Item > **400 KB** → lưu object vào **S3**, chỉ lưu **metadata/con trỏ** trong DynamoDB.
- **"Tăng đột biến cực nhanh"** hoặc **"rất ít request"** → **On-Demand**; **"tải đều, tối ưu chi phí"** → **Provisioned + Auto Scaling**.

# Bài 353 – AWS Database Migration Service (DMS)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Muốn **migrate database** từ on-premises lên AWS → dùng **DMS – Database Migration Service**.
- Dịch vụ migrate database **nhanh và an toàn**, **resilient** và **tự phục hồi (self-healing)**.
- **Database nguồn vẫn hoạt động** trong suốt quá trình migrate.
- Hỗ trợ nhiều engine:
  - **Homogeneous** (cùng loại): Oracle → Oracle, Postgres → Postgres;
  - **Heterogeneous** (khác loại): ví dụ Microsoft SQL Server → Aurora.
- Hỗ trợ **replication dữ liệu liên tục** bằng **CDC – Change Data Capture**.
- Để dùng DMS, cần tạo **EC2 instance** (replication instance) thực hiện các tác vụ replication.

Đơn giản: database nguồn ở on-prem → EC2 chạy phần mềm DMS **kéo dữ liệu liên tục** từ nguồn và **đẩy vào database đích**.

### Nguồn và đích
Không cần nhớ hết, nhưng cần hiểu khái niệm.

**Nguồn (sources):**
- Database on-prem hoặc trên EC2: **Oracle, SQL Server, MySQL, MariaDB, PostgreSQL, MongoDB, SAP, DB2**;
- Database **Azure**: Azure SQL Database;
- **Amazon RDS** mọi engine kể cả **Aurora**;
- **Amazon S3**, **DocumentDB**.

**Đích (targets):**
- Database on-prem và EC2: Oracle, SQL Server, MySQL, MariaDB, PostgreSQL, SAP;
- Mọi database trên **Amazon RDS**;
- **Redshift, DynamoDB, S3, OpenSearch Service, Kinesis Data Streams, Apache Kafka, DocumentDB, Neptune, Redis, Babelfish**.

Ý chính: DMS lấy một database (ví dụ on-prem) và migrate sang **gần như bất kỳ database nào AWS cung cấp**.

### AWS SCT – Schema Conversion Tool
Nếu **engine nguồn và đích khác nhau** → dùng **AWS SCT** để **chuyển đổi schema** từ engine này sang engine khác.
- **OLTP**: SQL Server hoặc Oracle → MySQL, PostgreSQL, Aurora.
- **Analytics**: Teradata hoặc Oracle → **Amazon Redshift**.
- Ở giữa có DMS, giờ chạy kèm SCT.

Điều cần biết khi đi thi: **không cần SCT nếu migrate cùng engine**. Ví dụ PostgreSQL on-prem → RDS PostgreSQL: cùng engine → **không dùng SCT**. Chỉ cần SCT khi hai database **khác loại**.

### DMS Multi-AZ
Bật **Multi-AZ deployment**: replication instance ở một AZ, **replication đồng bộ** sang AZ khác làm **standby replica**. Lợi ích:
- **chịu được lỗi một AZ**;
- **dự phòng dữ liệu**;
- **loại bỏ I/O freeze**;
- **giảm thiểu latency spike**.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc DMS
```text
Source DB ──► [DMS Replication Instance (EC2) (+SCT nếu khác engine)] ──► Target DB
(on-prem/EC2/RDS/Azure/S3)      Full load + CDC (liên tục)             (RDS/Aurora/Redshift/DynamoDB/S3/Kinesis...)
         ▲ vẫn chạy bình thường
```

### Khi nào cần SCT

| Migration | Cần SCT? |
|---|---|
| PostgreSQL → RDS PostgreSQL | ❌ |
| MySQL → Aurora MySQL | ❌ |
| Oracle → Aurora PostgreSQL | ✅ |
| SQL Server → MySQL | ✅ |
| Teradata / Oracle DW → **Redshift** | ✅ |

### Loại task

| Task | Mô tả |
|---|---|
| **Full load** | Migrate dữ liệu hiện có một lần |
| **Full load + CDC** | Migrate rồi **replicate thay đổi liên tục** |
| **CDC only** | Chỉ replicate thay đổi |

### 💡 Mẹo thi SAA
- **"Migrate database lên AWS, nguồn vẫn hoạt động, downtime tối thiểu"** → **DMS (full load + CDC)**.
- **"Oracle → Aurora PostgreSQL"** → **SCT + DMS**.
- **"Cùng engine"** → **chỉ DMS**, không cần SCT.
- DMS cũng dùng để **stream thay đổi** vào Kinesis/Kafka/S3.

> 📝 Ghi chú: Ngoài replication instance provisioned, DMS hiện có **DMS Serverless** (tự điều chỉnh capacity) và **DMS Schema Conversion** chạy ngay trong console (bản managed của SCT).

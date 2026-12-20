# Bài 240 – Amazon Athena

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Athena** – **dịch vụ query serverless** giúp **phân tích dữ liệu lưu trong S3**. Để phân tích, bạn dùng **SQL chuẩn** để query các file. Phía sau, Athena xây dựng trên engine **Presto**, dùng ngôn ngữ SQL.

Ý tưởng: người dùng (hoặc bạn) đưa dữ liệu vào S3 bucket, rồi dùng Athena **query và phân tích dữ liệu ngay trong S3, không cần di chuyển**.

### Đặc điểm
- **Serverless**, phân tích trực tiếp dữ liệu trong S3.
- Hỗ trợ nhiều định dạng: **CSV, JSON, ORC, Avro, Parquet**…
- **Giá rất đơn giản**: trả một **mức cố định cho mỗi TB dữ liệu được quét**. Không cần provision database vì toàn bộ là serverless.
- Thường dùng với **Amazon QuickSight** để tạo **báo cáo và dashboard**: QuickSight kết nối Athena, Athena kết nối S3.

**Use case:** **ad hoc query**, **business intelligence**, **analytics**, **reporting**, và **phân tích/query log** từ dịch vụ AWS: **VPC Flow Logs**, **log của load balancer**, **CloudTrail trail**…

**Mẹo thi:** hễ cần **phân tích dữ liệu trong S3 bằng engine SQL serverless** → nghĩ **Athena**.

### Cải thiện hiệu năng (đề có hỏi)
1. **Dùng định dạng cột (columnar)** để tiết kiệm chi phí: vì trả tiền theo lượng dữ liệu quét, cần quét ít hơn – định dạng cột chỉ quét **các cột cần thiết**. Định dạng khuyến nghị: **Apache Parquet** và **ORC** → cải thiện hiệu năng rất lớn. Để chuyển file sang Parquet/ORC, dùng dịch vụ như **Glue** – rất hữu ích để chuyển đổi dữ liệu bằng **ETL job**, ví dụ từ CSV sang Parquet.
2. **Nén dữ liệu** để truy xuất ít hơn (có nhiều cơ chế nén).
3. **Phân vùng (partition) dataset** nếu luôn query trên vài cột cụ thể: trong S3, đường dẫn đầy đủ có các dấu `/`, mỗi phần là **tên cột = giá trị**. Khi query, Athena biết chính xác **thư mục nào** trong S3 cần quét.
   Ví dụ: dữ liệu chuyến bay dạng Parquet: `/year=1991/month=1/day=1/`. Khi lọc theo năm, tháng, ngày cụ thể, Athena biết đúng thư mục để lấy dữ liệu → chỉ lấy **một phần nhỏ** dữ liệu.
4. **Dùng file lớn hơn** để giảm overhead: rất nhiều file nhỏ trong S3 khiến Athena kém hiệu quả hơn so với file lớn, ví dụ **128 MB trở lên**, vì file lớn dễ quét và truy xuất hơn.

### Federated Query
Athena query được dữ liệu trong S3, nhưng thực ra còn query được **ở bất cứ đâu**: database **quan hệ hoặc không quan hệ**, object, nguồn dữ liệu tùy biến – trên AWS hay on-premises.

Cách làm: dùng **Data Source Connector** – là một **Lambda function** chạy Federated Query ở dịch vụ khác, ví dụ **CloudWatch Logs, DynamoDB, RDS**… Mỗi Data Source Connector một Lambda function. Qua Athena, bạn chạy query trên **ElastiCache, DocumentDB, DynamoDB, Redshift, Aurora, SQL Server, MySQL, HBase trên EMR**, hoặc **database on-premises**, cùng với S3; có thể **join** và tính toán. Đó là lý do gọi là **Federated Query**. Kết quả query có thể **lưu vào S3** để phân tích sau.

---

## 2. Phân tích & tóm tắt kiến thức

### Athena trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Loại | **Serverless SQL** trên **S3** (engine Presto/Trino) |
| Định dạng | CSV, JSON, **ORC**, Avro, **Parquet** |
| Giá | **~$5 / TB dữ liệu quét** |
| Tích hợp | **QuickSight** (dashboard), **Glue Data Catalog** (schema) |
| Use case | Ad hoc query, BI, phân tích **VPC Flow Logs, ELB logs, CloudTrail** |

### 4 cách tối ưu hiệu năng & chi phí

| Cách | Vì sao |
|---|---|
| **Parquet / ORC** (columnar) | Chỉ quét cột cần → ít dữ liệu, rẻ |
| **Nén** (gzip, snappy, zstd…) | Ít byte hơn |
| **Partition** (`year=/month=/day=`) | Chỉ quét thư mục liên quan |
| **File lớn ≥ 128 MB** | Giảm overhead mở nhiều file |

```text
s3://flights/parquet/year=1991/month=1/day=1/part-0001.parquet
SELECT ... WHERE year=1991 AND month=1 AND day=1  → chỉ quét đúng thư mục này
```

### Federated Query
```text
Athena ─► Lambda (Data Source Connector) ─► DynamoDB / RDS / Aurora / Redshift / ElastiCache /
                                            DocumentDB / CloudWatch Logs / HBase (EMR) / on-prem
       ─► S3
Kết quả ─► S3
```

### 💡 Mẹo thi SAA
- **"Phân tích dữ liệu trong S3 bằng SQL, serverless"** → **Athena**.
- **"Giảm chi phí Athena"** → **Parquet/ORC + partition + nén**; chuyển đổi bằng **Glue**.
- **"Query đồng thời nhiều nguồn (S3 + DynamoDB + RDS...)"** → **Athena Federated Query**.

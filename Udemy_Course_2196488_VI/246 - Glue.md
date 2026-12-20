# Bài 246 – AWS Glue

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **AWS Glue** – dịch vụ **Extract, Transform, Load (ETL)** được quản lý. Rất hữu ích để **chuẩn bị và biến đổi dữ liệu cho analytics**. Là dịch vụ **hoàn toàn serverless**: bạn chỉ cần gửi việc và nó làm.

### Ví dụ 1: Nạp vào Redshift
Có dữ liệu trong **S3** hoặc **RDS**, muốn nạp vào **Redshift data warehouse**: **extract** bằng Glue, **transform** nếu cần (lọc dữ liệu, thêm cột…), rồi **load** kết quả vào Redshift. Tất cả diễn ra trong **Glue ETL**: chỉ cần viết chút code, chạy ETL job là xong.

### Ví dụ 2: Chuyển sang định dạng Parquet (hay gặp trong đề)
Vì sao? **Parquet** là **định dạng cột**, nên dùng với dịch vụ như **Athena** tốt hơn nhiều.
- Ví dụ bạn ghi file **CSV** vào S3 bucket → dùng **Glue ETL** import CSV, **chuyển sang Parquet**, rồi ghi vào **S3 bucket đầu ra**. Athena sẽ phân tích file Parquet hiệu quả hơn nhiều.
- **Tự động hóa**: mỗi khi có file mới trong S3 → **S3 event notification** gửi tới **Lambda** → Lambda **kích hoạt Glue ETL job**. Có thể thay Lambda bằng **EventBridge**.

### Glue Data Catalog
Tính năng **lập danh mục (catalog) dataset**:
- Chạy **Glue Data Crawler**, kết nối tới nhiều nguồn: **S3, RDS, DynamoDB**, hoặc **database JDBC** tương thích (ví dụ on-premises).
- Crawler quét các database và **ghi metadata** (table, cột, kiểu dữ liệu…) vào **Glue Data Catalog** → có đủ database, table, metadata, được **Glue job** dùng để chạy ETL.
- **Athena** dùng Glue Data Catalog phía sau để **khám phá dữ liệu và schema**; **Redshift Spectrum** và **EMR** cũng vậy.
→ Glue Data Catalog là **trung tâm** của nhiều dịch vụ AWS.

### Tính năng khác (biết ở mức cao)
- **Glue Job Bookmarks**: **tránh xử lý lại dữ liệu cũ** khi chạy ETL job mới. Rất quan trọng, có thể có trong đề.
- **Glue DataBrew**: **làm sạch và chuẩn hóa** dữ liệu bằng các phép biến đổi **dựng sẵn**.
- **Glue Studio**: **giao diện đồ họa (GUI)** để tạo, chạy, giám sát ETL job.
- **Glue Streaming ETL**: xây trên **Apache Spark Structured Streaming**; thay vì chạy ETL dạng **batch**, chạy dạng **streaming**. Đọc dữ liệu từ **Kinesis Data Streams**, **Kafka** hoặc **MSK** (Kafka managed trên AWS).

---

## 2. Phân tích & tóm tắt kiến thức

### Glue trong một bảng

| Thành phần | Chức năng |
|---|---|
| **Glue ETL** | ETL **serverless** (Spark/Python) |
| **Data Catalog** | **Metastore trung tâm** – dùng bởi **Athena, Redshift Spectrum, EMR** |
| **Crawlers** | Quét S3, RDS, DynamoDB, JDBC → ghi metadata vào Catalog |
| **Job Bookmarks** | **Không xử lý lại** dữ liệu đã xử lý |
| **DataBrew** | Làm sạch/chuẩn hóa dữ liệu (no-code, dựng sẵn) |
| **Glue Studio** | GUI tạo & giám sát job |
| **Streaming ETL** | ETL real-time từ **Kinesis / Kafka / MSK** |

### Pattern CSV → Parquet cho Athena
```text
Producer ─► S3 (CSV) ─event─► Lambda / EventBridge ─► Glue ETL job ─► S3 (Parquet) ─► Athena
```

### Data Catalog là trung tâm
```text
S3 / RDS / DynamoDB / JDBC ──Crawler──► Glue Data Catalog ◄── Athena
                                               ▲          ◄── Redshift Spectrum
                                               └── Glue ETL ◄── EMR
```

### 💡 Mẹo thi SAA
- **"Chuyển CSV sang Parquet / chuẩn bị dữ liệu cho Athena"** → **Glue ETL**.
- **"Tự động khám phá schema dữ liệu trong S3"** → **Glue Crawler + Data Catalog**.
- **"ETL job không xử lý lại dữ liệu cũ"** → **Job Bookmarks**.
- **"ETL serverless"** → Glue (EMR thì cần cluster).

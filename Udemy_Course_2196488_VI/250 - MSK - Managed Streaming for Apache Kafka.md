# Bài 250 – Amazon MSK (Managed Streaming for Apache Kafka)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Một dịch vụ analytics khác: **Amazon Managed Streaming for Apache Kafka – Amazon MSK**.

**Kafka là gì?** Kafka là **phương án thay thế Amazon Kinesis** – cả hai đều cho phép **stream dữ liệu**.

### Amazon MSK
- Cho bạn **cluster Kafka fully managed** trên AWS; **tạo, cập nhật, xóa cluster** tức thì.
- MSK **tạo và quản lý Kafka broker node** và **ZooKeeper node** trong cluster.
- Triển khai cluster **trong VPC của bạn**, trải **nhiều AZ (tới 3)** để **high availability**.
- **Tự động phục hồi** từ các lỗi Kafka thường gặp.
- Dữ liệu lưu trên **EBS volume** **bao lâu tùy ý**.

Kinh nghiệm cá nhân: cài Apache Kafka **rất khó**, nên chỉ một click là triển khai Kafka trên AWS thì rất tuyệt.

**MSK Serverless**: chạy Kafka trên MSK mà **không provision server**, **không quản lý capacity** – MSK tự provision tài nguyên và **scale compute & storage**.

### Apache Kafka hoạt động thế nào
Kafka cluster gồm **nhiều broker**. **Producer** lấy dữ liệu từ nhiều nơi (Kinesis, IoT, RDS…) và gửi thẳng vào **Kafka topic**, topic được **nhân bản toàn bộ** sang các broker khác. Topic có **stream dữ liệu real-time**; **consumer kéo (poll)** từ topic để tiêu thụ, rồi xử lý hay gửi tới các đích như **EMR, S3, SageMaker, Kinesis, RDS**.

### Kinesis Data Streams vs Amazon MSK
- **Kích thước message**: KDS giới hạn **1 MB**; MSK mặc định 1 MB nhưng **cấu hình được cao hơn**, ví dụ **10 MB**.
- **Đơn vị**: KDS có **Data Streams với Shards**; MSK có **Kafka Topics với Partitions** – khái niệm tương tự.
- **Scale**: KDS **scale lên bằng Shard Splitting**, **scale xuống bằng Merging**. MSK: **chỉ thêm partition** được, **không bớt** được.
- **Mã hóa in-flight**: KDS có TLS; MSK chọn **plaintext hoặc TLS**.
- **Mã hóa at-rest**: cả hai đều có.
- **Retention**: MSK giữ dữ liệu **bao lâu cũng được**, **hơn 1 năm**, miễn trả tiền EBS.

### Producer & Consumer của MSK
- **Produce**: tạo **Kafka Producer**.
- **Consume** – nhiều lựa chọn:
  - **Kinesis Data Analytics for Apache Flink** (ứng dụng Flink đọc trực tiếp từ MSK);
  - **Glue Streaming ETL** (chạy bởi **Apache Spark Streaming**);
  - **Lambda** với **MSK làm event source**;
  - **Kafka consumer tự viết**, chạy ở đâu cũng được: **EC2**, **ECS**, **EKS**.

---

## 2. Phân tích & tóm tắt kiến thức

### KDS vs MSK (học thuộc)

| | **Kinesis Data Streams** | **Amazon MSK** |
|---|---|---|
| Công nghệ | Độc quyền AWS | **Apache Kafka** (mã nguồn mở) |
| Message size | **1 MB** (📝 nay tới 10 MB) | 1 MB mặc định, **cấu hình được (vd 10 MB)** |
| Đơn vị | **Stream / Shard** | **Topic / Partition** |
| Scale lên | **Shard splitting** | **Thêm partition** |
| Scale xuống | **Shard merging** | ❌ **Không bớt partition** |
| In-flight | TLS | **Plaintext hoặc TLS** |
| At-rest | KMS | KMS |
| Retention | **1 → 365 ngày** | **Không giới hạn** (trả EBS) |
| Hạ tầng | Serverless (provisioned/on-demand shard) | Broker trong **VPC**, multi-AZ (≤3), hoặc **MSK Serverless** |

### Consumer của MSK
```text
Kafka Producer ─► MSK topic ─┬─► Managed Service for Apache Flink
                             ├─► Glue Streaming ETL (Spark Streaming)
                             ├─► Lambda (event source mapping)
                             └─► Custom consumer trên EC2 / ECS / EKS
```

### 💡 Mẹo thi SAA
- **"Đang dùng Apache Kafka on-prem, muốn managed trên AWS"** → **Amazon MSK**.
- **"Message > 1 MB / giữ dữ liệu > 1 năm"** → **MSK** (thay vì KDS).
- **"Kafka không muốn quản lý capacity"** → **MSK Serverless**.

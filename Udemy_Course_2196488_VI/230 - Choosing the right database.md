# Bài 230 – Chọn đúng database

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Chào mừng đến với section về **database**. Tôi giới thiệu nhanh vì trong đề thi bạn phải **chọn đúng database cho workload**, và AWS có rất nhiều database managed để chọn.

### Các câu hỏi cần đặt ra
Chủ yếu dựa vào kiến trúc mà câu hỏi mô tả:
- Workload **thiên về ghi (write-heavy)**, **thiên về đọc (read-heavy)**, hay **cân bằng**? Cần **throughput** bao nhiêu? Có **thay đổi/dao động trong ngày** không?
- **Lưu bao nhiêu dữ liệu**, **trong bao lâu**? Có **tăng lên** không? **Kích thước object trung bình**? **Truy cập** thường xuyên thế nào?
- **Độ bền dữ liệu (durability)**? **Nguồn sự thật (source of truth)** của dữ liệu là gì?
- Yêu cầu **độ trễ**? Yêu cầu **số người dùng đồng thời**?
- **Mô hình dữ liệu**? **Truy vấn** thế nào – có **join** không? Dữ liệu **có cấu trúc** hay **bán cấu trúc**?
- Cần **schema chặt** hay **linh hoạt**? Có cần **báo cáo (reporting)**? Có cần **tìm kiếm (search)**? **Relational** hay **NoSQL**?
- Có **chi phí license** không? Có muốn chuyển sang **database cloud native** như **Aurora**?

Tùy câu hỏi mà có đáp án khác nhau – đây chỉ là các **chiều** câu hỏi có thể hướng tới.

### Các loại database trên AWS
- **RDBMS (SQL / OLTP)**: **RDS, Aurora** – tuyệt vời khi cần **join**.
- **NoSQL**: thường **linh hoạt hơn**, nhưng **không có join** và thường **không có ngôn ngữ SQL** (có ngoại lệ): **DynamoDB** (~JSON), **ElastiCache** (key/value), **Neptune** (graph), **DocumentDB** (MongoDB), **Keyspaces** (Apache Cassandra).
- **Object store**: **S3** cho object lớn, **Glacier** cho backup và archive.
- **Data warehouse** (phân tích bằng SQL, **BI**): **Redshift** (**OLAP**), **Athena**, **EMR**.
- **Search**: **OpenSearch** – tìm kiếm **văn bản tự do**, tìm kiếm **không cấu trúc**.
- **Graph**: hiển thị **quan hệ** giữa các dữ liệu – **Amazon Neptune**.
- **Ledger**: sổ cái giao dịch – **Amazon QLDB** (Quantum Ledger Database).
- **Time series**: **Amazon Timestream**.

Nếu database nào chưa được nói ở section này, nó sẽ được bàn kỹ ở section tiếp theo về **data & analytics**. Không cần nhớ gì từ bài này – chỉ để bạn biết ta đang đi đâu.

---

## 2. Phân tích & tóm tắt kiến thức

### Bản đồ database trên AWS

| Loại | Dịch vụ | Từ khóa trong đề |
|---|---|---|
| **Relational / OLTP** | **RDS**, **Aurora** | SQL, join, transaction, ACID |
| **Key-value / document** | **DynamoDB** | Serverless, schema linh hoạt, ms latency |
| **In-memory cache** | **ElastiCache** (Redis/Memcached) | Sub-ms, cache, session |
| **Document (MongoDB)** | **DocumentDB** | MongoDB, JSON |
| **Wide-column (Cassandra)** | **Keyspaces** | Apache Cassandra, CQL |
| **Graph** | **Neptune** | Social network, quan hệ, fraud, recommendation |
| **Time series** | **Timestream** | IoT, metric theo thời gian |
| **Object** | **S3**, **Glacier** | Object lớn, archive |
| **Data warehouse / OLAP** | **Redshift**, Athena, EMR | Analytics, BI |
| **Search** | **OpenSearch** | Full-text search |
| **Ledger** | **QLDB** | Lịch sử giao dịch không sửa được |

> 📝 Ghi chú: **Amazon QLDB đã ngừng hỗ trợ (end of support 31/07/2025)**; AWS khuyến nghị chuyển sang **Aurora PostgreSQL**. Câu hỏi về QLDB có thể vẫn xuất hiện trong tài liệu cũ, nhưng ít khả năng có trong đề mới.

### Checklist chọn database
```text
Cần SQL + join?                  → RDS / Aurora
Không server, schema linh hoạt?  → DynamoDB
Cần cache sub-ms?                → ElastiCache (hoặc DAX cho DynamoDB)
Đang dùng MongoDB / Cassandra?   → DocumentDB / Keyspaces
Dữ liệu là quan hệ phức tạp?     → Neptune
Dữ liệu theo thời gian?          → Timestream
Phân tích quy mô lớn?            → Redshift (hoặc Athena trên S3)
Tìm kiếm văn bản?                → OpenSearch
File / object lớn?               → S3
```

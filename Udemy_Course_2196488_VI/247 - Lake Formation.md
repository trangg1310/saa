# Bài 247 – AWS Lake Formation

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **AWS Lake Formation** – giúp tạo **data lake**.

**Data lake là gì?** Là **nơi tập trung** để có **mọi dữ liệu ở một chỗ**, từ đó làm analytics.

### Đặc điểm
- Dịch vụ **fully managed**, giúp **dựng data lake cực dễ**. Thường mất **nhiều tháng**, nhưng với Lake Formation chỉ **vài ngày**.
- Giúp **khám phá, làm sạch, biến đổi, nạp** dữ liệu vào data lake.
- **Tự động hóa** nhiều bước thủ công phức tạp: **thu thập, làm sạch, di chuyển, lập danh mục** dữ liệu, và **khử trùng lặp** – dùng **ML Transforms**.
- Kết hợp được dữ liệu **có cấu trúc và không cấu trúc**.
- Có **blueprint** dựng sẵn giúp **di chuyển dữ liệu** vào data lake: cho **S3, RDS**, database quan hệ **on-premises**, database **NoSQL**…
- Lợi ích lớn: **kiểm soát truy cập chi tiết (fine-grained)** cho ứng dụng ở **cấp hàng (row) và cấp cột (column)**. Mọi ứng dụng kết nối tới Lake Formation đều được kiểm soát chi tiết – điểm cộng rất lớn.

### Cách hoạt động
Lake Formation là **một lớp trên AWS Glue**, nhưng bạn **không tương tác trực tiếp với Glue**.
- Data lake được **lưu trong Amazon S3**.
- Nguồn dữ liệu: **S3, RDS, Aurora**, database **on-premises** (SQL hay NoSQL)…; nạp vào nhờ **blueprint**.
- Lake Formation có **source crawler**, công cụ **ETL và chuẩn bị dữ liệu**, công cụ **lập danh mục dữ liệu** – tất cả đến từ **Glue** bên dưới.
- Có **cài đặt bảo mật và kiểm soát truy cập** để bảo vệ dữ liệu.
- Dịch vụ dùng Lake Formation: **Athena, Redshift, EMR**, hoặc công cụ analytics khác như **Apache Spark**. Người dùng kết nối các dịch vụ này, chúng kết nối tới Lake Formation và data lake.

### Tại sao dùng – Phân quyền tập trung (hay hỏi trong đề)
Ví dụ công ty dùng **Athena và QuickSight** để phân tích; người dùng **chỉ được xem dữ liệu họ cần và có quyền xem**; nguồn dữ liệu gồm **S3, RDS, Aurora**…

Bạn có thể đặt bảo mật ở Athena, ở QuickSight, ở cấp user, bằng **S3 bucket policy**, bằng user trong RDS hay Aurora… → **quản lý bảo mật ở nhiều nơi**, thành **mớ hỗn độn**.

**Lake Formation giải quyết**: có **access control** với **bảo mật cấp cột và cấp hàng**. Dữ liệu được nạp vào và nằm trong **S3 bucket trung tâm**, nhưng mọi kiểm soát truy cập được quản lý **trong Lake Formation**. Dịch vụ nào kết nối Lake Formation cũng **chỉ thấy đúng những gì được phép**. Dùng Athena, QuickSight hay công cụ nào khác, bạn **quản lý bảo mật ở một nơi** – đó là ưu điểm lớn và sẽ xuất hiện trong đề.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc Lake Formation
```text
Sources: S3, RDS, Aurora, on-prem SQL/NoSQL
            │  (blueprints)
            ▼
   ┌──────── AWS Lake Formation ────────┐
   │  Crawlers · ETL & data prep ·      │  ← xây trên AWS Glue
   │  Data catalog · ML dedup           │
   │  Security: row & column level      │
   └───────────────┬────────────────────┘
                   │  Data lake lưu trong S3
                   ▼
   Athena · Redshift (Spectrum) · EMR · Apache Spark · QuickSight
```

### Lake Formation trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Mục đích | Dựng **data lake** nhanh (ngày thay vì tháng) |
| Lưu trữ | **Amazon S3** |
| Nền tảng | **AWS Glue** (crawler, ETL, catalog) |
| Nạp dữ liệu | **Blueprints** (S3, RDS, on-prem SQL/NoSQL) |
| Làm sạch | ML Transforms (dedup) |
| Bảo mật | **Fine-grained: row-level + column-level**, **tập trung** |
| Consumer | Athena, Redshift, EMR, Spark, QuickSight |

### 💡 Mẹo thi SAA
- **"Data lake"**, **"tập trung dữ liệu từ nhiều nguồn để analytics"** → **Lake Formation**.
- **"Quản lý quyền tập trung, row/column-level cho Athena + QuickSight + Redshift"** → **Lake Formation**.
- Lake Formation **chạy trên Glue** – không thay Glue mà bổ sung lớp quản trị/bảo mật.

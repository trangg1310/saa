# Bài 242 – Amazon Redshift

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Redshift**. Redshift là database **dựa trên PostgreSQL**, nhưng **không** dùng cho **OLTP** (online transaction processing), mà là **OLAP** – **online analytical processing**: dùng cho **analytics** và **data warehousing**. Mọi kiểu tính toán trên dữ liệu, Redshift là nơi tốt để làm.

### Đặc điểm
- Hiệu năng **tốt hơn 10 lần** so với các data warehouse khác, quy mô lớn: **hàng petabyte** dữ liệu.
- Dữ liệu lưu theo **cột (columnar)** thay vì theo hàng → rất giỏi analytics vì cộng dồn nhanh mọi dữ liệu trong một cột.
- Có **engine query song song (MPP)** để tăng tốc.
- Hai cách khởi tạo: **provisioned cluster** hoặc **serverless**.
- Dùng **giao diện SQL** để query; tích hợp trực tiếp với công cụ **BI** như **Amazon QuickSight** hoặc **Tableau**.

### Redshift vs Athena
Redshift có **query nhanh hơn**, **join và aggregation nhanh hơn** nhờ **index**, nhưng phải **provision cả cluster**; còn **Athena chỉ serverless** và mọi dữ liệu nằm trong S3.

### Cluster
- **Leader node**: **lập kế hoạch query** và **tổng hợp kết quả**.
- **Compute node**: **thực thi query** và gửi kết quả về leader.
- **Provisioned**: chọn **loại instance** trước, có thể **reserve instance** để tiết kiệm.
- **Serverless**: để AWS lo hết, không quản lý cluster hay node.

Khi gửi query (ví dụ `SELECT COUNT(*) ... GROUP BY ...`), leader lập kế hoạch, gửi cho compute node, compute node thực thi và gửi kết quả về leader.

### Snapshot & Disaster Recovery
- Redshift **single-AZ** với hầu hết cluster, nhưng giờ có **Multi-AZ** cho một số loại cluster. Có Multi-AZ thì ổn cho DR; nếu single-AZ thì phải dùng **snapshot**.
- **Snapshot** là backup **point-in-time** của cluster, lưu **nội bộ trong S3**, **incremental** – chỉ lưu phần thay đổi → tiết kiệm nhiều dung lượng.
- **Restore snapshot vào cluster Redshift mới**.
- Hai chế độ:
  - **Automated**: mỗi **8 giờ**, hoặc mỗi **5 GB** thay đổi, hoặc theo **lịch**; đặt **retention**.
  - **Manual**: giữ **tới khi bạn xóa**.
- Tính năng rất hay: cấu hình Redshift **tự động copy snapshot** (automated hoặc manual) **sang region khác** → chiến lược **DR**. Snapshot được copy sang region mới, từ đó **restore cluster mới**.

### Nạp dữ liệu (ingestion) vào Redshift
1. **Kinesis Data Firehose**: Firehose nhận dữ liệu từ nhiều nguồn, **ghi trước vào S3**, rồi **tự động chạy lệnh S3 COPY** để nạp vào Redshift.
2. **Lệnh COPY thủ công**: đưa dữ liệu vào S3, rồi chạy **COPY** từ Redshift để copy từ S3 vào cluster, dùng **IAM role**.
   - **Không có Enhanced VPC Routing**: dữ liệu đi **qua Internet** (S3 kết nối Internet, dù không public).
   - **Có Enhanced VPC Routing**: toàn bộ dữ liệu đi **trong VPC**, giữ mạng hoàn toàn private.
3. **JDBC driver**: ví dụ ứng dụng trên EC2 ghi dữ liệu vào Redshift. Khi đó nên **ghi theo lô lớn** thay vì **từng hàng một** – cách sau cực kỳ kém hiệu quả với loại database này.

### Redshift Spectrum
Có dữ liệu trong **S3**, muốn phân tích bằng Redshift nhưng **không muốn nạp vào Redshift trước**, và muốn dùng **nhiều sức xử lý hơn**. → **Redshift Spectrum**.
- **Phải có Redshift cluster sẵn** để khởi chạy query.
- Query được gửi tới **hàng nghìn Redshift Spectrum node** để chạy trên dữ liệu S3.

Ví dụ: cluster có leader và compute node; dữ liệu cần phân tích nằm trong S3. Chạy query trên cluster với table nằm ở S3 (`FROM S3.<table>`) → **Spectrum tự khởi chạy**: query gửi tới hàng nghìn Spectrum node, chúng đọc dữ liệu từ S3, tổng hợp, rồi gửi kết quả về cluster, rồi về người gọi. Nhờ vậy tận dụng **nhiều sức xử lý hơn** cluster đã provision, mà **không phải nạp dữ liệu** từ S3 vào Redshift.

---

## 2. Phân tích & tóm tắt kiến thức

### Redshift trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Loại | **OLAP / data warehouse** (dựa trên PostgreSQL) |
| Lưu trữ | **Columnar**, **MPP** |
| Quy mô | **Petabyte** |
| Chế độ | **Provisioned** (chọn node, Reserved) / **Serverless** |
| Kiến trúc | **Leader node** (plan + aggregate) + **Compute nodes** (execute) |
| BI | QuickSight, Tableau |
| HA | Single-AZ (đa số) / **Multi-AZ** (RA3) |

### Redshift vs Athena

| | **Redshift** | **Athena** |
|---|---|---|
| Hạ tầng | Cluster (hoặc serverless) | **Serverless** |
| Dữ liệu | **Nạp vào** Redshift (hoặc Spectrum trên S3) | Nằm ở **S3** |
| Hiệu năng | **Nhanh hơn**, join/aggregation phức tạp | Tốt cho ad hoc |
| Dùng khi | BI thường xuyên, query phức tạp, nhiều người dùng | Query thỉnh thoảng, phân tích log |

### Snapshot & DR

| Loại | Tần suất / giữ |
|---|---|
| **Automated** | Mỗi **8 h** / mỗi **5 GB** / theo lịch; có retention |
| **Manual** | Giữ tới khi xóa |
| **Cross-region copy** | Tự động copy snapshot sang region khác → **DR** |
| Restore | Luôn tạo **cluster mới** |

### 3 cách nạp dữ liệu
```text
(1) Sources ─► Data Firehose ─► S3 ─(COPY tự động)─► Redshift
(2) S3 ─(COPY + IAM role)─► Redshift   [Enhanced VPC Routing = đi trong VPC]
(3) App (EC2) ─JDBC (batch lớn!)─► Redshift
```

### Redshift Spectrum
```text
Client ─► Redshift cluster (leader) ─► hàng nghìn Spectrum nodes ─► đọc S3 ─► aggregate ─► cluster ─► client
```

### 💡 Mẹo thi SAA
- **"Data warehouse"**, **"OLAP"**, **"BI trên petabyte"** → **Redshift**.
- **"Query dữ liệu S3 bằng Redshift mà không nạp vào"** → **Redshift Spectrum** (cần cluster có sẵn).
- **"DR cho Redshift sang region khác"** → **cross-region snapshot copy**.
- **"Dữ liệu COPY từ S3 không được đi qua Internet"** → **Enhanced VPC Routing**.
- Ghi bằng JDBC → **batch lớn**, không insert từng hàng.

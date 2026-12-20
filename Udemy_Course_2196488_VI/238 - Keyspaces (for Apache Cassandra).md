# Bài 238 – Amazon Keyspaces (for Apache Cassandra)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Keyspaces** – **Apache Cassandra được quản lý** trên AWS.

**Cassandra** là database **NoSQL phân tán mã nguồn mở**. Với Keyspaces, bạn có Cassandra được AWS **quản lý trực tiếp trên cloud**.

- Dịch vụ **serverless**, **scalable**, **high availability**, **fully managed** bởi AWS.
- **Tự động scale table** lên/xuống theo traffic của ứng dụng.
- Dữ liệu table được **nhân bản 3 lần qua nhiều AZ**.
- Query bằng **Cassandra Query Language (CQL)**.
- Độ trễ **single-digit millisecond** ở **mọi quy mô**, **hàng nghìn request/giây**.
- **Hai capacity mode** – giống DynamoDB: **on-demand** và **provisioned với auto scaling**.
- **Mã hóa**, **backup**, **Point-In-Time Recovery tới 35 ngày**.

**Use case:** lưu **thông tin thiết bị IoT**, **dữ liệu time series**…

Trong đề, hễ thấy **Apache Cassandra** → nghĩ **Amazon Keyspaces**, vậy là xong.

---

## 2. Phân tích & tóm tắt kiến thức

### Keyspaces trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Tương thích | **Apache Cassandra** |
| Ngôn ngữ | **CQL** |
| Mô hình | **Serverless**, tự scale |
| HA | Nhân bản **3 lần / nhiều AZ** |
| Latency | **Single-digit ms** |
| Capacity | **On-demand** / **Provisioned + auto scaling** (giống DynamoDB) |
| Backup | **PITR 35 ngày** |
| Use case | IoT, time series |

### 💡 Mẹo thi SAA
- **"Apache Cassandra"**, **"CQL"** → **Keyspaces**.

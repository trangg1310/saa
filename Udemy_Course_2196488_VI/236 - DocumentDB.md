# Bài 236 – Amazon DocumentDB

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **DocumentDB**.

Giống như **Aurora** là cách AWS hiện thực một phiên bản **cloud native** "lớn" của **PostgreSQL và MySQL**, **DocumentDB** là **"phiên bản Aurora" cho MongoDB**.

**MongoDB** (logo ở góc trên bên phải màn hình) là một **database NoSQL** khác – cần nhớ cho đề thi. DocumentDB là **database NoSQL** dựa trên công nghệ MongoDB, nên **tương thích với MongoDB**.

MongoDB dùng để **lưu, truy vấn và đánh index dữ liệu JSON**.

DocumentDB có **khái niệm triển khai tương tự Aurora**:
- **Fully managed**, **high availability**;
- Dữ liệu **nhân bản qua 3 AZ**;
- Storage **tự động tăng theo bước 10 GB**;
- Được thiết kế để scale tới workload **hàng triệu request/giây**.

Trong đề: thấy gì liên quan tới **MongoDB** → nghĩ **DocumentDB**; thấy gì liên quan tới **NoSQL database** → nghĩ **DocumentDB** và cả **DynamoDB**.

---

## 2. Phân tích & tóm tắt kiến thức

### DocumentDB trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Tương thích | **MongoDB** API |
| Loại | **NoSQL**, **document** (JSON) |
| Kiến trúc | Giống **Aurora** (storage tách compute) |
| HA | Nhân bản **3 AZ** |
| Storage | Tự tăng theo bước **10 GB** |
| Quy mô | **Hàng triệu** req/s |

### Phép so sánh dễ nhớ
```text
Aurora      = AWS-ized PostgreSQL / MySQL
DocumentDB  = AWS-ized MongoDB
Keyspaces   = AWS-ized Cassandra
```

### DocumentDB vs DynamoDB

| | **DocumentDB** | **DynamoDB** |
|---|---|---|
| API | **MongoDB** (query phong phú, aggregation) | API riêng AWS |
| Mô hình | Cluster (provisioned; có elastic cluster) | **Serverless** |
| Khi nào | **Migrate app MongoDB** | App mới, serverless |

### 💡 Mẹo thi SAA
- **"MongoDB"** → **DocumentDB**. Hết.

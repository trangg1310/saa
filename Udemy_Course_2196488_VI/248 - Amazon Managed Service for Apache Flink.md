# Bài 248 – Amazon Managed Service for Apache Flink

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Managed Service for Apache Flink**. Trước đây gọi là **Kinesis Data Analytics for Apache Flink**, nay đổi tên thành **Managed Service for Apache Flink**.

**Flink là gì?** Là một **framework** – thường dùng **Java, SQL hoặc Scala** – để **xử lý data stream theo thời gian thực**.

### Cách hoạt động
- Managed Service for Apache Flink đọc dữ liệu từ **Kinesis Data Streams**, hoặc **Amazon MSK** (Apache Kafka – cũng là dịch vụ cho data stream real-time, nhưng không phải dịch vụ "gốc" AWS mà là bản managed của Apache Kafka).
- Chạy **bất kỳ ứng dụng Apache Flink nào** trên **cluster managed** của AWS:
  - AWS **provision tài nguyên compute**, cho **tính toán song song** và **auto scaling**;
  - AWS **quản lý backup ứng dụng**, hiện thực bằng **checkpoint** và **snapshot**.
- Dùng mọi tính năng lập trình Apache Flink để **biến đổi dữ liệu** – bạn rất tự do về kiểu biến đổi trên stream.

**Bẫy đề thi:** Flink **đọc được từ Kinesis Data Streams**, nhưng **không đọc được từ Amazon Data Firehose**.

Nhớ: dịch vụ này **chỉ dùng để xử lý data stream**.

---

## 2. Phân tích & tóm tắt kiến thức

### Managed Service for Apache Flink trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Tên cũ | Kinesis Data Analytics for Apache Flink |
| Ngôn ngữ | Java, Scala, SQL, Python |
| Mục đích | **Xử lý stream real-time** |
| Nguồn | ✅ **Kinesis Data Streams**, ✅ **Amazon MSK** · ❌ **Data Firehose** |
| Managed | Compute, **song song**, **auto scaling**, **checkpoint/snapshot** |

### Sơ đồ
```text
Kinesis Data Streams ─┐
                      ├─► Managed Service for Apache Flink ─► (sinks) KDS, Firehose, S3, OpenSearch...
Amazon MSK (Kafka) ───┘
Data Firehose ──✗── (không làm nguồn được)
```

### 💡 Mẹo thi SAA
- **"Phân tích/biến đổi stream real-time phức tạp (window, aggregation) từ KDS hoặc MSK"** → **Managed Service for Apache Flink**.
- Bẫy: Flink **không** đọc từ **Data Firehose**.

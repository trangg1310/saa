# Bài 239 – Amazon Timestream

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Timestream** – như tên gọi, đây là **database time series** (chuỗi thời gian): **fully managed, nhanh, scalable, serverless**.

**Time series là gì?** Là một tập các điểm dữ liệu **có gắn thời gian**. Ví dụ một biểu đồ theo năm – đó là time series.

### Đặc điểm
- **Tự động điều chỉnh** database lên/xuống để scale capacity.
- Lưu và phân tích **hàng nghìn tỷ sự kiện mỗi ngày**.
- Database time series **nhanh hơn nhiều** và **rẻ hơn nhiều** so với dùng relational database cho dữ liệu time series – đó là lý do cần database chuyên biệt.
- **Scheduled query**; bản ghi có **nhiều measure**; **tương thích SQL hoàn toàn**.
- **Dữ liệu gần đây** giữ **trong bộ nhớ (memory)**; **dữ liệu lịch sử** giữ ở **tầng lưu trữ tối ưu chi phí**.
- Có **hàm phân tích time series** để phân tích và tìm pattern **gần thời gian thực**.
- Như mọi database trên AWS, hỗ trợ **mã hóa in-transit và at-rest**.

**Use case:** ứng dụng **IoT**, **ứng dụng vận hành**, **phân tích thời gian thực** – mọi thứ liên quan tới time series.

### Kiến trúc
**Nguồn dữ liệu vào Timestream:**
- **AWS IoT**;
- **Kinesis Data Streams** qua **Lambda**;
- **Prometheus**, **Telegraf** (có tích hợp);
- **Kinesis Data Streams** qua **Kinesis Data Analytics for Apache Flink**;
- **Amazon MSK** qua cùng cách (Flink).

**Những gì kết nối tới Timestream:**
- **Amazon QuickSight** để dựng dashboard;
- **Amazon SageMaker** để làm machine learning;
- **Grafana**;
- Vì có **kết nối JDBC chuẩn**, mọi ứng dụng tương thích **JDBC và SQL** đều dùng được Timestream.

Với đề thi, chỉ cần nhớ Timestream là gì ở mức cao.

---

## 2. Phân tích & tóm tắt kiến thức

### Timestream trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Loại | **Time series database**, serverless |
| Quy mô | **Hàng nghìn tỷ** sự kiện/ngày |
| So với RDBMS | **Nhanh hơn & rẻ hơn** cho dữ liệu thời gian |
| Lưu trữ | **Memory store** (dữ liệu mới) + **magnetic store** (lịch sử, rẻ) |
| Query | **SQL**, scheduled query, hàm time series |
| Use case | **IoT**, metric vận hành, analytics real-time |

### Kiến trúc tích hợp
```text
Nguồn:  AWS IoT ─────────────────────────┐
        Kinesis Data Streams → Lambda ───┤
        Prometheus / Telegraf ───────────┼──► Amazon Timestream ──► QuickSight (dashboard)
        KDS / MSK → Managed Apache Flink ┘                       ├─► SageMaker (ML)
                                                                 ├─► Grafana
                                                                 └─► App JDBC / SQL
```

> 📝 Ghi chú: Từ giữa 2025, **Timestream for LiveAnalytics** không còn mở cho khách hàng mới; AWS hướng người dùng mới tới **Timestream for InfluxDB**. Đề SAA vẫn có thể hỏi Timestream ở mức "database time series".

### 💡 Mẹo thi SAA
- **"Time series"**, **"dữ liệu cảm biến IoT theo thời gian"**, **"metric theo thời gian, rẻ hơn RDBMS"** → **Timestream**.

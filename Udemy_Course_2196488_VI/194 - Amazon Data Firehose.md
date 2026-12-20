# Bài 194 – Amazon Data Firehose

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về **Amazon Data Firehose** – dịch vụ để **gửi dữ liệu từ nguồn tới các đích (destination)**.

### Nguồn dữ liệu
Để đưa dữ liệu vào Firehose:
- **Producer**: ứng dụng, client, thứ bạn tự viết, dùng **SDK** gửi vào Firehose, hoặc **Kinesis Agent**;
- Firehose cũng có thể **kéo (pull)** trực tiếp từ một số dịch vụ, ví dụ **Kinesis Data Streams**, **Amazon CloudWatch Logs & Events**, **AWS IoT**.

Các dịch vụ này hoặc **đẩy** vào Firehose, hoặc Firehose **kéo** từ chúng (ví dụ từ Kinesis data stream) để nhận record.

### Xử lý
Record nhận được có thể **tùy chọn được biến đổi (transform)** bằng **Lambda function** – ví dụ chuyển đổi định dạng dữ liệu. Rồi chúng được **tích lũy vào buffer**, buffer được **xả (flush)** định kỳ để **ghi theo lô (batch writing)** vào các đích.

### Đích (destination)
- **Đích AWS**: **Amazon S3**, **Amazon Redshift** (để phân tích), **Amazon OpenSearch**;
- **Đối tác bên thứ ba**: **Datadog, Splunk, New Relic, MongoDB**…;
- Nếu đích không được hỗ trợ: dùng **HTTP endpoint** để gửi đi bất cứ đâu.

Firehose ghi dữ liệu, nhưng bạn cũng có thể ghi **toàn bộ** hoặc **chỉ dữ liệu bị lỗi** vào một **S3 bucket** để **backup**.

### Đặc điểm
- Trước đây tên là **Kinesis Data Firehose**, nay gọi là **Amazon Data Firehose** vì làm được nhiều hơn Kinesis.
- **Fully managed**; hỗ trợ Redshift, S3, OpenSearch, bên thứ ba như Splunk, và HTTP endpoint tùy biến.
- **Tự động scale**, **hoàn toàn serverless**, **trả theo mức dùng**.
- Là dịch vụ **near real-time** (gần thời gian thực) – điều cần để ý trong đề thi: **near real-time thường chỉ tới Amazon Data Firehose**. Vì sao? Vì Firehose có **buffer** – có thể tắt, nhưng thường được dùng – xả theo **kích thước** hoặc **thời gian**. Nó tích lũy rồi sau một lúc mới xả vào đích → mất chút thời gian → near real-time.
- Dữ liệu vào hỗ trợ: **CSV, JSON, Parquet, Avro, text, binary**.
- Trong Firehose có thể **chuyển đổi sang Parquet hoặc ORC**, hoặc **nén** bằng **gzip, snappy**.
- Muốn chuyển đổi tùy biến (ví dụ **CSV → JSON** trước khi gửi vào S3) → dùng **AWS Lambda**.

### So sánh Kinesis Data Streams vs Amazon Data Firehose
- **Kinesis Data Streams**: dịch vụ **thu thập dữ liệu streaming**. Thường phải **tự viết code producer và consumer**. **Real-time**. Hai chế độ **provisioned** và **on-demand**. Dữ liệu **lưu tới 1 năm**, có khả năng **replay**.
- **Amazon Data Firehose**: cách **nạp (load) dữ liệu streaming vào đích** như S3, Redshift, OpenSearch… **Fully managed**, **near real-time**, **tự động scale**, **không lưu trữ dữ liệu**, **không replay**.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc Firehose
```text
Sources                         Amazon Data Firehose                 Destinations
- App (SDK), Kinesis Agent ─┐                                     ┌─► S3
- Kinesis Data Streams      ├─► [Lambda transform (tùy chọn)] ─► │─► Redshift (qua S3 COPY)
- CloudWatch Logs/Events    │   [Buffer: size / time]  ─────────► │─► OpenSearch
- AWS IoT                  ─┘   [Convert Parquet/ORC, gzip/snappy]├─► Splunk, Datadog, New Relic, MongoDB...
                                                                  └─► HTTP endpoint tùy biến
                                 └─► S3 backup (all hoặc failed data)
```

### KDS vs Data Firehose (rất hay thi)

| | **Kinesis Data Streams** | **Amazon Data Firehose** |
|---|---|---|
| Mục đích | **Thu thập** dữ liệu streaming | **Nạp (load)** dữ liệu vào đích |
| Code | Tự viết producer & consumer | **Fully managed**, gần như không code |
| Độ trễ | **Real-time** (~200 ms) | **Near real-time** (do buffer) |
| Scale | Provisioned / On-demand | **Tự động**, serverless |
| Lưu trữ | **1 → 365 ngày** | **Không** |
| Replay | **Có** | **Không** |
| Transform | Tự làm trong consumer | **Lambda**, convert Parquet/ORC, nén |

### 💡 Mẹo thi SAA
- **"Near real-time"** + **"load vào S3 / Redshift / OpenSearch / Splunk"** + **"ít quản lý nhất"** → **Amazon Data Firehose**.
- **"Real-time"** + **"nhiều consumer"** + **"replay"** → **Kinesis Data Streams**.
- Pattern phổ biến: **KDS → Firehose → S3** (thu thập real-time, lưu trữ near real-time).
- **Chuyển CSV → JSON / Parquet** trước khi lưu → Lambda transform hoặc tính năng record format conversion của Firehose.

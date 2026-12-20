# Bài 192 – Amazon Kinesis Data Streams

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về **Kinesis Data Streams (KDS)**. Đây là dịch vụ để **thu thập và lưu trữ dữ liệu streaming theo thời gian thực**. Từ khóa cần để ý trong đề thi là **real-time**.

### Dữ liệu real-time và producer
Dữ liệu real-time là dữ liệu được **tạo ra và dùng ngay tại chỗ**. Ví dụ:
- Mỗi lần người dùng click trên website – gọi là **clickstream**;
- Một thiết bị kết nối internet, ví dụ **xe đạp kết nối (IoT)**;
- **Metric và log** trên server mà bạn muốn dùng ngay.

Bạn muốn gửi chúng vào Kinesis Data Streams, và để làm vậy cần **producer**:
- **Ứng dụng** – code bạn tự viết để lấy dữ liệu từ website hoặc thiết bị và gửi vào KDS;
- Hoặc, với metric và log, cài **Kinesis Agent** trên server, nó đóng vai producer gửi vào KDS.

Dữ liệu được gửi **theo thời gian thực** – ngay khi xảy ra – vào KDS.

### Consumer
Lý do gửi vào KDS là để có **consumer** dùng dữ liệu theo thời gian thực:
- **Ứng dụng** – code bạn viết để đọc từ KDS;
- **Lambda function**;
- **Amazon Data Firehose** (học ở bài sau);
- Dịch vụ phân tích trên stream như **Managed Service for Apache Flink**.

### Đặc điểm
- Dữ liệu **lưu trên stream tới 365 ngày**. Vì dữ liệu được lưu, consumer có thể **xử lý lại / replay**.
- Điều này cũng có nghĩa: dữ liệu đã gửi vào KDS **không thể xóa**; phải đợi nó **hết hạn** theo thời gian.
- Có thể gửi dữ liệu **tới 10 MB** vào KDS, nhưng use case điển hình là **rất nhiều dữ liệu real-time nhỏ**.
- Dữ liệu **đúng thứ tự** nếu gửi hai bản ghi với **cùng partition ID** (partition key) – cách để nói hai điểm dữ liệu liên quan nhau theo thời gian.
- Bảo mật: **mã hóa at-rest bằng KMS** và **in-flight bằng HTTPS**.
- Viết **producer tối ưu** cho throughput cao → dùng **Kinesis Producer Library (KPL)**.
- Viết **consumer tối ưu** → dùng **Kinesis Client Library (KCL)**.

### Hai chế độ capacity
**1. Provisioned mode:** bạn chọn **số shard** cho stream. **Shard** về cơ bản là "độ lớn" của stream – có thể 1 shard hay 1.000 shard. Càng nhiều shard, throughput vào càng lớn:
- Mỗi shard: **ghi (in) 1 MB/s hoặc 1.000 record/s**;
- Mỗi shard: **đọc (out) 2 MB/s**.
Ví dụ muốn gửi **10.000 record/s** hoặc **10 MB/s** → cần **10 shard**. Có thể **scale thủ công** tăng/giảm shard, và phải **theo dõi throughput** để biết cần bao nhiêu shard. Trả tiền **theo mỗi shard được provision mỗi giờ**.

**2. On-demand mode:** không cần provision hay quản lý capacity. Có capacity mặc định khoảng **4.000 record/s** hoặc **4 MB/s** vào, sau đó KDS **tự động scale** dựa trên throughput quan sát được trong **30 ngày qua**. Trả tiền **theo stream mỗi giờ** và **theo lượng dữ liệu vào/ra**.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
Producers                               Consumers
- App (SDK / KPL)                       - App (SDK / KCL)
- Kinesis Agent (log, metric)   ──►  KDS  ──►  - Lambda
- Clickstream, IoT                      [shards] - Amazon Data Firehose
                                                - Managed Service for Apache Flink
```

### Thông số KDS cần nhớ

| Thuộc tính | Giá trị |
|---|---|
| Retention | **1 → 365 ngày** (mặc định 24 giờ) |
| Replay | **Có** |
| Xóa dữ liệu | **Không** – chờ hết hạn |
| Kích thước record | Tới **10 MB** (trước đây 1 MB) |
| Thứ tự | Theo **partition key** (cùng key → cùng shard → đúng thứ tự) |
| Mã hóa | KMS at-rest, HTTPS in-flight |
| Thư viện | **KPL** (producer), **KCL** (consumer) |

### Provisioned vs On-demand

| | **Provisioned** | **On-demand** |
|---|---|---|
| Quản lý shard | Tự chọn, scale thủ công | Tự động |
| Throughput / shard | In: **1 MB/s hoặc 1.000 rec/s**; Out: **2 MB/s** | Mặc định **4 MB/s hoặc 4.000 rec/s**, scale theo đỉnh 30 ngày |
| Tính tiền | **Theo shard-giờ** | **Theo stream-giờ + GB vào/ra** |
| Phù hợp | Tải dự đoán được | Tải không dự đoán được |

### Tính số shard
```text
Cần ghi 10 MB/s  → 10 MB/s ÷ 1 MB/s/shard  = 10 shard
Cần ghi 10.000 record/s → ÷ 1.000 = 10 shard
```

### 💡 Mẹo thi SAA
- **"Real-time"**, **clickstream**, **IoT**, **log streaming**, **cần replay** → **Kinesis Data Streams**.
- Cần **thứ tự theo user/thiết bị** → dùng **partition key** = user_id / device_id.
- **Không xóa được** record trong KDS – nó hết hạn theo retention.
- Lỗi **`ProvisionedThroughputExceededException`** → thêm shard (shard splitting), hoặc chọn partition key phân tán tốt hơn, hoặc dùng on-demand.

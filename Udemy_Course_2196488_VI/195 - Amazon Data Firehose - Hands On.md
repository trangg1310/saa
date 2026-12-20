# Bài 195 – Amazon Data Firehose: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cùng thực hành Kinesis Data Firehose bằng **delivery stream**. Vào **Delivery streams** → **Create delivery stream**. Có sơ đồ chi tiết cách Firehose hoạt động.

### Sơ đồ: nguồn → biến đổi → đích
- **Ingest** từ producer: một **Kinesis Data Stream** (use case của ta), hoặc **Direct PUT** – qua **Kinesis Agent**, các dịch vụ AWS khác như **CloudWatch, IoT Core, EventBridge**…, và ứng dụng của bạn dùng **SDK** gửi thẳng vào Firehose.
- **Transform** (tùy chọn) bằng **Lambda function** – dùng cho nhiều việc như chuyển đổi định dạng record.
- **Load** vào đích: **Amazon S3**, **Amazon OpenSearch Service** (ElasticSearch đổi tên), **Amazon Redshift**, và các **HTTP endpoint**.

Ví dụ này: nguồn là **Kinesis Data Stream**, đích là **Amazon S3**. Rất quan trọng nhớ ba đích **OpenSearch (ElasticSearch), Redshift, S3**. Còn rất nhiều dịch vụ **bên thứ ba** – không cần nhớ hết, chỉ cần biết là có. Hoặc bất kỳ **custom HTTP endpoint** nào.

### Cấu hình
- **Destination**: Amazon S3.
- **Source**: browse chọn stream → ARN của **DemoStream**. Tên delivery stream tự sinh.
- **Transform and convert records** (tùy chọn):
  - **Transform source records with Lambda**: transform, lọc, giải nén, chuyển đổi, xử lý record nguồn. Lambda là đoạn code chạy trên AWS làm gì cũng được với dữ liệu trước khi Firehose giao đi. Bật thì phải chọn Lambda function.
  - **Convert record format**: tùy đích, có thể chuyển record sang **Parquet** hoặc **ORC**. Ngoài phạm vi, thuộc chứng chỉ Data Analytics; chỉ cần biết ở mức cao là **có thể chuyển định dạng record**.
- **S3 bucket**: chọn bucket có sẵn (của tôi: demo-firehose-stephane-v3) hoặc tạo mới.
- **Dynamic partitioning**: không. **S3 bucket prefix**, **error output prefix** (ví dụ `error`): chưa cần.

### Buffer hints, nén, mã hóa
**Buffer** là cách Firehose **tích lũy record trước khi giao** tới đích.
- **Buffer size**: mặc định **5 MB** rồi mới giao vào S3. Có thể tăng (ví dụ **128 MB**) để hiệu quả hơn, hoặc giảm để giao **càng nhanh càng tốt**. Ta đặt **1 MB**.
- **Buffer interval**: nếu buffer chưa đầy thì bao lâu sẽ xả. Chọn **300 giây** → đợi 5 phút; sau 5 phút chưa đầy vẫn xả. Đặt **60 giây** → đảm bảo tối đa mỗi 60 giây xả vào S3 một lần. Đặt **900 giây** → đợi 15 phút, lâu hơn nhiều. Demo muốn nhanh, chọn **60 giây – mức tối thiểu**.
- **Compression**: nén record ở đích bằng **GZIP, Snappy, Zip, Hadoop-Compatible Snappy** → tiết kiệm dung lượng và chi phí.
- **Encryption**: có hoặc không.

**Permissions** (rất quan trọng): tự động tạo một **IAM role** có đủ quyền **ghi vào S3** và **đọc từ Kinesis Data Stream**. Đó là cách Firehose ghi vào bucket đích.

**Create delivery stream** → trạng thái **Active**. Có metric (dữ liệu càng nhiều càng có ích trên production), configuration, và đích log lỗi là **CloudWatch Logs**.

### Test
Có thể dùng test data có sẵn, nhưng ta dùng chính Kinesis Data Stream. Lưu ý: dù trước đó đã gửi dữ liệu vào KDS, phải gửi **dữ liệu mới sau khi tạo Firehose** thì Firehose mới nhận.

Trong CloudShell gửi 3 record vào DemoStream: "user signup", "user login", "user logout".

Vào S3, tìm bucket firehose → **0 object** vì Firehose có buffer **60 giây**. Đợi hơn 60 giây, refresh → có dữ liệu, **phân vùng theo ngày** (năm/tháng/ngày/giờ). Mở file bằng text editor: "user signup", "user login", "user logout" trong **một file text**. Firehose hoạt động tốt.

**Dọn dẹp:** xóa **delivery stream** trước (gõ tên), rồi quan trọng nhất là xóa **DemoStream** – nếu để chạy sẽ **tốn tiền theo giờ**.

---

## 2. Phân tích & tóm tắt kiến thức

### Buffer: điều kiện xả = cái nào đến trước
```text
Flush khi:  buffer đạt SIZE   (vd 1 MB … 128 MB, mặc định 5 MB)
     HOẶC   hết INTERVAL      (60 s … 900 s, mặc định 300 s)
```

| Mục tiêu | Cấu hình |
|---|---|
| Giao nhanh (độ trễ thấp) | Buffer size nhỏ, interval **60 s** |
| Hiệu quả / ít file / rẻ | Buffer size lớn, interval dài |

### Cấu hình delivery stream trong lab

| Mục | Giá trị |
|---|---|
| Source | Kinesis Data Stream (DemoStream) |
| Destination | Amazon S3 |
| Lambda transform | Tắt |
| Record format conversion | Tắt (Parquet/ORC nếu bật) |
| Buffer | 1 MB / 60 s |
| Compression | GZIP / Snappy / Zip / Hadoop-Compatible Snappy (tùy chọn) |
| IAM role | Tự tạo: đọc KDS + ghi S3 |
| Error logging | CloudWatch Logs |

### 💡 Mẹo thi SAA
- Ba đích AWS "kinh điển" cần nhớ: **S3, Redshift, OpenSearch** (+ bên thứ ba như **Splunk**, và **HTTP endpoint**).
- Firehose **ghi vào S3 theo lô** và **có độ trễ tối thiểu ~60 giây** (với buffer bật) → **near real-time**, không phải real-time.
- Firehose cần **IAM role** để đọc nguồn và ghi đích.
- Nhớ dọn **Kinesis Data Stream** sau lab vì tính phí theo shard-giờ.

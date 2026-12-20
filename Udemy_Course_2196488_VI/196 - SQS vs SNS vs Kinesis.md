# Bài 196 – So sánh SQS vs SNS vs Kinesis

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Rất quan trọng phải hiểu khác biệt giữa **SQS, SNS và Kinesis**.

### SQS
- Mô hình: consumer **kéo (pull)** dữ liệu bằng cách yêu cầu message từ queue.
- Khi xử lý xong, consumer phải **xóa** message khỏi queue để không consumer nào khác đọc lại được nữa.
- Có thể có **bao nhiêu worker (consumer) cũng được**, chúng cùng làm việc để tiêu thụ và xóa mọi message.
- **Không cần provision throughput trước** vì là dịch vụ managed, có thể scale tới hàng trăm nghìn message rất nhanh.
- **Đảm bảo thứ tự** chỉ có khi bật **FIFO queue**.
- Có khả năng **trì hoãn từng message (message delay)** nếu muốn message chỉ xuất hiện với consumer sau một khoảng thời gian, ví dụ 30 giây.

### SNS
- Mô hình khác: **pub/sub**. Bạn **đẩy (push)** dữ liệu tới nhiều subscriber, và tất cả đều nhận **một bản sao** của message.
- Tới **12.500.000 subscriber mỗi SNS topic**.
- Dữ liệu đã gửi vào SNS **không được lưu (not persistent)** – nếu không giao được, có thể **mất**.
- Scale tới hàng trăm nghìn topic; không cần provision throughput.
- Có thể kết hợp với SQS: dùng **fan-out pattern** – **SNS + SQS**, hoặc **SNS FIFO topic + SQS FIFO queue**.

### Kinesis
- Có **hai chế độ tiêu thụ**:
  - **Standard**: consumer **kéo (pull)** dữ liệu từ Kinesis → **2 MB/s mỗi shard** (chia chung).
  - **Enhanced fan-out**: Kinesis **đẩy (push)** dữ liệu tới consumer → **2 MB/s mỗi shard mỗi consumer** → throughput cao hơn nhiều, nhiều ứng dụng đọc cùng stream hơn.
- Có thể **replay** dữ liệu vì dữ liệu được **lưu** trong Kinesis Data Stream.
- Dùng cho **big data real-time, analytics, ETL**.
- **Thứ tự ở cấp shard**.
- Dữ liệu **hết hạn sau X ngày** – lúc quay bài là **1 đến 365 ngày**.
- Hai capacity mode: **provisioned** (chỉ định trước số shard, tự scale shard) hoặc **on-demand** (Kinesis tự điều chỉnh số shard).

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng so sánh tổng hợp (học thuộc)

| | **SQS** | **SNS** | **Kinesis Data Streams** |
|---|---|---|---|
| Mô hình | **Queue** – consumer **pull** | **Pub/Sub** – **push** | **Stream** – pull (standard) / push (enhanced fan-out) |
| Sau khi đọc | **Xóa** message | – (không lưu) | **Không xóa**, hết hạn theo retention |
| Lưu trữ (persistence) | 4 ngày mặc định, tối đa 14 ngày | **Không** | **1 → 365 ngày** |
| Replay | Không | Không | **Có** |
| Số consumer | Nhiều worker **chia nhau** message | Mọi subscriber nhận **bản sao** | Nhiều consumer **cùng đọc** toàn bộ dữ liệu |
| Throughput | Không cần provision | Không cần provision | Provisioned (shard) hoặc On-demand |
| Thứ tự | Chỉ với **FIFO** | Chỉ với **FIFO topic** | **Theo shard** (partition key) |
| Tính năng riêng | Delay message, visibility timeout, DLQ | Fan-out, message filtering, 12,5 triệu sub/topic | Real-time big data, analytics, ETL |

### Cây quyết định nhanh
```text
Cần lưu & xử lý từng việc một, worker chia nhau?          → SQS
Cần đúng thứ tự + không trùng (queue)?                     → SQS FIFO
Một sự kiện phải tới nhiều hệ thống cùng lúc?              → SNS (+ SQS fan-out để bền vững)
Dòng dữ liệu real-time lớn, nhiều consumer, cần replay?    → Kinesis Data Streams
Chỉ cần đổ dữ liệu streaming vào S3/Redshift/OpenSearch?   → Amazon Data Firehose
```

### 💡 Mẹo thi SAA
- **"Pull" + "delete sau khi xử lý"** → SQS. **"Push" + "nhiều subscriber"** → SNS. **"Real-time" + "replay" + "shard"** → Kinesis.
- SNS **không lưu message** → nếu đề yêu cầu "không mất message" với nhiều người nhận → **SNS + SQS fan-out**.
- Kinesis **standard** = 2 MB/s/shard **chia chung**; **enhanced fan-out** = 2 MB/s/shard **mỗi consumer**.

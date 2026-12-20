# Bài 193 – Kinesis Data Streams: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cùng thực hành Kinesis Data Streams. Mở dịch vụ **Kinesis** để tạo stream đầu tiên. Có ba lựa chọn: **Data Streams, Data Firehose, Data Analytics**, nhưng ta mới biết Data Streams nên bắt đầu với nó.

### Giá và tạo stream
Thông tin giá: mỗi **shard** trả **$0.05/giờ**, cộng chi phí cho các lệnh **PUT** (gửi dữ liệu vào).

**Create data stream**, đặt tên **DemoStream**, chọn **capacity mode**:
- **On-demand**: không phải nghĩ về capacity, tự scale. Throughput ghi tối đa **200 MB/s** và **200.000 record/s**, đọc tối đa **400 MB/s mỗi consumer** nếu dùng **enhanced fan-out**. Tính giá theo throughput, **không có free tier**.
- **Provisioned**: cũng không có free tier. Bạn phải provision shard. Có **Shard estimator** giúp ước lượng số shard dựa trên số record/giây, kích thước record và số consumer.

Ta chọn **1 shard**: **1 MB/s ghi**, **2 MB/s đọc**; 10 shard thì nhân 10. Một shard là đủ cho demo và rẻ nhất. Nếu không muốn tốn tiền thì đừng làm bài này, vì shard bị tính phí (dù ta sẽ xóa nhanh). Bấm **Create data stream** và đợi tạo xong.

### Producer và consumer được đề xuất
- **Producer**: **Kinesis Agent** (stream dữ liệu từ application server), **SDK** (viết producer ở mức **thấp**), **Kinesis Producer Library – KPL** (mức **cao**, API tốt hơn). Đều có trên GitHub.
- **Consumer**: **Kinesis Data Analytics**, **Kinesis Data Firehose**, **Kinesis Client Library – KCL**, và cả **Lambda** (không hiện ở đây).

Có tab **Monitoring** (bao nhiêu record được gửi vào…), **Configuration**: có thể **scale** số shard, ví dụ từ 1 lên 5; thêm tag; cấu hình **enhanced fan-out** cho consumer. Giờ giữ đơn giản: ghi và đọc bằng **SDK**.

### Dùng CloudShell
Mở **CloudShell** (biểu tượng cạnh chuông) – một CLI ngay trong AWS, miễn phí, ít phải cấu hình. Lần đầu tạo môi trường hơi lâu. Mở file **kinesis-data-streams.sh**. Có hai bộ lệnh theo **phiên bản AWS CLI**; kiểm tra bằng `aws --version` → CloudShell dùng **CLI v2** nên ta dùng lệnh v2.

### Gửi record (producer)
API **put-record**: chỉ định **stream name** (sửa thành DemoStream), **partition key** (ví dụ `user1` – dữ liệu cùng partition key vào cùng shard, nhưng ta chỉ có 1 shard nên không quan trọng), **data** ("user signup"), và vì gửi text nên thêm `--cli-binary-format raw-in-base64-out`.

CloudShell tự dùng **IAM credentials** của bạn và region đang mở (us-east-1). Enter → thành công, trả về **shardId-000000000000** và **sequence number**. Gửi thêm "user login", "user logout". Đợi một lúc, vào **Monitoring** sẽ thấy **PutRecord** (CloudWatch cần thời gian cập nhật).

### Đọc record (consumer)
Đầu tiên **describe-stream** để biết stream gồm những shard nào, vì cần đọc từ một shard cụ thể. Có một shard **shardId-000000000000**. Dùng CLI/SDK mức thấp thì phải chỉ định shard; dùng **KCL** thì thư viện lo hết.

Lấy **shard iterator**: stream DemoStream, **shard-iterator-type = TRIM_HORIZON** – đọc **từ đầu stream**, tất cả record đã gửi. (Lựa chọn khác: chỉ nhận record **từ thời điểm này trở đi**.) Nhận được **ShardIterator**.

Gọi **`kinesis get-records --shard-iterator <...>`**. Cách đọc mức thấp này (describe stream → lấy shard iterator → get records) là chế độ **shared consumption**, **không** dùng **enhanced fan-out** – thứ mà tôi nghĩ nên dùng qua KCL để có API tốt.

Nhận được một batch record: record 1 có **PartitionKey user1**, **Data** được **mã hóa base64**, có timestamp… Dán Data vào trang **base64 decode** online → "user signup"; record thứ hai → "user login". Đúng dữ liệu đã gửi.

Có tham số **NextShardIterator**: lần đọc sau phải dùng nó để tiếp tục từ chỗ đã dừng – code của bạn phải lặp theo nó.

Vậy là ta đã produce và consume dữ liệu với KDS ở mức thấp, dùng cả CloudShell rất tiện. **Giữ stream lại** vì sẽ dùng cho Kinesis Data Firehose ngay sau đây.

---

## 2. Phân tích & tóm tắt kiến thức

### Lệnh CLI v2 dùng trong lab
```bash
# Producer
aws kinesis put-record \
  --stream-name DemoStream \
  --partition-key user1 \
  --data "user signup" \
  --cli-binary-format raw-in-base64-out

# Xem shard
aws kinesis describe-stream --stream-name DemoStream

# Consumer (mức thấp)
aws kinesis get-shard-iterator \
  --stream-name DemoStream \
  --shard-id shardId-000000000000 \
  --shard-iterator-type TRIM_HORIZON

aws kinesis get-records --shard-iterator <ShardIterator>
# → dùng NextShardIterator cho lần đọc tiếp theo
```

### Shard iterator type

| Type | Đọc từ đâu |
|---|---|
| **TRIM_HORIZON** | Bản ghi **cũ nhất** còn trong stream |
| **LATEST** | Chỉ bản ghi **mới** từ bây giờ |
| AT/AFTER_SEQUENCE_NUMBER | Từ một sequence number cụ thể |
| AT_TIMESTAMP | Từ một thời điểm |

### Shared vs Enhanced fan-out

| | **Shared (classic)** | **Enhanced fan-out** |
|---|---|---|
| Cơ chế | Consumer **pull** (`GetRecords`) | Kinesis **push** (SubscribeToShard) |
| Throughput đọc | **2 MB/s/shard chia cho mọi consumer** | **2 MB/s/shard cho mỗi consumer** |
| Phù hợp | Ít consumer | Nhiều ứng dụng đọc cùng stream, độ trễ thấp |

### Thông số on-demand (theo console lúc quay)
- Ghi tối đa **200 MB/s**, **200.000 record/s**; đọc **400 MB/s/consumer** (enhanced fan-out).
- Provisioned: **$0.05/shard/giờ** + phí PUT.

### 💡 Mẹo thi SAA
- **KPL / KCL** = producer / consumer "xịn"; **SDK** = mức thấp, tự quản lý shard & iterator.
- Data trong record trả về là **base64**.
- **Nhiều consumer cần đọc cùng stream với throughput riêng** → **Enhanced Fan-Out**.

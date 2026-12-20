# Bài 234 – Tóm tắt Amazon DynamoDB

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tóm tắt **Amazon DynamoDB** – xuất hiện khá nhiều trong đề.

- **Công nghệ độc quyền** của AWS; database **managed, serverless, NoSQL**, độ trễ **mili-giây** sẵn có.
- **Hai capacity mode**:
  - **Provisioned** với auto scaling tùy chọn – tuyệt vời cho workload **êm, tăng/giảm dần** theo thời gian;
  - **On-demand** – không phải provision, tự scale – tuyệt vời cho workload **rất khó đoán** hoặc **đột biến mạnh**.
- **Có thể thay ElastiCache** làm **key/value store**, ví dụ lưu **session data** cho website, kết hợp **TTL** để hết hạn hàng sau một khoảng thời gian.
- **High availability**, mặc định trải **nhiều AZ**.
- **Đọc và ghi tách rời hoàn toàn**; hỗ trợ **transaction** trên table.
- **Cache đọc** tương thích hoàn toàn: **DAX** (DynamoDB Accelerator) → độ trễ đọc **micro-giây**. Để ý trong đề.
- **Bảo mật**, xác thực, phân quyền: qua **IAM**.
- **Xử lý sự kiện**:
  - **DynamoDB Streams** – stream mọi thay đổi, tích hợp **gọi Lambda** cho từng thay đổi;
  - Hoặc gửi vào **Kinesis Data Streams** – dùng được **Kinesis Data Firehose** và mọi tích hợp dựa trên KDS, **retention tới 1 năm**.
- **Global Tables**: nhân bản **active-active** đa region – ai cũng đọc/ghi được ở bất kỳ region nào.
- **Backup**:
  - **Automated** – cần bật **PITR**, restore vào **table mới** tại bất kỳ thời điểm nào tới **35 ngày**;
  - **On-demand** – giữ dài hạn, cũng restore vào **table mới**.
- **Export ra S3** trong cửa sổ PITR (35 ngày) **không dùng RCU**; **Import từ S3** vào **table mới** **không dùng WCU**.

Ở góc độ đề thi, khi cần **schema tiến hóa nhanh**, **schema linh hoạt** → DynamoDB là lựa chọn tuyệt vời.

**Use case:** phát triển **ứng dụng serverless**, dữ liệu là **document nhỏ** (tối đa vài trăm KB), hoặc **cache serverless phân tán**.

---

## 2. Phân tích & tóm tắt kiến thức

### DynamoDB trong một bảng

| Chủ đề | Điểm cần nhớ |
|---|---|
| Loại | **NoSQL**, **serverless**, độc quyền AWS |
| Latency | **ms**; với **DAX** → **µs** |
| Capacity | **Provisioned** (+auto scaling) / **On-demand** |
| HA | Multi-AZ mặc định |
| Transaction | Có |
| Streams | **DynamoDB Streams** (24h, → Lambda) / **Kinesis Data Streams** (≤ 1 năm, → Firehose…) |
| Đa region | **Global Tables** (active-active) |
| TTL | Tự xóa item hết hạn (session) |
| Backup | **PITR 35 ngày**, **on-demand backup** → **table mới** |
| S3 | **Export** (không tốn RCU), **Import** (không tốn WCU) |
| Item | Tối đa **400 KB** |

### 💡 Mẹo thi SAA
- **"Schema linh hoạt / thay đổi nhanh"** → **DynamoDB**.
- **"Session store serverless, tự hết hạn"** → **DynamoDB + TTL**.
- **"µs latency"** → **DAX**.
- **"Active-active đa region"** → **Global Tables**.

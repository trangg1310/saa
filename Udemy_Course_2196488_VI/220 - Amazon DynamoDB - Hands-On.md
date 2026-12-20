# Bài 220 – Amazon DynamoDB: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cùng xem DynamoDB lần đầu. DynamoDB cho phép **tạo table** – bấm **Create table**, **không có khái niệm tạo database**. Ngay lập tức phải tạo table → đây là **serverless database**.

### Tạo table
- Tên: **DemoTable**.
- Chọn **partition key** và tùy chọn **sort key**; tổ hợp hai cột là **primary key**. Đơn giản: partition key là **user_id**, không có sort key.

### Settings – quan trọng cho đề thi
Chọn **Customize settings** để xem hết tùy chọn.

**Read/write capacity settings** – hai lựa chọn:
- **On-demand**: rất đơn giản – trả cho số lần đọc/ghi thực tế ứng dụng thực hiện. Như đã nói, tuyệt vời khi workload **không dự đoán được**, vì on-demand **đắt hơn 2–3 lần** so với provisioned. Dùng với rủi ro của bạn, nhưng rất hợp với nhiều tình huống – đề thi sẽ hỏi về điều này.
- **Provisioned**: khi cần **quản lý và tối ưu chi phí** bằng cách cấp phát capacity đọc/ghi trước. Có **read capacity** và **write capacity**, mỗi cái có **auto scaling bật/tắt**:
  - **Tắt**: provision số capacity unit cố định, ví dụ **10 RCU**, **5 WCU**.
  - **Bật** (khi không biết trước cần bao nhiêu): **min = 1**, **max = 100**, **target utilization = 70%** → auto scaling tự điều chỉnh để giữ quanh 70%, cho cả đọc và ghi.
  Tôi tắt và đặt **1 RCU, 1 WCU**, nhưng đây là hai tùy chọn rất quan trọng cần biết.

**Indexes**: học ở bài sau. Có **capacity calculator** để tính RCU/WCU phù hợp – phức tạp hơn, liên quan đề Developer hơn.

Với 1 RCU và 1 WCU, **chi phí ước tính ~$0,71/tháng** cho table này.

**Encryption at rest**: bật. **Create table**.

### Thêm item
Vào table → **Explore table items** → **Create item**:
- `user_id = stephane_123`, thêm attribute `name = Stephane Maarek`, `favorite_movie = Memento`, `favorite_number = 42` (kiểu Number). Create → item đã vào table.
- Tạo item khác: `user_id = alice_456`, `name = Alice Doe`, `favorite_movie = Pocahontas`, thêm `age = 23`. Create.

Ta đã đặt **các attribute khác nhau** cho Alice và Stephane. Trong DynamoDB, **không cần mọi item có đủ mọi attribute** – thực tế **mỗi item có thể có attribute riêng**. Đó là sức mạnh của DynamoDB, công nghệ **NoSQL** so với **SQL**.

Còn rất nhiều tùy chọn trong table; bài sau sẽ mô tả những cái quan trọng cho đề thi. Bài này cần nắm: **đặt RCU/WCU hoặc on-demand**, và **thêm dữ liệu** vào table.

---

## 2. Phân tích & tóm tắt kiến thức

### Cấu hình capacity trong lab

| Chế độ | Cấu hình | Ghi chú |
|---|---|---|
| **On-demand** | Không cần cấu hình | Đắt hơn ~2–3× cho cùng lưu lượng ổn định |
| **Provisioned – Auto scaling OFF** | RCU = 10, WCU = 5 (vd) | Cố định |
| **Provisioned – Auto scaling ON** | Min 1, Max 100, **Target 70%** | Tự điều chỉnh (target tracking) |
| Lab | **1 RCU / 1 WCU** | ~**$0,71/tháng** |

### Đơn vị capacity (tham khảo thêm)
- **1 RCU** = 1 strongly consistent read/s (hoặc 2 eventually consistent) cho item **≤ 4 KB**.
- **1 WCU** = 1 write/s cho item **≤ 1 KB**.

### Dữ liệu mẫu – schema linh hoạt
```json
{ "user_id": "stephane_123", "name": "Stephane Maarek", "favorite_movie": "Memento", "favorite_number": 42 }
{ "user_id": "alice_456",    "name": "Alice Doe",       "favorite_movie": "Pocahontas", "age": 23 }
```

### 💡 Mẹo thi SAA
- DynamoDB: **tạo table, không tạo database**.
- Mỗi item có thể có **bộ attribute khác nhau** – chỉ **primary key** là bắt buộc.
- Provisioned + **auto scaling (target utilization)** là cách tối ưu chi phí cho tải biến động vừa phải.

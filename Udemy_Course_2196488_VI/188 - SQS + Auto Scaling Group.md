# Bài 188 – SQS + Auto Scaling Group

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tôi đã nói ta có thể dùng SQS queue cùng Auto Scaling Group. Giờ tôi chỉ cách làm và những **pattern** nó mở ra.

### Scale ASG theo độ dài queue
Có một SQS queue và một ASG. Các EC2 trong ASG **poll** message từ queue. Ý tưởng là **tự động scale ASG theo kích thước queue**. Ta xem CloudWatch metric **queue length**, tên là **`ApproximateNumberOfMessages`** – về cơ bản là số message còn lại trong queue.

Đặt alarm: nếu metric vượt, ví dụ **1.000** – tức có 1.000 message đang chờ xử lý, ta đang **xử lý chậm** – thì kích hoạt **CloudWatch Alarm**. Alarm này kích hoạt **scaling action** trên ASG vì ta không đủ EC2. ASG thêm EC2 → message được xử lý nhanh hơn → queue giảm. Cơ chế hoạt động **cả hai chiều**: scale up và scale down.

### Pattern 1: SQS làm buffer cho việc ghi database
Giả sử bạn chạy một đợt **sale cực lớn**, chiến dịch marketing lớn nhất đời. Mọi khách hàng đặt hàng. Đơn hàng được lưu vào database: **RDS / Aurora** (kiểu OLTP) hoặc **DynamoDB** (NoSQL). Giao dịch ghi vào rất nhanh, rất đột ngột. Ứng dụng có thể nhận request, nhưng ở một số giao dịch có thể **lỗi do database quá tải** → **mất giao dịch** của khách – rất tệ cho kinh doanh.

**Giải pháp:** dùng **SQS làm buffer cho việc ghi vào database** – một **pattern rất phổ biến trong đề thi**.
- Ứng dụng front không ghi thẳng vào DB, mà **gửi giao dịch vào SQS queue** – theo AWS là **scale vô hạn**, không gặp vấn đề throughput. Mọi giao dịch được gửi thành message → **không mất giao dịch nào**, chúng được lưu bền vững trong queue.
- Tạo **ASG thứ hai** chỉ để **dequeue**: nhận message và **insert vào database**. **Chỉ khi** chắc chắn đã insert thành công mới **xóa message** khỏi queue.
- → Đảm bảo **mọi giao dịch đều được ghi** vào database.

Pattern này chỉ dùng được khi **client không cần xác nhận ngay** rằng việc ghi vào DB đã xảy ra. Nhưng không sao: nếu đã ghi được vào SQS, ta gần như có đảm bảo nó **cuối cùng sẽ được ghi** vào DB.

### Pattern 2: Decouple các tầng ứng dụng
Một ứng dụng nhận request, xử lý rồi trả response. Thay vào đó ta tách ra: mọi request vào **front-end web app**, gửi request vào **SQS**, rồi **backend processing** nhận message và xử lý theo thời gian của mình. Scale từng phần tương ứng.

SQS sẽ là cách **rất, rất phổ biến** để trả lời câu hỏi trong đề – nay còn phổ biến hơn trước. Hễ thấy **decoupling**, **tải tăng đột biến (sudden spike load)**, **timeout**, hoặc cần chắc chắn **scale rất nhanh** → hãy nghĩ tới **SQS queue**.

---

## 2. Phân tích & tóm tắt kiến thức

### Cơ chế scale
```text
SQS Queue ──metric: ApproximateNumberOfMessages──► CloudWatch Alarm (> 1000)
                                                       │
                                                       ▼
                                          ASG scaling action (+N EC2)
EC2 trong ASG ◄── poll ── SQS
```
> 📝 Thực tế AWS khuyến nghị metric **"backlog per instance"** (ApproximateNumberOfMessages ÷ số instance) với **target tracking** để scale chính xác hơn. Trong đề SAA, chỉ cần nhớ **scale theo queue length**.

### Pattern "SQS as a buffer to database writes"
```text
Clients → [ASG Enqueue / Front-end] → SQS → [ASG Dequeue] → RDS / Aurora / DynamoDB
                                                  │
                              DeleteMessage CHỈ KHI insert thành công
```

| Không có SQS | Có SQS buffer |
|---|---|
| DB quá tải → lỗi → **mất đơn hàng** | Request nằm an toàn trong queue, **không mất** |
| Front-end phụ thuộc tốc độ DB | Front-end trả lời nhanh, ghi DB bất đồng bộ |
| – | ⚠️ Client **không nhận được xác nhận ghi DB ngay** |

### 💡 Mẹo thi SAA
- **"Không được mất giao dịch khi DB quá tải / traffic tăng đột biến"** → **SQS làm buffer** trước DB.
- **"Scale worker theo khối lượng công việc"** → ASG + CloudWatch Alarm trên **`ApproximateNumberOfMessages`**.
- Từ khóa gợi ý SQS: **decoupling, sudden spike, timeout, buffer, scale nhanh**.

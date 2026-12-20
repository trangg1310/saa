# Bài 183 – Amazon SQS: Tổng quan Standard Queue

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### SQS là gì
Cốt lõi của SQS là một **queue**, vì SQS là **Simple Queue Service**. Queue chứa **message**. Thứ gửi message vào queue gọi là **producer**. Có thể có một hoặc **nhiều producer** gửi nhiều message vào queue; message là bất cứ thứ gì bạn muốn, ví dụ "xử lý đơn hàng này", "xử lý video này".

Sau đó cần có thứ nhận và xử lý message, gọi là **consumer**. Consumer sẽ **poll** (thăm dò/kéo) message từ queue: hỏi queue "có message nào cho tôi không?", queue trả lời "có, đây". Consumer lấy message, xử lý, rồi **xóa** nó khỏi queue. Có thể có **nhiều consumer**.

→ Queue đóng vai trò **bộ đệm (buffer)** để **tách rời** producer và consumer.

### Standard Queue
SQS phức tạp và ta sẽ học sâu, nhưng sản phẩm đầu tiên là **SQS Standard Queue**. SQS là một trong **những dịch vụ lâu đời nhất** của AWS (hơn 10 năm), cách hoạt động đã rất ổn định. Là dịch vụ **fully managed**, dùng để **decouple ứng dụng**. Hễ thấy **application decoupling** trong đề thi → nghĩ tới **Amazon SQS**.

Đặc điểm:
- **Throughput không giới hạn**: gửi bao nhiêu message/giây cũng được, và queue chứa bao nhiêu message cũng được.
- **Message sống ngắn**: mặc định ở trong queue **4 ngày**, tối đa **14 ngày**. Message phải được consumer đọc và xóa trong khoảng retention này, nếu không sẽ **mất**.
- **Độ trễ thấp**: **< 10 ms** khi publish và receive.
- Message phải **nhỏ**: tối đa **1.024 KB** mỗi message.
- Có thể có **message trùng lặp**: đôi khi một message được giao hai lần → gọi là **at-least-once delivery** (giao ít nhất một lần). Khi viết ứng dụng phải tính đến điều này.
- Có thể **sai thứ tự**: **best-effort ordering** (cố gắng giữ thứ tự nhưng không đảm bảo). Có một loại SQS khác giải quyết hạn chế này, sẽ học sau.

### Producer
Producer gửi message vào SQS bằng **SDK**, API là **`SendMessage`**. Message được **lưu bền vững** trong queue cho đến khi consumer đọc và xóa (nghĩa là đã xử lý xong), trong giới hạn retention.

Use case: xử lý đơn hàng – đóng gói rồi gửi cho người mua – theo nhịp độ của mình. Bạn gửi vào queue một message có **order id**, **customer id**, và các thuộc tính khác (ví dụ địa chỉ). Consumer – ứng dụng bạn viết – xử lý message đó.

### Consumer
Consumer là ứng dụng **bạn tự viết code**, có thể chạy trên **EC2**, trên **server on-premises**, hoặc trên **AWS Lambda** (dịch vụ compute serverless, học sau).

Consumer **poll** SQS và có thể nhận **tối đa 10 message mỗi lần**. Code của bạn chịu trách nhiệm xử lý, ví dụ **insert đơn hàng vào RDS**. Xử lý xong, consumer xóa message bằng API **`DeleteMessage`** → đảm bảo không consumer nào khác thấy lại message đó.

### Nhiều consumer & scale ngang
Một queue có thể có **nhiều consumer** nhận và xử lý **song song**. Mỗi consumer nhận một tập message khác nhau. Nếu một message không được xử lý đủ nhanh, nó sẽ được consumer khác nhận → đó là lý do có **at-least-once delivery** và **best-effort ordering**. Consumer xong việc phải xóa message, nếu không consumer khác sẽ thấy.

→ Muốn tăng throughput xử lý: **thêm consumer** – **scale ngang (horizontal scaling)**.

### SQS + Auto Scaling Group
Đây là use case hoàn hảo: consumer chạy trên EC2 trong **ASG**, poll message từ SQS. ASG scale dựa trên metric **độ dài queue**: CloudWatch metric **`ApproximateNumberOfMessages`** có trên mọi queue. Đặt **CloudWatch Alarm**: khi queue length vượt ngưỡng → tăng capacity của ASG thêm X. Càng nhiều message (ví dụ website có đợt đơn hàng tăng vọt), ASG càng thêm EC2 để xử lý nhanh hơn. **Rất hay gặp trong đề thi.**

### Decouple các tầng ứng dụng
Ví dụ ứng dụng xử lý video: một ứng dụng **front-end** lớn nhận request, xử lý video rồi lưu vào S3. Vấn đề: xử lý video rất lâu, làm chậm website.
Thay vào đó, **tách** thành hai: front-end nhận request và gửi message vào **SQS**; tầng **back-end processing** riêng (trong **ASG riêng**) nhận message, xử lý video, lưu vào **S3**.
- Front-end và back-end **scale độc lập**.
- SQS có throughput và số message không giới hạn → rất an toàn, kiến trúc **robust & scalable**.
- Có thể chọn loại EC2 tối ưu cho từng tầng, ví dụ back-end dùng EC2 có **GPU** cho xử lý video.

### Bảo mật SQS
- **Encryption in-flight**: dùng **HTTPS API**.
- **Encryption at-rest**: dùng **KMS key**.
- **Client-side encryption**: nếu muốn, client tự mã hóa/giải mã – SQS không hỗ trợ sẵn.
- **Access control**: **IAM policy** điều khiển quyền gọi SQS API.
- **SQS Access Policy** (giống **S3 bucket policy**): hữu ích để **truy cập cross-account** hoặc cho **dịch vụ khác** (SNS, S3 event…) **ghi vào queue**.

---

## 2. Phân tích & tóm tắt kiến thức

### Thông số SQS Standard cần nhớ

| Thuộc tính | Giá trị |
|---|---|
| Throughput | **Không giới hạn** |
| Số message trong queue | **Không giới hạn** |
| Retention | Mặc định **4 ngày**, tối đa **14 ngày** (tối thiểu 1 phút) |
| Độ trễ | **< 10 ms** |
| Kích thước message | Tối đa **1 MiB (1.024 KB)** |
| Giao nhận | **At-least-once** (có thể trùng) |
| Thứ tự | **Best-effort** (có thể sai thứ tự) |
| Nhận mỗi lần | Tối đa **10 message** |

> 📝 Ghi chú: Trước tháng 8/2025, giới hạn kích thước message SQS là **256 KB** (bài lab 184 vẫn nhắc con số này). Hiện AWS đã nâng lên **1 MiB**. Nhiều đề thi/tài liệu cũ vẫn ghi 256 KB; nếu cần gửi payload lớn hơn → lưu dữ liệu vào **S3** và chỉ gửi **con trỏ (pointer)** qua SQS (SQS Extended Client Library).

### Các API cơ bản
```text
Producer:  SendMessage     (có thể SendMessageBatch)
Consumer:  ReceiveMessage  (tối đa 10 message)
           DeleteMessage   (xóa sau khi xử lý xong)
```

### Sơ đồ decouple điển hình
```text
Client → [Front-end ASG] → SQS Queue → [Back-end ASG (GPU)] → S3
                                  ↑
                CloudWatch: ApproximateNumberOfMessages → Alarm → Scale back-end ASG
```

### 💡 Mẹo thi SAA
- **"Decouple application tiers"** → SQS.
- Consumer **phải tự xóa message**; không xóa → message quay lại queue và bị xử lý lại.
- Ứng dụng consumer phải **idempotent** (xử lý trùng không gây lỗi) vì Standard Queue là at-least-once.
- Scale consumer theo **`ApproximateNumberOfMessages`** (queue length) qua CloudWatch Alarm.
- Cho **SNS / S3 ghi vào SQS** hoặc **cross-account** → cần **SQS Access Policy** (resource-based policy).

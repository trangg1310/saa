# Bài 274 – Amazon EventBridge: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Xem Amazon EventBridge. Có nhiều lựa chọn:
- **Rule with an event pattern** – làm ngay bây giờ;
- **Schedule rule** – cách cũ để lên lịch; giờ có **EventBridge Scheduler**, ta cũng sẽ xem;
- **Pipes** – gửi dữ liệu từ nguồn sự kiện tới đích, có **lọc** và **làm giàu (enrichment)** tùy chọn;
- **Schema registry** – xem schema của mọi sự kiện.

### Rule với event pattern
Mục tiêu: phản ứng khi một **EC2 instance bị terminate hoặc shut down**.
- **Create rule** → event source **AWS services** → có danh sách mọi sự kiện theo dịch vụ (Lambda, EC2, console actions… rất nhiều).
- Chọn sự kiện phổ biến: **EC2 Instance State-change Notification** – mỗi khi trạng thái EC2 thay đổi. Xem **schema** và **sample event**.
- Lọc theo **state**: chọn **Equals** với hai giá trị **shutting-down** và **terminated**. (Biết nhờ schema – sample event số 5 có `"state": "shutting-down"`, số 6 có `"state": "terminated"`.) **Event pattern** hiện bên phải.
- **Target**: rất nhiều lựa chọn – API Gateway, Batch job, reboot/terminate EC2, SNS, SQS… Ta muốn **nhận cảnh báo** → chọn **SNS topic** **demo-topic** (tạo nếu chưa có). Cần **execution role** để gửi vào topic – **tự động tạo**. Có thêm **retry policy** và **dead-letter queue**.
- Tên: **NotifyEC2InstanceShutdownOrTerminated** → Create. Từ giờ mỗi khi shut down/terminate EC2 sẽ nhận thông báo.

### EventBridge Scheduler
**Schedules → Create schedule**, tên **InvokeLambdaEveryHour**:
- **One-time** (một lần) hoặc **Recurring** (lặp lại);
- **Cron-based** hoặc **Rate-based** → rate **1 hour**, không có flexible time window.
- Target: chạy **ECS task**, ghi record vào **Data Firehose**, **invoke Lambda**… → chọn Lambda function. Xong là có lịch trong EventBridge.

### Event buses
- **Default event bus**: sự kiện do AWS sinh ra.
- **Custom event bus**: tự tạo, tự gửi sự kiện của mình → phát triển **ứng dụng tùy biến dựa trên EventBridge**.
- **Archive** sự kiện xảy ra trên bus, và **Replay** sự kiện cũ từ archive.

### Partner event sources
Nhận dữ liệu từ **đối tác bên thứ ba** vào account. Ví dụ dùng **Auth0**: sự kiện Auth0 được đưa vào EventBridge → dùng Lambda làm gì đó sau khi ai đó đăng nhập Auth0. Có rất nhiều đối tác.

### API destinations
Gửi sự kiện từ EventBridge tới một **HTTP endpoint bên ngoài** → tích hợp với hạ tầng riêng của bạn.

### Schemas
Mọi schema của sự kiện AWS, hoặc **custom registry** cho sự kiện riêng – hiểu hình dạng sự kiện trong EventBridge.

Có thể **disable** rule trong mục Rules.

---

## 2. Phân tích & tóm tắt kiến thức

### Event pattern trong lab
```json
{
  "source": ["aws.ec2"],
  "detail-type": ["EC2 Instance State-change Notification"],
  "detail": { "state": ["shutting-down", "terminated"] }
}
```

### Các thành phần console

| Thành phần | Chức năng |
|---|---|
| **Rules** (event pattern) | Lọc sự kiện → target |
| **Scheduler** | One-time / recurring (cron, rate) |
| **Pipes** | Source → filter → enrichment → target (point-to-point) |
| **Event buses** | Default / Custom; **Archive & Replay** |
| **Partner event sources** | Sự kiện từ SaaS (Auth0…) |
| **API destinations** | Gửi sự kiện tới HTTP endpoint ngoài |
| **Schema registry** | Schema AWS + custom |

### 💡 Mẹo thi SAA
- **"Thông báo khi EC2 bị terminate"** → EventBridge rule **EC2 Instance State-change** → **SNS**.
- **"Gọi Lambda mỗi giờ"** → **EventBridge Scheduler**.
- **"Gửi sự kiện tới API bên ngoài"** → **API destinations**.

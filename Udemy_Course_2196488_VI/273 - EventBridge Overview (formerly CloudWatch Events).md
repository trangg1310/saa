# Bài 273 – Tổng quan Amazon EventBridge (trước đây là CloudWatch Events)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon EventBridge** – trước đây gọi là **CloudWatch Events**. Đề thi sẽ dùng tên EventBridge, nhưng nếu bạn có kinh nghiệm AWS cũ thì nó từng tên CloudWatch Events.

### EventBridge làm được gì
- **Lên lịch cron job trên cloud**: "mỗi giờ hãy kích hoạt Lambda" chạy một script. Sự kiện sinh mỗi giờ.
- **Phản ứng theo event pattern**: rule phản ứng khi một dịch vụ làm gì đó. Ví dụ **IAM root user đăng nhập console** → gửi message vào **SNS topic** → nhận **email** – tính năng bảo mật tốt cho account.
- Nhiều đích: Lambda, SNS, SQS…

### Nguồn sự kiện
EventBridge nằm giữa, nhận sự kiện từ:
- **EC2**: start, stop, terminate…;
- **CodeBuild**: build thất bại;
- **S3**: ví dụ khi object được upload;
- **Trusted Advisor**: có phát hiện bảo mật mới;
- **CloudTrail** – combo tốt: **chặn bắt mọi API call** trong account – rất mạnh;
- **Schedule / cron**: mỗi 4 giờ, mỗi thứ Hai 8 giờ sáng, thứ Hai đầu tiên của tháng…

Có thể đặt **filter**, ví dụ chỉ sự kiện của **một bucket cụ thể**. EventBridge sinh một **JSON document** mô tả chi tiết sự kiện: instance nào start, ID, thời gian, IP…

### Đích (destinations)
JSON event gửi tới rất nhiều đích: **Lambda**, **AWS Batch** job, **ECS task**, **SQS**, **SNS**, **Kinesis Data Streams**, **Step Functions**, **CodePipeline**, **CodeBuild**, **SSM Automation**, **EC2 action** (start/stop/reboot)… Khả năng là vô tận.

### Các loại event bus
- **Default event bus**: dịch vụ AWS gửi sự kiện vào đây (như trên).
- **Partner event bus**: AWS tích hợp với **đối tác SaaS** – họ gửi sự kiện thẳng vào partner event bus của bạn: **Zendesk, Datadog, Auth0**… → phản ứng với thay đổi **bên ngoài AWS** ngay trong account.
- **Custom event bus**: tự tạo event bus; ứng dụng của bạn gửi **sự kiện riêng** vào, và dùng rule để gửi tới các đích.

Truy cập event bus **cross-account** bằng **resource-based policy**.

### Archive & Replay
- **Lưu trữ (archive)** sự kiện – tất cả hoặc một phần theo filter; retention **vô thời hạn** hoặc **có thời hạn**.
- **Replay** sự kiện đã lưu: ví dụ Lambda có bug, sửa xong muốn test lại bằng sự kiện cũ → replay. Rất tiện cho **debug, troubleshoot, sửa production**.

### Schema Registry
EventBridge nhận rất nhiều sự kiện, cần hiểu chúng trông thế nào (JSON). **Schema Registry**: EventBridge **phân tích sự kiện trong bus** và **suy ra schema**; từ schema có thể **sinh code** cho ứng dụng biết trước cấu trúc dữ liệu. Ví dụ schema cho một hành động CodePipeline, tải code bằng nút **Download code bindings**. Schema có **versioning**.

### Resource-based Policy
Quản lý quyền cho **một event bus cụ thể**: cho phép/từ chối sự kiện từ **region khác** hay **account khác**. Use case: **event bus trung tâm** trong **AWS Organization** gom sự kiện từ mọi account. Account trung tâm gắn resource-based policy cho phép account khác gửi; account khác gọi **`PutEvents`** vào event bus trung tâm.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
Sources                              EventBridge                           Targets
EC2 state change ─┐                                                    ┌─► Lambda
S3 events ────────┤                                                    ├─► SNS / SQS
CodeBuild ────────┤   ┌──────────────────────────┐                     ├─► Kinesis Data Streams
Trusted Advisor ──┼──►│ Event bus + Rules        │── JSON event ──────►├─► Step Functions
CloudTrail (API) ─┤   │ (event pattern / filter) │                     ├─► ECS task, AWS Batch
Schedule (cron) ──┘   └──────────────────────────┘                     ├─► CodePipeline / CodeBuild
                                                                       └─► SSM Automation, EC2 action
```

### Ba loại event bus

| Bus | Nguồn |
|---|---|
| **Default** | Dịch vụ AWS |
| **Partner** | SaaS (Zendesk, Datadog, Auth0…) |
| **Custom** | Ứng dụng của bạn (`PutEvents`) |

### Tính năng quan trọng

| Tính năng | Dùng để |
|---|---|
| **Schedule (cron/rate)** | **Serverless cron** |
| **Event pattern** | Phản ứng sự kiện (vd root login) |
| **Archive & Replay** | Debug, xử lý lại sự kiện |
| **Schema Registry** | Suy schema, **sinh code**, versioning |
| **Resource-based policy** | **Cross-account**, event bus trung tâm trong Organization |

### 💡 Mẹo thi SAA
- **"Chạy tác vụ theo lịch, serverless"** → **EventBridge Schedule + Lambda**.
- **"Phản ứng khi có API call cụ thể (vd root login, xóa bảng)"** → **CloudTrail + EventBridge rule** (bài 278).
- **"Nhận sự kiện từ SaaS (Zendesk, Datadog...)"** → **Partner event bus**.
- **"Gom sự kiện từ nhiều account"** → **Central event bus + resource-based policy**.

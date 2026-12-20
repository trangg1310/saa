# Bài 218 – RDS: Gọi Lambda & Event Notifications

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Có tích hợp chặt giữa RDS, Aurora và Lambda không? Có – trong một số trường hợp, ta có thể **gọi Lambda từ bên trong database instance**. Điều này cho phép **xử lý các sự kiện dữ liệu** xảy ra trong database.

### Gọi Lambda từ trong database
Được hỗ trợ bởi, ví dụ, **RDS for PostgreSQL** và **Aurora MySQL**.

Ví dụ: người dùng **insert** dữ liệu vào bảng **registration**. RDS được cấu hình để **gọi trực tiếp Lambda**. Lambda gửi **email chào mừng** cho người dùng, và họ nhận được.

- Việc này phải cấu hình **từ bên trong database** bằng cách kết nối vào nó – **không phải** cấu hình từ AWS console.
- **RDS instance là bên gọi Lambda**, nên phải đảm bảo có **kết nối mạng outbound** từ DB instance tới Lambda bằng cách nào đó: qua **public Internet**, **NAT Gateway**, **VPC Endpoint**… Kết nối mạng rất quan trọng.
- Ngoài ra, vì DB instance gọi Lambda, phải có **quyền để invoke Lambda**: đảm bảo DB instance có **IAM policy** phù hợp.

### RDS Event Notifications – hoàn toàn khác
Đây là các thông báo xảy ra **trong AWS**, cho bạn thông tin về **bản thân DB instance**: khi được tạo, khi khởi động… **Không có thông tin gì về dữ liệu** trong database. **Đừng mắc bẫy này.**

Có thể đăng ký nhận sự kiện về: **DB instance**, **DB snapshot**, **parameter group**, **security group**, **proxy**, **custom engine version**. Nhưng **không** nhận được thông tin về dữ liệu trong DB.

- Sự kiện **gần thời gian thực**, giao trong tối đa **5 phút**.
- Gửi tới **SNS**, hoặc bắt bằng **EventBridge**.
- Từ SNS có thể đẩy tiếp vào **SQS queue** hoặc **Lambda**; từ EventBridge có rất nhiều đích, gồm cả Lambda.

Nhớ: **không nhận được sự kiện dữ liệu** – phải dùng cách đầu tiên ở trên.

---

## 2. Phân tích & tóm tắt kiến thức

### Hai cơ chế dễ nhầm

| | **Gọi Lambda từ trong DB** | **RDS Event Notifications** |
|---|---|---|
| Loại sự kiện | **Dữ liệu** (insert, update trong bảng…) | **Hạ tầng** (instance created/started, snapshot, failover…) |
| Engine | **RDS PostgreSQL**, **Aurora MySQL** | Mọi engine RDS/Aurora |
| Cấu hình ở đâu | **Trong DB** (SQL, extension/procedure) | AWS console / API (event subscription) |
| Bên gọi | **DB instance** gọi Lambda | AWS gửi tới **SNS / EventBridge** |
| Yêu cầu | **Mạng outbound** (Internet/NAT/VPC Endpoint) + **IAM role** cho DB | – |
| Độ trễ | Ngay khi trigger | Gần real-time (≤ **5 phút**) |

### Sơ đồ
```text
(1) Data event:
User ─insert─► RDS PostgreSQL / Aurora MySQL ──invoke──► Lambda ──► Email chào mừng
                        (cần IAM + đường mạng outbound)

(2) Infra event:
RDS (instance/snapshot/parameter group/SG/proxy...) ──► SNS ──► SQS / Lambda / Email
                                                    └─► EventBridge ──► Lambda, ...
```

### 💡 Mẹo thi SAA
- **"Phản ứng khi có bản ghi mới được ghi vào RDS"** → **gọi Lambda từ trong DB** (PostgreSQL/Aurora MySQL), **không phải** RDS Event Notifications.
- **"Được báo khi DB failover / snapshot tạo xong"** → **RDS Event Notifications** → SNS/EventBridge.
- 📝 Với DynamoDB, tương đương "data event" là **DynamoDB Streams → Lambda** (bài 221).

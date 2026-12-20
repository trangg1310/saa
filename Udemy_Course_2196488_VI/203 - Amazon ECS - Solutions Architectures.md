# Bài 203 – Amazon ECS: Các kiến trúc giải pháp

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về vài kiến trúc giải pháp bạn có thể gặp với Amazon ECS.

### 1. ECS task được kích hoạt bởi EventBridge
Có một **ECS cluster chạy bằng Fargate** và các **S3 bucket**. Người dùng upload object vào S3 bucket. Bucket có thể tích hợp với **Amazon EventBridge** để gửi mọi sự kiện tới đó. EventBridge có **rule để chạy ECS task** theo sự kiện.

Task được tạo ra có **ECS task role** đi kèm; từ trong task, nó có thể **lấy object**, **xử lý**, rồi **ghi kết quả vào DynamoDB** – nhờ task role.

→ Ta đã tạo một **kiến trúc serverless** để **xử lý ảnh hoặc object** từ S3 bằng **Docker container**, dùng **EventBridge + ECS Fargate + ECS task role** để nói chuyện với S3 và DynamoDB.

### 2. ECS task theo lịch với EventBridge Schedule
ECS cluster chạy Fargate và EventBridge, ta **lên lịch một rule chạy mỗi 1 giờ**. Rule chạy ECS task trên Fargate → mỗi giờ một task mới được tạo và làm gì tùy ta. Ví dụ tạo task role có quyền S3 → mỗi giờ container thực hiện **batch processing** trên các file trong S3. Toàn bộ kiến trúc **serverless**.

### 3. ECS + SQS queue
Một service trên ECS có 2 task. Message được gửi vào **SQS queue**, service **poll** message từ queue và xử lý. Có thể bật **ECS Service Auto Scaling**: queue càng nhiều message, service càng có nhiều task nhờ auto scaling.

### 4. EventBridge bắt sự kiện từ ECS cluster
Dùng EventBridge để **chặn sự kiện bên trong ECS cluster**. Ví dụ muốn phản ứng khi **task bị dừng (exited)**: mọi task dừng hay khởi động trong cluster đều có thể thành **sự kiện trong EventBridge**, ví dụ "**ECS Task State Change**" với `lastStatus: STOPPED` và `stoppedReason`. Từ đó gửi tới **SNS topic** để **email cho quản trị viên**.

→ EventBridge giúp bạn **hiểu vòng đời container** trong ECS cluster.

---

## 2. Phân tích & tóm tắt kiến thức

### Các kiến trúc mẫu

| # | Kích hoạt | Luồng | Đặc điểm |
|---|---|---|---|
| 1 | **Sự kiện S3** | S3 → EventBridge → **ECS task (Fargate)** → DynamoDB | Xử lý object serverless bằng container |
| 2 | **Lịch** | EventBridge Schedule (mỗi 1h) → ECS task → S3 | **Batch job** serverless |
| 3 | **Hàng đợi** | SQS ← ECS service poll; **Service Auto Scaling** theo queue | Worker scale theo khối lượng |
| 4 | **Sự kiện ECS** | ECS Task State Change → EventBridge → SNS → Email | Giám sát vòng đời container |

### Ví dụ sự kiện ECS trong EventBridge
```json
{
  "source": "aws.ecs",
  "detail-type": "ECS Task State Change",
  "detail": {
    "lastStatus": "STOPPED",
    "stoppedReason": "Essential container in task exited"
  }
}
```

### Quyền cần có
- **Task role** của container: đọc S3, ghi DynamoDB, đọc SQS…
- EventBridge cần IAM role để được phép **`ecs:RunTask`** (và `iam:PassRole` cho task role).

### 💡 Mẹo thi SAA
- "Chạy **container** theo **sự kiện S3** / **theo lịch**, không quản lý server" → **EventBridge + ECS Fargate**.
- "Xử lý job dài (vượt giới hạn 15 phút của Lambda) theo sự kiện" → **ECS Fargate task** thay cho Lambda.
- "Cảnh báo khi container dừng bất thường" → **EventBridge rule trên ECS Task State Change → SNS**.

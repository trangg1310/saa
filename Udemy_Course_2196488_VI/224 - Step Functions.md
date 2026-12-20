# Bài 224 – AWS Step Functions

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tìm hiểu về **AWS Step Functions**.

Step Functions là cách để xây dựng **workflow trực quan (visual) và serverless** để **điều phối (orchestration)**, thường là các **Lambda function**. Bạn thiết kế một **đồ thị (graph)** và chỉ định ở mỗi bước: nếu **thành công** hoặc **thất bại** thì tiếp theo làm gì. Rất hay, vì bạn có thể có những **workflow phức tạp** trong AWS.

**Tính năng nội tại:** **tuần tự (sequencing)**, **chạy song song (parallel)**, **điều kiện (conditions)**, **timeout**, **xử lý lỗi (error handling)**… và nhiều nữa.

Không chỉ Lambda: Step Functions **tích hợp** với **EC2 instance**, **ECS task**, **server on-premises**, **API Gateway**, **SQS queue**… và rất nhiều dịch vụ AWS.

Có thể triển khai tính năng **phê duyệt của con người (human approval)**: workflow chạy tới một điểm, một người sẽ xem kết quả; nếu người đó nói **"Yes"** thì tiếp tục, **"No"** thì thất bại. Step Functions làm được điều này.

**Use case:** rất đa dạng – **xử lý đơn hàng (order fulfillment)**, **xử lý dữ liệu**, **ứng dụng web**, hoặc bất kỳ **workflow phức tạp** nào cần một đồ thị để hình dung.

---

## 2. Phân tích & tóm tắt kiến thức

### Ví dụ workflow xử lý đơn hàng
```text
Start
  │
  ▼
[Validate order (Lambda)] ──fail──► [Notify error (SNS)] ──► End
  │ success
  ▼
┌─ Parallel ───────────────────────┐
│ [Charge payment] [Reserve stock] │
└──────────────────────────────────┘
  │
  ▼
<Choice: amount > $1000?> ──yes──► [Human approval (wait for task token)]
  │ no                                      │ approve
  ▼                                         ▼
[Ship order (ECS task)] ◄───────────────────┘
  │
  ▼
End
```

### Tính năng chính

| Tính năng | Ý nghĩa |
|---|---|
| **Sequencing** | Chạy các bước tuần tự |
| **Parallel** | Chạy nhiều nhánh cùng lúc |
| **Choice** | Rẽ nhánh theo điều kiện |
| **Wait / Timeout** | Chờ, giới hạn thời gian |
| **Retry / Catch** | Thử lại, xử lý lỗi |
| **Human approval** | Dừng chờ con người phê duyệt |

### Tích hợp
Lambda, **EC2**, **ECS/Fargate task**, **on-premises**, **API Gateway**, **SQS**, SNS, DynamoDB, Glue, Batch… (hơn 200 dịch vụ qua AWS SDK integration).

### 💡 Mẹo thi SAA
- **"Điều phối nhiều Lambda / nhiều bước, có retry, rẽ nhánh, song song"** → **Step Functions**.
- **"Workflow cần con người phê duyệt"** → **Step Functions** (callback / task token).
- **"Workflow trực quan, serverless"** → Step Functions (không phải SQS hay SNS).
- 📝 Hai loại workflow: **Standard** (chạy tới 1 năm, exactly-once) và **Express** (tới 5 phút, khối lượng cực lớn, rẻ hơn).

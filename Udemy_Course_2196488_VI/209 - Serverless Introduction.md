# Bài 209 – Giới thiệu Serverless

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ bàn về **serverless** là gì. Serverless là một thứ mới. Khi dùng dịch vụ serverless, lập trình viên **không phải quản lý server nữa**. Không phải là **không còn server**, chỉ là **bạn không quản lý chúng**. Bạn chỉ **deploy code**, và ban đầu là chỉ deploy **function**.

Ban đầu serverless nghĩa là **Function as a Service (FaaS)**, nhưng giờ serverless mang nghĩa rộng hơn nhiều. Lúc đầu serverless được tiên phong bởi **AWS Lambda** (sẽ học trong section này), nhưng giờ bao gồm **mọi thứ được quản lý từ xa**: **database, messaging, storage**… miễn là **bạn không provision server**. Serverless không có nghĩa là không có server, mà là **bạn không thấy chúng** hoặc **không provision chúng**.

### Kiến trúc serverless tham khảo trên AWS
- Người dùng lấy **nội dung tĩnh** từ **S3 bucket** – phục vụ như một website hoặc qua **CloudFront + S3**;
- **Đăng nhập** bằng **Cognito** – nơi lưu danh tính người dùng;
- Gọi **REST API** qua **API Gateway**;
- API Gateway gọi **Lambda function**;
- Lambda **lưu và lấy dữ liệu** từ **DynamoDB**.

Đây chỉ là một ví dụ. Section này sẽ dành cho việc học Lambda, DynamoDB, API Gateway, Cognito…

### Các dịch vụ serverless trên AWS
- **Lambda, DynamoDB, Cognito, API Gateway, Amazon S3**;
- Những thứ đã học: **SNS và SQS** – đúng vậy, ta không quản lý server nào cho SQS và SNS, chúng tự scale → phù hợp định nghĩa serverless;
- **Kinesis Data Firehose** – scale theo throughput, trả theo mức dùng, không provision server;
- **Aurora Serverless** – database Aurora scale theo nhu cầu mà bạn không quản lý server;
- **Step Functions**;
- **Fargate** – chức năng serverless của ECS, ta không provision hạ tầng để chạy Docker container.

Bài sau bắt đầu với **AWS Lambda**. Sẽ có rất nhiều nội dung, và **đề thi kiểm tra kiến thức serverless rất nhiều**.

---

## 2. Phân tích & tóm tắt kiến thức

### Serverless nghĩa là gì
- ❌ Không phải "không có server".
- ✅ **Không provision, không quản lý server**; tự scale; **trả theo mức dùng**.
- Khởi đầu là **FaaS** (Lambda), nay mở rộng sang DB, messaging, storage, container.

### Kiến trúc serverless tham chiếu
```text
User ──► CloudFront + S3 (static content)
  │
  ├──► Cognito (đăng nhập, danh tính)
  │
  └──► API Gateway (REST) ──► Lambda ──► DynamoDB
```

### Danh sách dịch vụ serverless cần nhớ

| Nhóm | Dịch vụ |
|---|---|
| Compute | **Lambda**, **Fargate** |
| Database | **DynamoDB**, **Aurora Serverless** |
| API / Auth | **API Gateway**, **Cognito** |
| Storage | **S3** |
| Messaging / Streaming | **SNS**, **SQS**, **Data Firehose** |
| Orchestration | **Step Functions** |

### 💡 Mẹo thi SAA
- Đề hỏi giải pháp **"ít vận hành nhất (least operational overhead)"**, **"không quản lý server"**, **"trả theo mức dùng"** → ưu tiên các dịch vụ trong bảng trên.

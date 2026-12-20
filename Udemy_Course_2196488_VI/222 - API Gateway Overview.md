# Bài 222 – Tổng quan Amazon API Gateway

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tới giờ ta đã biết tạo Lambda function và dùng DynamoDB làm database cho API, thực hiện create/read/update/delete trên table. Giờ ta muốn **client gọi được Lambda** theo cách nào đó. Có nhiều cách:
- Client **gọi trực tiếp** Lambda – nhưng client cần **IAM permission**;
- Dùng **Application Load Balancer** ở giữa client và Lambda, expose Lambda thành **HTTP endpoint**;
- Cách cuối: **API Gateway** – dịch vụ **serverless** của AWS để tạo **REST API** **public** cho client. Client nói chuyện với API Gateway, và API Gateway **proxy request** tới Lambda.

Dùng API Gateway vì nó cung cấp **nhiều hơn một HTTP endpoint**: **xác thực**, **usage plan**, **development stage**… Tích hợp API Gateway với Lambda cho ta **ứng dụng hoàn toàn serverless**, không hạ tầng nào phải quản lý.

### Tính năng
- Hỗ trợ **WebSocket** → **streaming thời gian thực**.
- **Quản lý phiên bản API**: v1 → v2 → v3 mà **không làm hỏng client**.
- **Nhiều môi trường**: dev, test, prod.
- **Bảo mật**: rất nhiều cách cho **authentication** và **authorization**.
- Tạo **API key**, **throttling request** khi client gọi quá nhiều.
- Dùng chuẩn **Swagger / OpenAPI 3.0** để **import** nhanh API, và **export** ra Swagger/OpenAPI.
- **Biến đổi và kiểm tra (validate)** request/response ở cấp API Gateway.
- **Sinh SDK** và đặc tả API; **cache response** của API.
→ Nhiều tính năng mà một ALB đơn giản không có.

### Tích hợp (integration)
- **Lambda function**: cách phổ biến nhất và rất dễ để expose REST API dựa trên Lambda – ứng dụng hoàn toàn serverless.
- **HTTP**: expose **bất kỳ HTTP endpoint** nào ở backend – ví dụ HTTP API on-premises, hoặc ALB trên cloud. Tại sao? Để tận dụng **rate limiting, caching, xác thực người dùng, API key**… Rất hữu ích khi đặt một lớp API Gateway trước HTTP endpoint.
- **AWS Service**: expose **bất kỳ AWS API nào** qua API Gateway, ví dụ **khởi chạy workflow Step Functions**, **gửi message vào SQS** trực tiếp. Tại sao? Để thêm **xác thực**, **public API**, hoặc **kiểm soát tốc độ** cho dịch vụ AWS.

**Ví dụ – API Gateway + Kinesis Data Streams:** muốn người dùng gửi dữ liệu vào KDS **một cách an toàn**, **không phải cấp AWS credential** cho họ. Đặt API Gateway giữa client và KDS: client gửi HTTP request tới API Gateway, API Gateway được cấu hình gửi message vào KDS – **không quản lý server nào**. Từ KDS có thể gửi record vào **Kinesis Data Firehose** rồi vào **S3** dạng JSON. Bạn có thể **expose bất kỳ dịch vụ AWS** ra ngoài qua API Gateway.

### Endpoint types – 3 cách triển khai
1. **Edge-Optimized (mặc định)**: cho **client toàn cầu**. Request được định tuyến qua **CloudFront Edge location** để giảm độ trễ. API Gateway vẫn **chỉ ở một region**, nhưng truy cập hiệu quả từ mọi Edge location.
2. **Regional**: khi không muốn dùng Edge location – kỳ vọng **mọi người dùng ở cùng region** với API Gateway. Nếu muốn, có thể **tự tạo CloudFront distribution** – kết quả giống Edge-Optimized nhưng **kiểm soát nhiều hơn** về chiến lược cache và cài đặt CloudFront.
3. **Private**: **không public**, chỉ truy cập **từ trong VPC**, dùng **interface VPC endpoint (ENI)**. Định nghĩa quyền truy cập bằng **resource policy**.

### Bảo mật
**Xác định người dùng:**
- **IAM role**: rất hữu ích cho **ứng dụng nội bộ**, ví dụ chạy trên EC2, muốn gọi API trên API Gateway.
- **Amazon Cognito**: cho **người dùng bên ngoài**, ví dụ ứng dụng **mobile/web**.
- **Custom Authorizer** (**Lambda function**): nếu muốn tự cài logic riêng.

**HTTPS với custom domain** qua tích hợp **AWS Certificate Manager (ACM)**:
- **Edge-Optimized** → certificate **phải ở us-east-1**;
- **Regional** → certificate ở **cùng region với API Gateway stage**.
- Phải tạo **CNAME** hoặc **A-Alias record** trong **Route 53** trỏ domain tới API Gateway.

---

## 2. Phân tích & tóm tắt kiến thức

### Ba cách gọi Lambda từ client

| Cách | Ưu/nhược |
|---|---|
| Gọi trực tiếp | Client cần **IAM credential** |
| **ALB** → Lambda | HTTP endpoint đơn giản, ít tính năng |
| **API Gateway** → Lambda | **Auth, throttling, API key, cache, stage, versioning, WebSocket, transform/validate** |

### Các loại integration

| Integration | Ví dụ | Lý do |
|---|---|---|
| **Lambda** | REST API serverless | Phổ biến nhất |
| **HTTP** | API on-prem, ALB | Thêm rate limiting, cache, auth, API key |
| **AWS Service** | SQS SendMessage, Step Functions StartExecution, Kinesis PutRecord | Expose dịch vụ AWS **không cần cấp credential** cho client |

### Endpoint types

| Loại | Đối tượng | Ghi chú |
|---|---|---|
| **Edge-Optimized** (mặc định) | Client **toàn cầu** | Đi qua CloudFront edge; **cert ACM ở us-east-1** |
| **Regional** | Client **cùng region** | Có thể tự gắn CloudFront; **cert cùng region** |
| **Private** | Trong **VPC** | **Interface VPC Endpoint** + **resource policy** |

### Bảo mật – chọn cơ chế

| Người dùng | Cơ chế |
|---|---|
| Ứng dụng nội bộ AWS (EC2, Lambda…) | **IAM** (SigV4) |
| Người dùng mobile/web | **Cognito User Pools** |
| Logic tùy biến / IdP bên thứ ba | **Lambda Authorizer** (custom authorizer) |

### 💡 Mẹo thi SAA
- **"Expose REST API serverless"** → **API Gateway + Lambda**.
- **"Cho client bên ngoài gửi dữ liệu vào Kinesis/SQS mà không cấp AWS credential"** → **API Gateway AWS Service integration**.
- **"API chỉ truy cập trong VPC"** → **Private API** + VPC Endpoint.
- **"Giới hạn số request mỗi client"** → **Usage Plan + API Key + throttling**.
- Cert ACM cho **Edge-Optimized** phải ở **us-east-1**.

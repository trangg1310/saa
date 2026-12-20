# Bài 228 – Kiến trúc Microservices

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về **microservices** – không hẳn là serverless, nhưng vẫn là một thảo luận rất thú vị.

### Mục tiêu
Muốn chuyển sang **kiến trúc microservice**, nhiều service tương tác với nhau, có thể qua **REST API**. Kiến trúc của mỗi microservice **có thể khác nhau** về hình thức – ta tự do. Lý do dùng microservice:
- **Vòng đời phát triển gọn hơn** cho từng service;
- Mỗi service **scale độc lập**;
- Mỗi service có **code repository riêng**.

### Ví dụ ba microservice
**Service 1:** người dùng gọi qua **HTTPS**; ta chọn **Elastic Load Balancer → ECS → DynamoDB**. (ECS là để chạy **Docker container** trên AWS.) Microservice thường có **DNS name/URL**, ví dụ **service1.example.com**: client hỏi **Route 53**, nhận **alias record**, rồi tương tác với service.

**Service 2:** kiến trúc serverless cổ điển, nhưng thay DynamoDB bằng **ElastiCache** (cho vui, để trộn lẫn – ElastiCache hoàn toàn làm backend cho Lambda được): **API Gateway → Lambda → ElastiCache**. Service 2 cũng **gọi service 1**: Lambda gọi tới ELB của service 1 để lấy thông tin cần cho response.

**Service 3:** cũng dùng **ELB**, nhưng không serverless: **EC2 Auto Scaling + Amazon RDS** – kiến trúc cổ điển hơn. EC2 phải **gọi service 2** trước khi ra quyết định (nét đứt trên sơ đồ). URL: **service3.example.com**.

→ Bạn **tự do thiết kế mỗi microservice** theo cách mình muốn; đó là lý do có nhiều kiến trúc "ngẫu nhiên" khác nhau.

### Hai pattern giao tiếp
- **Đồng bộ (synchronous)**: gọi **trực tiếp** tới microservice khác – **API Gateway**, **Load Balancer** là cách tốt để gọi HTTPS.
- **Bất đồng bộ (asynchronous)**: dùng **SQS, Kinesis, SNS, Lambda trigger, S3**… Ví dụ: "tôi đặt một message vào SQS, tôi không quan tâm khi nào có phản hồi, thực ra không cần phản hồi, sẽ có thứ khác xảy ra".

### Thách thức của microservices
- **Chi phí phát sinh** khi tạo mỗi microservice mới;
- Khó **tối ưu mật độ/mức sử dụng server**;
- **Phức tạp** khi chạy **nhiều phiên bản** của mỗi microservice cùng lúc;
- **Bùng nổ code phía client** để tích hợp với nhiều service riêng lẻ.

Phần lớn (hoặc một số) thách thức được giải bằng **pattern serverless**:
- **API Gateway, Lambda tự scale**, trả theo mức dùng → không lo mức sử dụng server;
- Dễ **clone API**, tái tạo môi trường trong API Gateway;
- **Sinh client SDK** qua tích hợp **Swagger** của API Gateway.

Tóm lại: **microservice là một kiểu thiết kế**, có thể dùng bất kỳ thứ gì ở trên; nó giải quyết vài vấn đề và cũng thêm vài vấn đề.

---

## 2. Phân tích & tóm tắt kiến thức

### Sơ đồ ba microservice
```text
Route 53: service1.example.com / service2... / service3... (Alias)

Service 1: HTTPS ─► ELB ─► ECS ─► DynamoDB
Service 2: HTTPS ─► API Gateway ─► Lambda ─► ElastiCache
                                     └──(sync)──► ELB của Service 1
Service 3: HTTPS ─► ELB ─► EC2 ASG ─► RDS
                              └──(sync)──► Service 2
```

### Sync vs Async

| | **Synchronous** | **Asynchronous** |
|---|---|---|
| Cơ chế | Gọi trực tiếp, chờ phản hồi | Gửi message/sự kiện, không chờ |
| Công cụ | **API Gateway**, **ALB/NLB** | **SQS**, **SNS**, **Kinesis**, **EventBridge**, Lambda trigger, S3 event |
| Ưu | Đơn giản, có kết quả ngay | **Tách rời**, chịu lỗi, chịu tải đột biến |
| Nhược | Lỗi lan dây chuyền, phụ thuộc chặt | Phức tạp hơn để theo dõi |

### Thách thức → giải pháp serverless

| Thách thức | Serverless giúp |
|---|---|
| Overhead tạo service mới | API Gateway + Lambda dựng nhanh |
| Mật độ/mức sử dụng server | **Tự scale, trả theo mức dùng** |
| Nhiều version chạy song song | API Gateway **stages**, Lambda **versions/aliases** |
| Nhiều client code | **Sinh SDK** từ Swagger/OpenAPI |

### 💡 Mẹo thi SAA
- Microservices: **scale độc lập**, **deploy độc lập**, mỗi service **chọn công nghệ riêng**.
- Muốn **giảm phụ thuộc chặt** giữa các service → chuyển sang **async** với **SQS/SNS/EventBridge**.

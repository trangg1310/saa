# Bài 388 – Mẹo thi AWS Certified Solutions Architect – Associate

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### 1. Có làm mới có giỏi (practice makes perfect)
- Nếu mới với AWS, có thể bạn bị choáng bởi khóa học → thực hành AWS qua khóa học, **đừng vội đi thi**. Đây **không phải cuộc đua**, mà là thử thách để biết mình hiểu AWS.
- Đề khuyến nghị **≥ 1 năm kinh nghiệm thực hành** – điều không giả được. Bạn có thể trả lời được mọi câu, nhưng **thực hành** là cách tôi học AWS và cũng là cách bạn nên học.
- Thấy quá tải → **học lại lần nữa**. Rất nhiều kiến thức mới, ngay cả tôi cũng thỉnh thoảng phải xem lại.

### 2. Loại trừ
- Hầu hết câu hỏi là **tình huống (scenario)**, khá dài, có gợi ý.
- Trước tiên **loại bỏ các đáp án chắc chắn sai** → còn một hai đáp án, dễ chọn đúng; hiểu cái nào **hợp lý nhất**.
- **Rất ít câu bẫy**. Tình huống có thể dẫn bạn nghĩ sang hướng khác vì nhắc EBS, ASG, SSM…, nhưng **đừng nghĩ quá nhiều**.
- Đáp án **khả thi nhưng quá phức tạp** → **có lẽ sai**.
- Chưa biết đáp án → **vẫn chọn một**, rồi **flag** để xem lại sau.

### 3. Đọc lướt whitepaper
Ba whitepaper nên đọc:
- **Architecting for the Cloud: AWS Best Practices**;
- **AWS Well-Architected Framework**;
- **AWS Disaster Recovery** (có link vì khó tìm).

Khóa học đã đề cập các khái niệm quan trọng nhất, nhưng đọc thêm giúp củng cố và hiểu sâu hơn.

### 4. Đọc FAQ của dịch vụ
Không nắm chắc một dịch vụ → đọc **FAQ**. **Phần lớn câu hỏi trong đề** nằm ở đây. Ví dụ VPC: `aws.amazon.com/vpc/faqs`.

### 5. Tham gia cộng đồng AWS
- Tham gia khóa học, **trả lời Q&A** của người khác, giúp người khác; xem câu hỏi người khác hỏi – có thể bạn có cùng thắc mắc, câu trả lời giúp gỡ rối.
- **Làm bài thi thử** trong section này – bắt buộc để chắc chắn đã sẵn sàng.
- Diễn đàn, blog, **meetup** địa phương ở hầu hết thành phố.
- Xem video **re:Invent** – hội nghị của Amazon trên YouTube.

---

## 2. Phân tích & tóm tắt kiến thức

### Chiến thuật làm bài
```text
1. Đọc câu hỏi cuối trước → biết đang hỏi gì (rẻ nhất? ít vận hành nhất? HA nhất?)
2. Gạch từ khóa ràng buộc trong tình huống
3. Loại đáp án sai chắc chắn
4. So hai đáp án còn lại theo từ khóa ràng buộc
5. Chưa chắc → chọn tạm + FLAG → làm tiếp
6. Cuối giờ quay lại các câu flag
```

### Từ khóa → hướng đáp án

| Từ khóa trong đề | Thường chỉ tới |
|---|---|
| "**least operational overhead**", "fully managed" | Dịch vụ **managed/serverless** (Lambda, Fargate, Aurora Serverless, DynamoDB) |
| "**most cost-effective**" | Spot, S3 lifecycle/IA/Glacier, Gateway Endpoint, Savings Plans |
| "**highly available**" | **Multi-AZ**, ASG nhiều AZ, ELB |
| "**decouple**" | **SQS / SNS / EventBridge** |
| "**real-time** streaming" | **Kinesis Data Streams** |
| "**without managing servers**" | **Serverless** |
| "**encrypt** + audit key usage" | **KMS** (+ CloudTrail) |
| "**rotate credentials** automatically" | **Secrets Manager** |
| "**global**, low latency, static IP" | **Global Accelerator** |
| "cache **content** gần user" | **CloudFront** |

### Checklist trước khi thi
- [ ] Làm hết bài thi thử, đạt ổn định **≥ 80%**
- [ ] Đọc lại các bài "Section Summary" và bảng so sánh trong thư mục này
- [ ] Đọc FAQ: **S3, EC2, VPC, RDS, DynamoDB, SQS**
- [ ] Ôn **Well-Architected** (6 trụ cột) + **DR** (4 chiến lược)
- [ ] Đăng ký **ESL +30** (bài 392) nếu không phải người bản ngữ

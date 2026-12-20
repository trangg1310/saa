# Bài 385 – Ví dụ kiến trúc: AWS Architecture Center & Solutions Library

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Trong khóa học, tôi cố biến việc xem các **mẫu kiến trúc quan trọng** thành điểm khác biệt lớn – không thể có khóa Solutions Architect mà không xem kiến trúc giải pháp. Ta đã xem:
- Kiến trúc **cổ điển**: EC2, ELB, RDS, ElastiCache…
- Kiến trúc **serverless cloud-native**: S3, Lambda, DynamoDB, CloudFront, API Gateway…

Muốn xem thêm, có **hai link** trên website AWS rất tuyệt mà ít người biết.

### 1. AWS Architecture Center
- Nơi có **kiến trúc tham khảo** và **sơ đồ**. Có link tới Well-Architected Framework…
- Kéo xuống: duyệt nội dung với **hơn 2.000 sơ đồ kiến trúc**; bên trái có **bộ lọc**.
- Ví dụ "**Automate your DR solution for relational databases**" → xem bản **PDF** hoặc **HTML**: rất chi tiết, có sơ đồ kiến trúc, giải thích đầy đủ, có cả **CloudFormation template**, function…
- Ví dụ **WordPress**: "Best practices for WordPress on AWS" → PDF có nhiều sơ đồ, kể cả sơ đồ lớn, văn bản kỹ lưỡng giúp bạn **nâng tầm** Solutions Architect.

### 2. AWS Solutions Library
- **Giải pháp và hướng dẫn đã được kiểm duyệt (vetted)** cho các use case kinh doanh và kỹ thuật.
- Cung cấp không chỉ sơ đồ mà còn **CloudFormation template để triển khai thật**.
- Ví dụ **Live Streaming on AWS**: kiến trúc **HA** cho trải nghiệm xem **real-time** tin cậy; có hai biến thể dùng dịch vụ khác nhau; chi tiết kỹ thuật, **implementation guide**, **Launch in the console** (CloudFormation template), **source code trên GitHub**.
- Duyệt **theo ngành**, **giải pháp liên ngành**, **theo công nghệ**, **theo loại tổ chức**; nhiều bộ lọc.
- Ví dụ gõ "serverless" → **Serverless Image Handler**: xử lý ảnh (smart cropping, content moderation…), có sơ đồ, CloudFormation template, implementation guide.

Hai tài nguyên này đưa bạn vào **thế giới thực** của kiến trúc giải pháp.

---

## 2. Phân tích & tóm tắt kiến thức

| Tài nguyên | Nội dung | Điểm mạnh |
|---|---|---|
| **AWS Architecture Center** | **2.000+ sơ đồ** kiến trúc tham khảo, whitepaper, best practice | Học thiết kế, có giải thích chi tiết |
| **AWS Solutions Library** | **Giải pháp đã kiểm duyệt** + **CloudFormation + source code** | **Triển khai ngay** (vd Instance Scheduler, Serverless Image Handler, Live Streaming) |

**Gợi ý học thêm:** chọn 3–5 kiến trúc trong Architecture Center liên quan tới dịch vụ còn yếu, tự vẽ lại sơ đồ và giải thích vì sao chọn từng dịch vụ – đây là cách luyện tư duy giải đề SAA rất hiệu quả.

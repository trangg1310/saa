# Bài 387 – Kiểm tra tiến độ học: đối chiếu Exam Guide

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Xem ta đã học tới đâu bằng cách đối chiếu **trang chứng chỉ** và **exam guide**. Trên trang **AWS Certified Solutions Architect – Associate**, kéo xuống có **exam guide** và **sample questions**.

### Exam guide
- Tài liệu dài **17 trang**, mô tả những gì bạn cần biết.
- Phụ lục cuối có danh sách **dịch vụ có thể được hỏi** (concepts that might be covered). Không phải tất cả đều có trong đề; khóa học được xây theo những gì **tôi biết là có trong đề**. Thấy dịch vụ trong danh sách mà khóa học không dạy → **đừng hoảng**; nếu học viên phản hồi là có trong đề, tôi sẽ thêm bài.
- Khuyến nghị **1 năm kinh nghiệm thực hành**, nhưng sau khóa học bạn sẽ đủ kinh nghiệm.

### Dạng câu hỏi
- **Multiple choice**: **1 đáp án đúng**, 3 sai.
- **Multiple response**: **2+ đáp án đúng** trong **5** lựa chọn.
- **Không bị trừ điểm khi đoán** → trả lời sai hay bỏ trống đều không bị trừ → **trả lời tất cả câu hỏi**.

### Chấm điểm
- **15 câu không tính điểm** mà bạn không biết là câu nào – AWS dùng để thử câu hỏi mới. → Bạn được chấm trên **50/65** câu.
- Điểm từ **100 đến 1000**, **tối thiểu đỗ là 720**.

### 4 domain
Kết quả cho biết bạn **đạt/không đạt từng domain**, **không cho điểm từng domain**, và **không bao giờ** cho biết câu nào đúng/sai – chỉ có **tổng điểm** và trạng thái từng domain.
- **30%** – **Thiết kế kiến trúc bảo mật** – bảo mật rất quan trọng;
- **26%** – **Thiết kế kiến trúc resilient** – high availability…;
- **24%** – **Thiết kế kiến trúc hiệu năng cao** – chọn dịch vụ, tính năng, tùy chọn tốt nhất cho use case;
- **20%** – **Thiết kế kiến trúc tối ưu chi phí** – tiết kiệm trên cloud.

Mỗi domain có các **task** và **knowledge/skill** chi tiết. Tôi không đọc hết (sẽ rất chán), nhưng khóa học được thiết kế sau khi đọc mọi domain, task, skill. Chưa tự tin chỗ nào → quay lại khóa học, hoặc tốt hơn, giờ bạn đã đủ kiến thức để **đọc tài liệu AWS**.

Nếu có câu ngoài khóa học, thường chỉ **một câu trên 65** – không ảnh hưởng khả năng đỗ. Tôi muốn bạn đạt điểm cao.

---

## 2. Phân tích & tóm tắt kiến thức

### Thông tin bài thi SAA-C03

| Mục | Giá trị |
|---|---|
| Số câu | **65** (50 tính điểm + **15 không tính**) |
| Dạng | Multiple choice (1/4), Multiple response (≥2/5) |
| Điểm | 100–1000, **đỗ ≥ 720** |
| Trừ điểm đoán | **Không** → trả lời hết |
| Kết quả | Tổng điểm + pass/fail theo domain |

### Tỷ trọng domain

| Domain | Tỷ trọng | Chủ đề chính |
|---|---|---|
| 1. **Secure** Architectures | **30%** | IAM, Organizations/SCP, KMS, Secrets Manager, VPC security, WAF, Shield, Cognito |
| 2. **Resilient** Architectures | **26%** | Multi-AZ, ASG, ELB, Route 53, SQS/SNS decoupling, DR, Backup |
| 3. **High-Performing** Architectures | **24%** | EC2 types, EBS/EFS/FSx, S3, ElastiCache, CloudFront, Kinesis, DynamoDB |
| 4. **Cost-Optimized** Architectures | **20%** | Purchasing options, S3 classes, lifecycle, networking cost, Cost Explorer |

```text
Secure      ██████████████████████████████  30%
Resilient   ██████████████████████████      26%
Performance ████████████████████████        24%
Cost        ████████████████████            20%
```

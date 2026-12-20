# Bài 383 – AWS Well-Architected Framework & Well-Architected Tool

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**AWS Well-Architected Framework** vừa là **framework** vừa có **công cụ** giúp xây ứng dụng tốt trên AWS. Tài liệu khá dài, tôi tóm tắt trong vài slide.

### Nguyên tắc chung
Áp dụng best practice để đạt kết quả. Các hướng dẫn chính:
- **Ngừng đoán capacity cần dùng** – dùng **Auto Scaling group**…
- **Kiểm thử hệ thống ở quy mô production**: trên AWS dựng hạ tầng lớn để test rất nhanh rồi tắt sau một giờ → không có lý do gì không test ở quy mô production.
- **Tự động hóa** để **thử nghiệm kiến trúc** dễ hơn: có template CloudFormation thì dễ triển khai ở nhiều môi trường để thử.
- **Kiến trúc tiến hóa (evolutionary architecture)**: kiến trúc thay đổi theo thời gian – bắt đầu bằng EC2 + load balancer, tiến tới **serverless** như API Gateway + Lambda. Thiết kế dựa trên yêu cầu thay đổi.
- **Định hướng kiến trúc bằng dữ liệu (data-driven)**.
- **Cải tiến qua game day**: thử kiến trúc như production, ví dụ mô phỏng ngày **flash sale** gây áp lực lớn, rồi xem cải tiến thế nào.

### 6 trụ cột
1. **Operational Excellence** – Vận hành xuất sắc;
2. **Security** – Bảo mật;
3. **Reliability** – Độ tin cậy;
4. **Performance Efficiency** – Hiệu quả hiệu năng;
5. **Cost Optimization** – Tối ưu chi phí;
6. **Sustainability** – Bền vững.

Cần biết **tên** cả sáu (không cần biết chi tiết; tên khá rõ nghĩa, có thể tìm hiểu thêm trên website). Các trụ cột **không phải để cân bằng hay đánh đổi**, mà **cộng hưởng (synergy)**: cải thiện vận hành thường cũng cải thiện chi phí; bền vững hơn thường cũng hiệu quả hiệu năng hơn…

### AWS Well-Architected Tool
Công cụ giúp **review kiến trúc theo 6 trụ cột** và áp dụng best practice:
1. **Chọn workload**;
2. **Trả lời câu hỏi**;
3. **Review câu trả lời** theo 6 trụ cột;
4. **Nhận lời khuyên**: video, tài liệu, báo cáo, kết quả trên **dashboard**.

### Demo
- **Define workload**: tên demo, mô tả "my prod application", **review owner** john@example.com, môi trường **production**, chạy ở hai region (ví dụ một region và **us-west-2**); có thể khai báo region ngoài AWS, account ID… Nhiều thông tin về hạ tầng và kiến trúc.
- **Apply lenses** – bộ câu hỏi áp dụng cho kiến trúc: **Well-Architected Framework lens**; còn có **FTR lens**, **Serverless lens**, **SaaS lens**, và **custom lens**. Giữ đơn giản: chỉ dùng Well-Architected Framework lens.
- **Start reviewing**: nhiều câu hỏi theo trụ cột – ví dụ **11 câu** Operational Excellence, **10 câu** Security, **6 câu** Sustainability (có thể thay đổi).
  - Ví dụ: "How do you determine what your priorities are?" → chọn "evaluate governance requirements, external customer needs, trade-offs"; "How do you structure your organization?"…
  - Trả lời vài câu (cả ở Performance Efficiency) → **Save and continue**.
- Kết quả: **3 high risk**. Vào lens → **Improvement plan**: 3 high risk, 0 medium risk, kèm **khuyến nghị** (evaluate internal customer needs, evaluate threat landscape…). Bấm vào → tới đúng phần của framework hướng dẫn phải làm gì.
- Theo thời gian, định nghĩa **milestone**, xem **improvement plan**… Khi tự tin framework phù hợp → ứng dụng **sẵn sàng production**, workload **tuân thủ và well-architected**.

---

## 2. Phân tích & tóm tắt kiến thức

### 6 trụ cột (học thuộc tên)

| # | Trụ cột | Câu hỏi cốt lõi | Dịch vụ tiêu biểu |
|---|---|---|---|
| 1 | **Operational Excellence** | Vận hành, giám sát, cải tiến liên tục? | CloudFormation, CloudWatch, X-Ray, Config, SSM |
| 2 | **Security** | Bảo vệ dữ liệu, hệ thống, tài sản? | IAM, KMS, GuardDuty, WAF, Shield, CloudTrail |
| 3 | **Reliability** | Phục hồi sau lỗi, đáp ứng nhu cầu? | Multi-AZ, ASG, Route 53, Backup, Service Quotas |
| 4 | **Performance Efficiency** | Dùng tài nguyên hiệu quả khi nhu cầu thay đổi? | Auto Scaling, CloudFront, ElastiCache, Lambda |
| 5 | **Cost Optimization** | Tránh chi phí không cần thiết? | Cost Explorer, Budgets, Savings Plans, Spot |
| 6 | **Sustainability** | Giảm tác động môi trường? | Serverless, Graviton, rightsizing |

**Mẹo nhớ:** "**O**h **S**o **R**eliable **P**erformance **C**osts **S**ustainably" → O-S-R-P-C-S.

### Nguyên tắc thiết kế chung
```text
1. Ngừng đoán capacity       → Auto Scaling
2. Test ở quy mô production  → dựng, test, tắt
3. Tự động hóa               → IaC (CloudFormation)
4. Kiến trúc tiến hóa         → EC2+ELB → serverless
5. Data-driven               → quyết định bằng số liệu
6. Game days                 → mô phỏng sự kiện tải cao/sự cố
```

### Well-Architected Tool
```text
Define workload → Apply lens (WA Framework / Serverless / SaaS / custom)
   → Trả lời câu hỏi theo 6 trụ cột → High/Medium risks
   → Improvement plan (link tới best practice) → Milestones
```

### 💡 Mẹo thi SAA
- Đề có thể hỏi **trụ cột nào** liên quan tới một mô tả: "khả năng phục hồi sau lỗi" → **Reliability**; "chọn đúng loại tài nguyên khi nhu cầu đổi" → **Performance Efficiency**.
- **"Review kiến trúc theo best practice AWS"** → **Well-Architected Tool**.

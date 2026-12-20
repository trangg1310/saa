# Bài 202 – Amazon ECS: Auto Scaling

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về **ECS Service Auto Scaling**. Ta đã thấy có thể **tăng số ECS task thủ công**, nhưng cũng có thể **tự động tăng/giảm** số task. Để làm vậy, dùng dịch vụ **AWS Application Auto Scaling**.

### Ba metric để scale
- **CPU Utilization** của ECS Service;
- **Memory Utilization** (RAM) của ECS Service;
- **ALB Request Count Per Target** – metric đến từ ALB.
Chỉ cần nhớ ba metric này.

### Các kiểu scaling
- **Target Tracking**: theo dõi một giá trị mục tiêu cho một trong ba metric trên;
- **Step Scaling**;
- **Scheduled Scaling**: scale trước theo thay đổi **dự đoán được**.

### Scale task ≠ scale EC2
Nhớ rằng **scale service ở cấp task không bằng scale cluster EC2** nếu dùng **EC2 launch type**. Vì vậy, khi không có EC2 ở phía sau, dùng **Fargate** khiến việc **service auto scaling dễ hơn nhiều**, vì mọi thứ đều serverless. Đó là lý do tôi là fan của Fargate, và đề thi cũng đẩy bạn dùng Fargate rất nhiều.

### Với EC2 launch type: scale EC2 phía sau thế nào?
Có hai cách:
1. **Auto Scaling Group Scaling**: scale ASG, ví dụ theo **CPU Utilization**; thêm EC2 khi CPU tăng vọt.
2. **ECS Cluster Capacity Provider** – tính năng mới hơn và nâng cao hơn, đã thấy trong bài thực hành. Capacity Provider **rất thông minh**: ngay khi **thiếu capacity để chạy task mới**, nó **tự động scale ASG**. Capacity Provider được **ghép với một ASG**; khi thiếu RAM hoặc CPU, EC2 được tạo ra.

→ Cách thứ hai thông minh hơn. Nếu phải chọn giữa ASG Scaling và ECS Cluster Capacity Provider cho EC2 launch type, **hãy dùng ECS Cluster Capacity Provider**.

### Ví dụ
Service A có 2 task, có CPU usage, được scale bởi **Application Auto Scaling**. Có thêm người dùng, CPU tăng mạnh → **CloudWatch Metric** (CPU usage ở cấp ECS service) kích hoạt **CloudWatch Alarm** → kích hoạt hoạt động scaling của service → **desired capacity** của ECS service tăng → **task mới** được tạo. Và tùy chọn, nếu service chạy trên **EC2 launch type**, **ECS Capacity Provider** giúp scale cluster EC2 phía sau.

---

## 2. Phân tích & tóm tắt kiến thức

### Hai tầng scaling

| Tầng | Cơ chế | Áp dụng |
|---|---|---|
| **Task** (service) | **Application Auto Scaling** | Fargate & EC2 |
| **Hạ tầng EC2** | **Capacity Provider** (khuyến nghị) hoặc ASG scaling | Chỉ **EC2 launch type** |

### Metric & kiểu scaling cho ECS Service

**3 metric** (dùng được với Target Tracking hoặc Step Scaling):
- `ECSServiceAverageCPUUtilization`
- `ECSServiceAverageMemoryUtilization`
- `ALBRequestCountPerTarget`

**3 kiểu scaling:**
| Kiểu | Khi nào |
|---|---|
| **Target Tracking** | Giữ một metric quanh giá trị mục tiêu (vd CPU 60%) |
| **Step Scaling** | Thêm/bớt task theo từng bậc khi CloudWatch Alarm vượt ngưỡng |
| **Scheduled Scaling** | Thay đổi **dự đoán được** theo lịch |

### Luồng scale
```text
CPU tăng → CloudWatch Metric (cấp service) → CloudWatch Alarm
        → Application Auto Scaling → Desired count ↑ → Task mới
        → (EC2 launch type) thiếu CPU/RAM → Capacity Provider → ASG thêm EC2
```

### 💡 Mẹo thi SAA
- **EC2 launch type** cần scale cả EC2 → chọn **ECS Cluster Capacity Provider**, không phải ASG scaling theo CPU.
- **Fargate** chỉ cần scale task → đơn giản nhất.
- ECS cũng có thể scale theo **độ dài SQS queue** (bài 203) qua custom metric / step scaling.

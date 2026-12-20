# Bài 083 – Tổng quan Auto Scaling Group (ASG)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Khi triển khai website/ứng dụng, **tải có thể thay đổi** theo thời gian vì số người dùng tăng. Trên AWS, ta có thể **tạo và xóa server rất nhanh** bằng API tạo EC2 instance. Muốn **tự động hóa** việc này → tạo **Auto Scaling Group (ASG)**.

### Mục tiêu của ASG
- **Scale out**: **thêm** EC2 instance khi **tải tăng** (cần nhớ thuật ngữ).
- **Scale in**: **bớt** EC2 instance khi **tải giảm**.
- → Kích thước ASG **thay đổi theo thời gian**.
- Đảm bảo luôn có **số instance tối thiểu và tối đa** đang chạy.
- **Siêu năng lực 1**: kết hợp với **load balancer** → mọi EC2 trong ASG **tự động đăng ký** vào load balancer.
- **Siêu năng lực 2**: instance bị coi là **unhealthy** → bị **terminate** và **tạo instance mới** thay thế.
- **ASG miễn phí** – chỉ trả tiền cho tài nguyên bên dưới (EC2…).

### Kích thước ASG
- **Minimum capacity**: số instance tối thiểu, ví dụ **2**.
- **Desired capacity**: số instance mong muốn, ví dụ **4**.
- **Maximum capacity**: số instance tối đa, ví dụ **7**.
- Nếu tăng desired capacity (vẫn ≤ max) → **scale out** – ASG lớn dần.

### ASG + Load Balancer
- 4 instance trong ASG → ELB phân phối traffic tới cả 4 ngay → user truy cập website được cân bằng tải.
- ELB **health check** EC2, và kết quả health check có thể **chuyển cho ASG** → ASG **terminate** instance mà LB coi là unhealthy – rất tiện.
- Khi scale out, ELB gửi traffic tới instance mới và trải đều tải.
- → **ASG + LB là kết hợp tuyệt vời**.

### Thuộc tính khi tạo ASG
Cần tạo một **Launch Template** (trước đây có **Launch Configuration** nhưng đã **deprecated**, ý tưởng tương tự). Launch template chứa thông tin cách khởi chạy EC2 trong ASG:
- **AMI** + **Instance type**,
- **EC2 User Data**,
- **EBS volumes**,
- **Security groups**,
- **SSH key pair**,
- **IAM role** cho EC2,
- Thông tin **network & subnet**,
- Thông tin **load balancer**…

Rất giống các tham số khi tạo EC2 instance. Ngoài ra ASG cần **min size, max size, initial capacity** và **scaling policies**.

### CloudWatch Alarms & Scaling
(Chưa học CloudWatch, nhưng giới thiệu sơ qua.) Có thể **scale in/out ASG dựa trên CloudWatch alarm**.
- Ví dụ ASG có 3 EC2, alarm được kích hoạt → hoạt động **scale out**.
- Alarm dựa trên một **metric** – ví dụ **CPU trung bình** hoặc bất kỳ **custom metric** nào.
- Nếu CPU trung bình của toàn ASG quá cao → cần thêm EC2 → alarm kích hoạt **scaling activity**. Vì có alarm nên việc scaling diễn ra **tự động** – đó là lý do gọi là *Auto* Scaling Group.
- Dựa trên alarm: tạo **scale-out policy** (tăng số instance) hoặc **scale-in policy** (giảm số instance).

---

## 2. Tóm tắt kiến thức

```
Min (2) ≤ Desired (4) ≤ Max (7)
Scale OUT = thêm instance · Scale IN = bớt instance
```

| Thành phần | Vai trò |
|---|---|
| **Launch Template** | AMI, instance type, user data, EBS, SG, key pair, IAM role, network, LB |
| **Min / Desired / Max** | Giới hạn kích thước |
| **Scaling policies** | Khi nào scale (dựa trên CloudWatch alarm/metric) |
| **ELB integration** | Tự đăng ký instance, dùng health check của ELB |
| **Health check** | Instance unhealthy → terminate & thay thế |

### Mẹo thi SAA
- ASG **miễn phí**, chỉ trả EC2.
- **Launch Configuration đã deprecated** → dùng **Launch Template**.
- ASG + ELB health check → tự thay thế instance lỗi (tự phục hồi – self-healing).
- ASG trải qua **nhiều AZ** → high availability.

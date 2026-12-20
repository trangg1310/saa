# Bài 205 – Amazon ECR (Elastic Container Registry)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giới thiệu ngắn về **Amazon ECR**. **ECR** là **Elastic Container Registry**, dùng để **lưu trữ và quản lý Docker image trên AWS**.

Tới giờ ta dùng repository online như **Docker Hub**, nhưng cũng có thể lưu image của riêng mình trên Amazon ECR. ECR có hai lựa chọn:
- Lưu image **private** – chỉ cho account (hoặc các account) của bạn;
- Dùng repository **public** và publish lên **Amazon ECR Public Gallery**.

ECR **tích hợp hoàn toàn với Amazon ECS**, và phía sau, image được **lưu trên Amazon S3**.

Ví dụ: repository ECR chứa nhiều Docker image, và một EC2 instance trong ECS cluster muốn **pull** các image này. Để làm vậy, ta **gán IAM role cho EC2 instance**, role này cho phép instance pull Docker image. Dĩ nhiên **mọi truy cập ECR đều được bảo vệ bởi IAM** – nếu gặp lỗi quyền trên ECR, hãy xem lại policy. Sau khi pull về, container được khởi chạy trên EC2 instance. Đó là cách ECS và ECR làm việc cùng nhau.

Amazon ECR còn tuyệt vì ngoài vai trò repository, nó hỗ trợ:
- **Quét lỗ hổng image (image vulnerability scanning)**;
- **Versioning**;
- **Image tag**;
- **Image lifecycle** (vòng đời image).

Tóm lại, hễ thấy **"lưu Docker image"** → nghĩ **ECR**, vậy là đủ cho kỳ thi.

---

## 2. Phân tích & tóm tắt kiến thức

### ECR tổng quan

| Đặc điểm | Chi tiết |
|---|---|
| Loại repo | **Private** (theo account) & **Public** (ECR Public Gallery) |
| Lưu trữ phía sau | **Amazon S3** |
| Bảo mật | **IAM** (lỗi pull → kiểm tra policy/role) |
| Tính năng | **Vulnerability scanning**, versioning, **tags**, **lifecycle policy** |
| Tích hợp | ECS, EKS, Fargate, Lambda (container image) |

### Pull image từ ECR
```bash
aws ecr get-login-password --region us-east-1 \
 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com
docker pull <account-id>.dkr.ecr.us-east-1.amazonaws.com/demo:latest
```
- **EC2 launch type** → quyền pull nằm ở **EC2 Instance Profile**.
- **Fargate** → quyền pull nằm ở **Task Execution Role**.

### 💡 Mẹo thi SAA
- **"Lưu trữ Docker image private trên AWS"** → **ECR**.
- **"Quét lỗ hổng container image"** → **ECR image scanning** (nâng cao: tích hợp **Amazon Inspector**).
- **"Tự xóa image cũ để tiết kiệm"** → **ECR lifecycle policy**.
- ECR hỗ trợ **cross-region / cross-account replication**.

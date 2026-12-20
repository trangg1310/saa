# Bài 204 – Thực hành: Dọn dẹp Amazon ECS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Hãy đảm bảo xóa hết mọi thứ trước khi kết thúc.

**1. Dừng service:** đảm bảo **0 task** đang chạy. Nếu chưa, **update service** và đặt **desired tasks = 0**. Rồi **Delete service**, gõ "delete" để xác nhận.

Khi xóa service, thực chất việc này đi qua dịch vụ **CloudFormation**. CloudFormation sẽ từ từ **xóa toàn bộ stack** mà nó đã tạo: không chỉ **ECS service**, mà cả **listener** của load balancer, **load balancer**, **security group** và **target group**. Mất một chút thời gian, phải đợi xóa xong hết.

**2. Xóa cluster:** khi service đã xóa hoàn toàn, bấm **Delete cluster** để xóa DemoCluster. Việc này cũng khởi chạy một tiến trình CloudFormation để xóa hạ tầng của cluster: **capacity provider**, **auto scaling group** đã tạo, **cluster**, và **launch template**.

**3. Task definition:** có thể để nguyên – **không tốn tiền**, chỉ là định nghĩa. Nếu muốn, chọn một task definition → **Actions → Deregister**.

---

## 2. Phân tích & tóm tắt kiến thức

### Thứ tự dọn dẹp
```text
1. Service: desired = 0  →  Delete service
      └─ CloudFormation xóa: ECS service, ALB listener, ALB, Security Group, Target Group
2. Delete cluster
      └─ CloudFormation xóa: Capacity provider, ASG, Cluster, Launch template
3. (Tùy chọn) Deregister task definition – miễn phí nếu để lại
```

### Những thứ tốn tiền cần chắc chắn đã xóa

| Tài nguyên | Tốn tiền? |
|---|---|
| Fargate task đang chạy | ✅ |
| EC2 trong ASG | ✅ |
| Application Load Balancer | ✅ (tính theo giờ + LCU) |
| Public IPv4 của task | ✅ (từ 2024) |
| Task definition | ❌ |

### 💡 Ghi nhớ
- Console ECS dùng **CloudFormation** phía sau để tạo/xóa tài nguyên → nếu xóa kẹt, kiểm tra **stack CloudFormation**.
- Phải xóa **service trước**, rồi mới xóa **cluster**.

# Bài 120 – Dọn dẹp section Route 53

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Dọn dẹp những gì đã làm trong Route 53 để tránh chi phí:

- **Domain đã mua** vẫn nằm trong tài khoản; tốn **$12/năm** nếu gia hạn (hoặc hơn nếu domain đắt hơn).
- **Hosted zone**: nếu không dùng, có thể **xóa** – nhưng phải **xóa hết record** trước. Nếu không xóa, tốn **$0.50/tháng**. Số lượng record bên trong không ảnh hưởng chi phí, để nguyên cũng được.
- Xóa mọi **EC2 instance** ở các Region và **ALB**:
  - **Frankfurt (eu-central-1)**: terminate EC2, xóa **load balancer** và **target group** liên quan.
  - **us-east-1**: terminate EC2.
  - **ap-southeast-1**: terminate EC2.

Sau đó sẽ không còn chi phí phát sinh từ các bài này.

---

## 2. Checklist dọn dẹp

- [ ] (Tùy chọn) Xóa **hosted zone** – xóa record (trừ NS/SOA) trước → tiết kiệm $0.50/tháng
- [ ] (Tùy chọn) Tắt **auto-renew** domain nếu không dùng tiếp
- [ ] Xóa **health checks** (health check cũng **tính phí** hằng tháng)
- [ ] **Terminate** EC2 ở **eu-central-1, us-east-1, ap-southeast-1**
- [ ] Xóa **ALB** `DemoRoute53ALB` + target group `demo-tg-route53`
- [ ] Xóa **security group** thừa (sau khi instance đã terminate)

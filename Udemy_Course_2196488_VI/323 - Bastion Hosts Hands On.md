# Bài 323 – Bastion Host: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

EC2 đã tạo trong public subnet có thể đặt tên **BastionHost**, vì ta SSH được vào nó và từ đó sẽ vào EC2 trong private subnet.

### Tạo key pair
Nếu chưa có key pair: tạo **DemoKeyPair** định dạng **PEM** → lưu file – rất cần để SSH vào EC2 private.

### Tạo EC2 private
**Launch instance**: Amazon Linux 2, t2.micro, key pair **DemoKeyPair**. Network: **DemoVPC**, subnet **PrivateSubnetA**. Tạo security group **PrivateSG** cho phép **SSH**, nhưng **không từ mọi nơi** mà **Custom → security group của bastion** (tên `launch-wizard-1`, không hay, sẽ đổi sau) → cho phép SSH **từ bastion host**. Launch.

EC2 private **không dùng được EC2 Instance Connect** – muốn được thì phải sửa route table + IGW, nhưng như vậy subnet thành public. → Phải **SSH qua bastion host**.

### SSH qua bastion
1. **Connect** vào BastionHost bằng **EC2 Instance Connect** (hoặc SSH từ terminal).
2. Từ bastion: `ssh ec2-user@<private-IP>` – phải chỉ định key pair → chưa có trên bastion → lỗi.
3. Tạo file key trên bastion: `nano DemoKeyPair.pem`, dán nội dung file PEM đã tải. Lần đầu bị **lỗi định dạng** (passphrase hỏi lại) → xóa file, dùng **`vi`** dán lại → đúng định dạng. (Giữ lại trong video để bạn thấy lỗi có thể gặp.)
4. **`chmod 0400 DemoKeyPair.pem`** – nếu không SSH báo key "unprotected".
5. `ssh -i DemoKeyPair.pem ec2-user@<private-IP>` → **vào được EC2 private**!

Từ bastion vào được instance private – rất hay. Nhưng **`ping google.com`** → **không được**: EC2 private **không có Internet outbound**. Sẽ giải quyết ở bài sau.

---

## 2. Phân tích & tóm tắt kiến thức

### Các lệnh
```bash
# Trên bastion host
vi DemoKeyPair.pem                 # dán nội dung key (cẩn thận định dạng/xuống dòng)
chmod 0400 DemoKeyPair.pem
ssh -i DemoKeyPair.pem ec2-user@10.0.16.x
```

### Cách an toàn hơn (thực tế)
```bash
# SSH agent forwarding – không copy private key lên bastion
ssh-add DemoKeyPair.pem
ssh -A ec2-user@<bastion-public-ip>
ssh ec2-user@<private-ip>

# Hoặc ProxyJump
ssh -i DemoKeyPair.pem -J ec2-user@<bastion-ip> ec2-user@<private-ip>
```

### 💡 Ghi nhớ
- Copy private key lên bastion **không phải best practice** – dùng **agent forwarding / ProxyJump** hoặc **SSM Session Manager**.
- EC2 private vẫn **chưa có Internet** → cần **NAT** (bài 324–327).

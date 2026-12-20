# Bài 322 – Bastion Host

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **bastion host**. Người dùng muốn truy cập EC2 nằm trong **private subnet**, nhưng ta ở trên máy tính ngoài **Internet công cộng**. Vì EC2 ở private subnet nên **không có truy cập Internet trực tiếp**.

**Mẹo:** dùng **bastion host** – một EC2 instance đặc biệt vì nằm trong **public subnet**, có security group riêng (**bastion host SG**); EC2 trong private subnet cũng có SG riêng.

Bastion host trong public subnet **truy cập được** EC2 trong private subnet vì tất cả cùng VPC. Để vào EC2 private:
1. **SSH vào bastion host**;
2. Từ bastion host, **SSH tiếp** vào EC2 private (một hoặc nhiều instance).

→ Bastion host là cách **SSH vào EC2 private**, và **phải đặt ở public subnet**.

### Security group – có thể ra đề
- **SG của bastion host**: phải cho phép truy cập **từ Internet**, nhưng **không nên từ mọi nơi** (rủi ro bảo mật) – chỉ cho phép, ví dụ, **CIDR public của công ty**. Giới hạn SG bastion **chặt nhất có thể** để chỉ vài IP chọn lọc truy cập được, vì nếu kẻ tấn công vào được bastion host thì hạ tầng gặp rủi ro.
- **SG của EC2 private**: phải cho phép **SSH port 22** từ **private IP của bastion host** hoặc từ **security group của bastion host** (tương đương) – vì traffic các EC2 này thấy **xuất phát từ bastion host**.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
Admin (IP công ty) ──SSH:22──► Bastion host (public subnet, SG: 22 từ CIDR công ty)
                                     │
                                     └──SSH:22──► EC2 private (SG: 22 từ SG của bastion)
```

### Security group rules

| SG | Inbound |
|---|---|
| **Bastion SG** | TCP 22 từ **CIDR public của công ty** (không `0.0.0.0/0`) |
| **Private EC2 SG** | TCP 22 từ **Bastion SG** (hoặc private IP của bastion) |

### 💡 Mẹo thi SAA
- **"SSH vào instance private"** → **bastion host ở public subnet**.
- Thay thế hiện đại, không mở port 22: **SSM Session Manager** (bài 373) hoặc **EC2 Instance Connect Endpoint**.

# Bài 320 – Internet Gateway & Route Table

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ xem cách đưa **truy cập Internet** vào subnet – hiện tại ta chưa biết public subnet và private subnet là gì, và cả hai **chưa có Internet**.

### Internet Gateway (IGW)
- Cho phép tài nguyên trong VPC (**EC2, Lambda**…) **kết nối Internet**.
- **Scale ngang**, **high availability** và **dự phòng (redundant)** – tài nguyên managed rất tốt.
- Phải **tạo riêng** với VPC.
- **Một VPC chỉ gắn được một IGW**, và ngược lại.
- **IGW một mình không cho truy cập Internet** – **phải sửa route table** để hoạt động.

### Sơ đồ
VPC có hai subnet trong một AZ (bỏ hai subnet kia cho đơn giản). Tạo **IGW** trong VPC – chừng đó **chưa đủ** cho subnet có Internet. Phải **sửa route table**: tạo **EC2 public** trong **public subnet**, sửa route table để EC2 kết nối tới **router**, router tới **IGW**, IGW ra **Internet**.

---

## 2. Phân tích & tóm tắt kiến thức

### Internet Gateway

| Thuộc tính | Giá trị |
|---|---|
| Vai trò | Cổng Internet cho VPC |
| HA / scale | **Managed**, scale ngang, redundant |
| Quan hệ | **1 VPC ↔ 1 IGW** |
| Hoạt động khi | Có **route `0.0.0.0/0 → igw-xxx`** trong route table |

### Public subnet là gì
```text
Public subnet = subnet có route table chứa:  0.0.0.0/0 → Internet Gateway
              (+ instance có public IPv4 / Elastic IP)
Private subnet = KHÔNG có route trực tiếp tới IGW
```

### Luồng
```text
EC2 (public IP) ─► VPC router (route table: 0.0.0.0/0 → IGW) ─► Internet Gateway ─► Internet
```

### 💡 Mẹo thi SAA
- EC2 có public IP mà **không ra được Internet** → kiểm tra: **IGW đã gắn?** **route `0.0.0.0/0 → IGW`?** SG/NACL?

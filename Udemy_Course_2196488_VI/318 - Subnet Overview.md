# Bài 318 – Tổng quan Subnet

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bước tiếp theo: thêm **subnet** vào VPC – một **public subnet** và một **private subnet** trong một AZ; ta sẽ xem điều gì khiến subnet là public hay private.

**Subnet** là **dải con IPv4** trong VPC. Trong dải này, AWS **dành riêng 5 địa chỉ IP**: **4 IP đầu và 1 IP cuối** của mỗi subnet. Các IP này **không dùng được** và **không gán được cho EC2**.

**Ví dụ** CIDR `10.0.0.0/24`:
- `10.0.0.0` – **Network address**;
- `10.0.0.1` – AWS dành cho **VPC router**;
- `10.0.0.2` – AWS dành cho **ánh xạ tới DNS do Amazon cung cấp** (rất quan trọng);
- `10.0.0.3` – chưa dùng, **dành cho tương lai**;
- `10.0.0.255` – **Network broadcast address**. AWS **không hỗ trợ broadcast** trong VPC nên địa chỉ này bị giữ và không dùng được.

### Mẹo thi
Cần **29 IP** cho EC2 trong một subnet:
- **Không** chọn `/27`: có 32 IP, trừ 5 IP dành riêng còn **27** < 29.
- Phải chọn **`/26`**: 64 IP, trừ 5 còn **59** > 29.

---

## 2. Phân tích & tóm tắt kiến thức

### 5 IP dành riêng (ví dụ 10.0.0.0/24)

| IP | Mục đích |
|---|---|
| **10.0.0.0** | Network address |
| **10.0.0.1** | **VPC router** |
| **10.0.0.2** | **Amazon-provided DNS** |
| **10.0.0.3** | Dành cho tương lai |
| **10.0.0.255** | Broadcast (không hỗ trợ) |

### Công thức IP khả dụng
```text
IP khả dụng = 2^(32 − mask) − 5
/28 → 16 − 5 = 11
/27 → 32 − 5 = 27
/26 → 64 − 5 = 59
/24 → 256 − 5 = 251
/20 → 4.096 − 5 = 4.091
```

### 💡 Mẹo thi SAA
- **"Cần N IP cho EC2"** → chọn subnet có **2^(32−mask) − 5 ≥ N**.
- Subnet **gắn với một AZ**; muốn HA → subnet ở nhiều AZ.

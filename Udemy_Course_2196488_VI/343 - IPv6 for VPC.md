# Bài 343 – IPv6 cho VPC

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Ta đã nói nhiều về IPv4; giờ nói về **IPv6**.

### Vì sao IPv6
- **IPv4** được thiết kế cung cấp **4,3 tỷ địa chỉ**. Kỹ sư tạo ra nó không nghĩ sẽ dùng hết, nhưng sắp **cạn kiệt**.
- Cần cơ chế IP mới: **IPv6**, kế nhiệm IPv4, cung cấp **3,4 × 10³⁸** địa chỉ duy nhất.
- **Mọi địa chỉ IPv6 trên AWS đều public và định tuyến được trên Internet**.
- Định dạng: **x:x:x:x:x:x:x:x** (8 nhóm), mỗi x là **hexa**, từ `0000` tới `ffff`. Không cần biết cấu tạo chi tiết, chỉ cần nhìn là nhận ra IPv6. IPv6 có nhiều dạng viết.

### IPv6 trong VPC
- **IPv4 không bao giờ tắt được** cho VPC và subnet.
- Có thể **bật IPv6** (là IP public) để chạy chế độ **dual-stack**: EC2 launch trong VPC có ít nhất **private IPv4 nội bộ** và **public IPv6**, giao tiếp ra Internet bằng **IPv4 hoặc IPv6** qua **Internet Gateway**.
- Ví dụ: EC2 có private IPv4 và IPv6 (mặc định public). Ra Internet qua **IGW** – IGW hỗ trợ **cả IPv4 và IPv6**. EC2 **truy cập công khai được** vì có IPv6 public.

### Tình huống thi – troubleshooting IPv6
**IPv4 không tắt được**. Nếu VPC đã bật IPv6 mà **không launch được EC2** trong subnet:
- **Không phải** vì instance không lấy được IPv6 – không gian IPv6 cực lớn.
- Mà vì **hết IPv4 khả dụng** trong subnet.
- **Giải pháp**: **thêm IPv4 CIDR mới** vào subnet.

Ví dụ: VPC có không gian IPv4 và IPv6. Launch liên tục EC2 (private IPv4 + public IPv6)… tới khi **hết IPv4** → tạo EC2 mới **bị lỗi**, không phải do hết IPv6 mà do hết IPv4 trong subnet/VPC → **thêm CIDR IPv4 mới** vào VPC và subnet → launch tiếp được với dải IPv4 mới.

---

## 2. Phân tích & tóm tắt kiến thức

### IPv4 vs IPv6 trên AWS

| | **IPv4** | **IPv6** |
|---|---|---|
| Số địa chỉ | ~4,3 tỷ | **3,4 × 10³⁸** |
| Trong VPC | **Bắt buộc**, không tắt được | **Tùy chọn** (dual-stack) |
| Public/Private | Private (VPC) + public (tùy) | **Luôn public** (internet-routable) |
| Ra Internet từ private subnet | **NAT Gateway** | **Egress-only IGW** (bài 345) |
| Route "mọi nơi" | `0.0.0.0/0` | **`::/0`** |

### Ví dụ IPv6
```text
2001:db8:3333:4444:5555:6666:7777:8888
2001:db8::            (rút gọn)
::1234:5678
::                    (mọi địa chỉ)
```

### 💡 Mẹo thi SAA
- **"VPC dual-stack, không launch được EC2"** → **hết IPv4** trong subnet → **thêm IPv4 CIDR**.
- IPv6 trên AWS **luôn public** → muốn instance private chỉ ra ngoài bằng IPv6 → **Egress-only Internet Gateway**.

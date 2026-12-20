# Bài 339 – Direct Connect & Direct Connect Gateway

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Direct Connect** (viết tắt **DX** trong đề) – cung cấp **kết nối riêng tư chuyên dụng** từ **mạng từ xa** vào VPC.
- Phải thiết lập **kết nối chuyên dụng** qua **AWS Direct Connect location**.
- Cần **Virtual Private Gateway** ở phía VPC để nối data center on-prem với AWS.
- Trên **cùng một kết nối**, truy cập cả **tài nguyên public** (như **S3**) và **tài nguyên private** (như **EC2**) bằng **public VIF** và **private VIF**.

### Use case
- **Tăng bandwidth/throughput**: làm việc với **dataset lớn** nhanh hơn vì không đi qua Internet; **chi phí thấp hơn** nhờ kết nối riêng.
- **Trải nghiệm mạng ổn định hơn** khi Internet có vấn đề – hữu ích với ứng dụng **dữ liệu real-time**.
- Hỗ trợ **môi trường hybrid**.
- Hỗ trợ **IPv4 và IPv6**.

### Sơ đồ
Region và data center công ty. Thuê một **AWS Direct Connect location** (địa điểm vật lý, có trên website AWS): trong đó có **Direct Connect endpoint** (cage của AWS) và **customer/partner router** (cage của khách hàng/đối tác). Ở data center on-prem có **customer router + firewall**.
- **Private VIF**: truy cập **tài nguyên private** trong VPC → đi qua tất cả các điểm trên tới **Virtual Private Gateway** gắn vào VPC → tới private subnet với EC2. Mọi thứ **riêng tư**, phải thiết lập thủ công, **có thể mất một tháng**, nhưng **không đi qua Internet**.
- **Public VIF**: truy cập **dịch vụ public** của AWS như **Glacier, S3** – cùng đường đi nhưng **không qua VGW**, nối thẳng vào AWS.

### Direct Connect Gateway
Muốn nối tới **một hoặc nhiều VPC ở các region khác nhau** → dùng **Direct Connect Gateway**. Ví dụ hai region, hai VPC với CIDR khác nhau: thiết lập kết nối DX → **private VIF** tới **DX Gateway** → DX Gateway có private VIF tới **VGW ở region 1** và **VGW ở region 2** → nối được nhiều VPC ở nhiều region.

### Loại kết nối
- **Dedicated connection**: từ **1 Gbps** tới các mức cao hơn, tới **400 Gbps**. **Cổng Ethernet vật lý dành riêng** cho khách hàng. Yêu cầu gửi tới **AWS trước**, rồi do **AWS Direct Connect Partner** hoàn tất.
- **Hosted connection**: từ **50 Mbps** tới **25 Gbps**. Yêu cầu qua **AWS Direct Connect Partner**; **thêm/bớt capacity theo nhu cầu**.
- **Lead time thường hơn 1 tháng** để thiết lập kết nối mới. Đề hay hỏi: "muốn chuyển dữ liệu trong một tuần, nhanh" → **không thể là Direct Connect** vì mất hơn một tháng. Xem đề có nói **đã có DX sẵn** chưa và thời gian chuyển dữ liệu < hay > một tháng.

### Mã hóa
- Direct Connect **không mã hóa** – dữ liệu truyền **không được mã hóa**, nhưng **riêng tư** vì là kết nối riêng.
- Muốn mã hóa: dùng **Direct Connect + VPN** để có **kết nối riêng tư mã hóa IPsec** – thêm một lớp bảo mật nhưng phức tạp hơn một chút. Thiết lập VPN **chạy trên** kết nối DX → mọi traffic giữa data center và AWS được mã hóa.

### Khả năng phục hồi (resiliency) – sẽ ra đề
- **High resiliency** cho workload quan trọng: **nhiều Direct Connect** – hai data center, **hai Direct Connect location**, mỗi nơi **một kết nối** → một location sập vẫn còn location dự phòng.
- **Maximum resiliency** (nhấn mạnh chữ **maximum**): **hai Direct Connect location**, mỗi location **hai kết nối độc lập** → **bốn kết nối** qua hai location vào AWS. Đạt được nhờ **kết nối riêng biệt kết thúc trên thiết bị riêng biệt ở nhiều hơn một location**.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
On-prem DC [Customer router/FW] ─── cross-connect ─── DX Location [Customer/Partner cage ↔ AWS cage]
                                                          │
                     ┌────────────────── Private VIF ──────┴─────── Public VIF ──────────┐
                     ▼                                                                    ▼
             VGW ─ VPC (EC2 private)                                     Dịch vụ public (S3, Glacier)
             hoặc DX Gateway ─► VGW region 1, VGW region 2...
```

### Dedicated vs Hosted

| | **Dedicated** | **Hosted** |
|---|---|---|
| Tốc độ | **1, 10, 100, 400 Gbps** | **50 Mbps → 25 Gbps** |
| Cổng | Ethernet vật lý **riêng** | Chia sẻ qua partner |
| Yêu cầu | AWS → partner hoàn tất | Qua **partner** |
| Capacity | Cố định | **Thêm/bớt theo nhu cầu** |
| Lead time | **> 1 tháng** | Thường > 1 tháng |

### Đặc điểm quan trọng

| Thuộc tính | Giá trị |
|---|---|
| Đi qua Internet | ❌ |
| **Mã hóa** | ❌ mặc định → dùng **VPN over DX** (IPsec) hoặc MACsec |
| Nhiều VPC / nhiều region | **Direct Connect Gateway** |
| Lead time | **> 1 tháng** |

### Resiliency

| Mức | Thiết kế |
|---|---|
| **High** | **2 DX location**, mỗi nơi **1 kết nối** |
| **Maximum** | **2 DX location**, mỗi nơi **2 kết nối** trên **thiết bị riêng** (4 kết nối) |
| Backup rẻ | DX chính + **Site-to-Site VPN** dự phòng (bài 340) |

### 💡 Mẹo thi SAA
- **"Kết nối riêng, băng thông cao, ổn định"** → **Direct Connect**.
- **"Cần trong 1 tuần"** → **không** chọn DX (lead time > 1 tháng) → VPN hoặc Snowball.
- **"DX + mã hóa"** → **VPN over Direct Connect**.
- **"Một DX tới nhiều VPC ở nhiều region"** → **Direct Connect Gateway**.
- **"Maximum resiliency"** → **2 location × 2 kết nối**.

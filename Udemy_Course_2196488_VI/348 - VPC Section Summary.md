# Bài 348 – Tóm tắt section VPC

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Section dài và thú vị. Nếu cần ôn, hãy xem lại – có thể sau một tuần xem lại sẽ dễ hiểu hơn. VPC là mạng, nhiều từ viết tắt, nhiều khái niệm mới – cứ từ từ, không sao nếu chưa hiểu hết.

### Tóm tắt
- **CIDR**: dải IP.
- **VPC**: Virtual Private Cloud, hỗ trợ **IPv4 và IPv6**.
- **Subnet**: gắn với **một AZ**, định nghĩa CIDR; có **public** và **private** subnet.
- **Public subnet**: gắn **Internet Gateway** và tạo **route** từ public subnet tới IGW → có Internet IPv4 và IPv6 (nếu bật).
- **Route table**: sửa để có route tới **IGW, VPC peering, VPC endpoint**… – then chốt để traffic lưu thông trong VPC.
- **Bastion host**: EC2 public để SSH vào, từ đó SSH tới EC2 trong private subnet.
- **NAT instance**: EC2 ở public subnet cho EC2 private có Internet. **Cũ, đang bị khai tử**; phải **tắt source/destination check** và **sửa security group**.
- **NAT Gateway**: tốt hơn nhiều, **AWS quản lý**, cung cấp truy cập Internet **có khả năng scale** cho EC2 private khi đích là **IPv4**.
- **NACL**: rule tường lửa **inbound và outbound** ở **cấp subnet**; nhớ **ephemeral port**. NACL **stateless** – inbound và outbound luôn được đánh giá.
- **Security Group**: **stateful** – inbound được phép thì outbound tự động được phép và ngược lại; áp dụng ở **cấp EC2 instance**.
- **VPC Peering**: nối hai VPC, chỉ khi **CIDR không overlap**; **không bắc cầu** – nối ba VPC thì cần **ba peering**.
- **VPC Endpoints**: truy cập **private** tới dịch vụ AWS như **S3, DynamoDB, CloudFormation, SSM**… trong VPC. **Gateway endpoint** cho **S3 và DynamoDB**, còn lại là **interface endpoint**.
- **VPC Flow Logs**: log metadata về các gói tin trong VPC, có thông tin **ACCEPT/REJECT**. Tạo ở cấp **VPC, subnet, ENI**; gửi tới **S3** rồi phân tích bằng **Athena**, hoặc **CloudWatch Logs** rồi phân tích bằng **CloudWatch Logs Insights**.
- **Kết nối VPC với data center** – hai cách:
  1. **Site-to-Site VPN**: VPN qua **Internet công cộng**; tạo **Virtual Private Gateway** trên AWS và **Customer Gateway** ở data center rồi thiết lập kết nối. Nhiều kết nối VPN trên **cùng VGW** → **VPN CloudHub** – mô hình hub-and-spoke nối các site.
  2. **Direct Connect**: kết nối **hoàn toàn riêng tư**, không qua Internet, nhưng **mất thời gian thiết lập**; phải nối data center tới **Direct Connect location**. Phức tạp hơn nhưng **an toàn và ổn định** hơn.
- **Direct Connect Gateway**: thiết lập DX tới **nhiều VPC ở nhiều region**.
- **PrivateLink / VPC Endpoint Services**: kết nối **riêng tư** tới **dịch vụ do bạn tạo** trong VPC của bạn từ **VPC của khách hàng**. Không cần **VPC peering, Internet công cộng, NAT Gateway hay route table**. Dùng chủ yếu với **Network Load Balancer** và **ENI** → expose dịch vụ trong VPC cho **hàng trăm/hàng nghìn VPC khách hàng** mà **không lộ mạng** của bạn.
- **ClassicLink**: nối EC2-Classic vào VPC – sắp bị khai tử.
- **Transit Gateway**: peering **bắc cầu** cho VPC, VPN và Direct Connect – mọi thứ có thể đi qua nó.
- **Traffic Mirroring**: **sao chép traffic** mạng từ ENI tới nơi khác để phân tích.
- **IPv6** trong VPC: cách bật, và **Egress-only Internet Gateway** – giống NAT Gateway nhưng cho traffic **IPv6** ra Internet.

Nếu những điều này chưa gợi nhớ gì, hãy xem lại section.

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng tổng hợp toàn section VPC

| Thành phần | Một dòng ghi nhớ |
|---|---|
| **CIDR** | Dải IP; số IP = 2^(32−n) |
| **VPC** | /28 → /16, chỉ dải private, 5 CIDR/VPC |
| **Subnet** | 1 AZ, **−5 IP** dành riêng |
| **IGW** | Internet hai chiều; cần route `0.0.0.0/0` |
| **Route table** | Quyết định public/private |
| **Bastion** | SSH vào private qua public |
| **NAT instance** | Cũ; **tắt source/dest check**; tự quản SG |
| **NAT Gateway** | Managed, IPv4 outbound; **mỗi AZ một cái** (hoặc Regional NAT GW) |
| **NACL** | Subnet, **stateless**, allow+deny, **ephemeral ports** |
| **Security Group** | Instance, **stateful**, chỉ allow |
| **VPC Peering** | 1–1, **không transitive**, CIDR không trùng |
| **VPC Endpoint** | **Gateway** (S3, DynamoDB, free) / **Interface** (PrivateLink, ENI, $) |
| **Flow Logs** | Metadata ACCEPT/REJECT → S3/Athena, CW Logs |
| **Site-to-Site VPN** | VGW + CGW, qua Internet, mã hóa; **route propagation** |
| **VPN CloudHub** | Nhiều site qua 1 VGW |
| **Direct Connect** | Riêng, ổn định, **> 1 tháng**, không mã hóa (VPN over DX) |
| **DX Gateway** | 1 DX → nhiều VPC nhiều region |
| **PrivateLink (Endpoint Service)** | Expose dịch vụ cho VPC khác qua **NLB + ENI**, không peering |
| **Transit Gateway** | Hub transitive, multicast, ECMP VPN |
| **Traffic Mirroring** | Copy gói tin để phân tích |
| **IPv6** | Luôn public; không tắt được IPv4 |
| **Egress-only IGW** | "NAT cho IPv6" |

### Quyết định kết nối nhanh
```text
2 VPC              → VPC Peering
Nhiều VPC + on-prem → Transit Gateway
VPC → dịch vụ AWS  → VPC Endpoint (S3/DynamoDB: Gateway)
Cung cấp dịch vụ cho VPC khác (không peering) → PrivateLink (NLB)
On-prem nhanh, rẻ  → Site-to-Site VPN
On-prem ổn định, băng thông cao → Direct Connect (+ VPN backup / VPN over DX để mã hóa)
```

> 📝 Ghi chú: **EC2-Classic** và **ClassicLink** đã bị AWS **ngừng hoàn toàn (2022–2023)** – không còn trong đề thi mới.

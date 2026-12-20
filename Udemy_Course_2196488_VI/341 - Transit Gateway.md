# Bài 341 – AWS Transit Gateway

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Topology mạng trên AWS có thể **rất phức tạp**: nhiều VPC peering với nhau, thêm VPN, Direct Connect, Direct Connect Gateway nối nhiều VPC…

AWS tạo ra **Transit Gateway** để giải quyết: **peering bắc cầu (transitive)** giữa **hàng nghìn VPC**, **data center on-prem**, **Site-to-Site VPN**, **Direct Connect** theo mô hình **hub-and-spoke (hình sao)**.

### Sơ đồ
Transit Gateway ở trung tâm, nối nhiều VPC:
- **Không cần peering** các VPC với nhau – chúng kết nối **bắc cầu qua Transit Gateway** → mọi VPC nói chuyện được với nhau.
- Nối **Direct Connect Gateway** vào Transit Gateway → DX tới thẳng nhiều VPC.
- Nối **Customer Gateway + VPN connection** vào Transit Gateway → truy cập mọi VPC thuộc Transit Gateway.

### Đặc điểm
- Là **tài nguyên theo region**, có thể **cross-region**.
- **Chia sẻ cross-account** bằng **Resource Access Manager (RAM)**.
- **Peering Transit Gateway giữa các region**.
- **Route table** của Transit Gateway quy định **VPC nào nói chuyện với VPC nào**, kết nối nào truy cập kết nối nào → **kiểm soát toàn bộ định tuyến** để bảo mật mạng.
- Hoạt động với **Direct Connect Gateway** và **VPN connection**.
- Là **dịch vụ duy nhất trên AWS hỗ trợ IP Multicast** – thấy **IP multicast** trong đề → **Transit Gateway**.

### Tăng bandwidth Site-to-Site VPN bằng ECMP
Khá kỹ thuật nhưng có thể ra đề. **ECMP = Equal-Cost Multi-Path routing** – chiến lược định tuyến cho phép chuyển gói tin qua **nhiều đường tốt nhất**. Use case: tạo **nhiều kết nối Site-to-Site VPN** để **tăng bandwidth** kết nối tới AWS.

- Ví dụ: Transit Gateway có 4 VPC, data center nối qua Site-to-Site VPN.
- Mỗi kết nối Site-to-Site VPN có **hai tunnel**. Nối VPN **thẳng vào VPC** thì chỉ dùng như **một kết nối**; nối vào **Transit Gateway** thì **dùng được cả hai tunnel cùng lúc**.
- Thêm **kết nối Site-to-Site VPN thứ hai** vào Transit Gateway → **bốn tunnel** → **tăng throughput** – điều không làm được khi nối data center thẳng vào một VPC.

**So sánh:**
- **VPN → Virtual Private Gateway**: một kết nối vào **một VPC**, throughput tối đa **1,25 Gbps** (một tunnel dùng tại một thời điểm).
- **VPN → Transit Gateway**: một Site-to-Site VPN vào **nhiều VPC** (bắc cầu), và một kết nối cho **2,5 Gbps** nhờ ECMP (dùng cả hai tunnel). Thêm kết nối VPN (2, 3…) → **gấp đôi, gấp ba** throughput nhờ ECMP.
- Lưu ý: trả tiền **mỗi GB dữ liệu qua Transit Gateway** – chi phí cho tối ưu hiệu năng này.

### Chia sẻ Direct Connect giữa nhiều account
Thiết lập kết nối DX giữa data center và **DX location** → tạo **Transit Gateway** nối VPC ở **hai account khác nhau** → nối DX location vào **Direct Connect Gateway**, nối DX Gateway vào **Transit Gateway** → **chia sẻ một kết nối DX cho nhiều account và nhiều VPC**.

---

## 2. Phân tích & tóm tắt kiến thức

### Transit Gateway trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Mô hình | **Hub-and-spoke**, **transitive** |
| Kết nối | **Hàng nghìn VPC**, **VPN**, **DX Gateway**, TGW peering (cross-region) |
| Phạm vi | **Regional**; peering **cross-region**; chia sẻ **cross-account** qua **RAM** |
| Kiểm soát | **TGW route tables** |
| Đặc biệt | **Duy nhất hỗ trợ IP Multicast** |
| VPN | **ECMP** → cộng dồn bandwidth nhiều tunnel/kết nối |
| Giá | Theo attachment-giờ + **GB xử lý** |

### VPN qua VGW vs qua TGW

| | **VPN → VGW** | **VPN → Transit Gateway** |
|---|---|---|
| Phạm vi | **1 VPC** | **Nhiều VPC** |
| Throughput / kết nối | **1,25 Gbps** | **2,5 Gbps** (ECMP 2 tunnel) |
| Thêm kết nối | Không cộng dồn | **Cộng dồn** (×2, ×3…) |

### Peering vs Transit Gateway

| | **VPC Peering** | **Transit Gateway** |
|---|---|---|
| Transitive | ❌ | ✅ |
| Quy mô | Ít VPC (full mesh N²) | Hàng nghìn VPC |
| VPN / DX | ❌ | ✅ |
| Chi phí xử lý | Chỉ data transfer | + **$/GB** qua TGW |

### Sơ đồ chia sẻ DX
```text
On-prem ═ DX ═ DX Location ─ DX Gateway ─ Transit Gateway ─┬─ VPC (Account A)
                                                          └─ VPC (Account B)
```

### 💡 Mẹo thi SAA
- **"Kết nối hàng trăm VPC + on-prem, transitive, đơn giản"** → **Transit Gateway**.
- **"IP multicast"** → **Transit Gateway**.
- **"Tăng bandwidth Site-to-Site VPN"** → **Transit Gateway + ECMP + nhiều VPN connection**.
- **"Chia sẻ một Direct Connect cho nhiều account"** → **DX Gateway + Transit Gateway** (chia sẻ qua RAM).

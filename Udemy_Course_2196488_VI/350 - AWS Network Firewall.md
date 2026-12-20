# Bài 350 – AWS Network Firewall

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tóm tắt các cách bảo vệ mạng trên AWS đã biết:
- **Network ACL**;
- **Security Group** của VPC;
- **AWS WAF** – chống request HTTP độc hại tới một số dịch vụ;
- **AWS Shield** và **Shield Advanced** – chống DDoS;
- **AWS Firewall Manager** – quản lý rule WAF, Shield… trên nhiều account.

Nhưng nếu muốn **bảo vệ toàn bộ VPC** một cách tinh vi? → **AWS Network Firewall**.

### Đặc điểm
- Bảo vệ **toàn bộ VPC** bằng tường lửa bao quanh nó.
- Bảo vệ từ **Layer 3 tới Layer 7** → kiểm tra **mọi loại traffic theo mọi hướng**:
  - **VPC ↔ VPC** (peering);
  - **outbound ra Internet**, **inbound từ Internet**;
  - **tới/từ Direct Connect** và **Site-to-Site VPN**.
- Bên trong, Network Firewall **dùng AWS Gateway Load Balancer**, nhưng thay vì ta tự dựng thiết bị bên thứ ba để kiểm tra traffic, **AWS quản lý bằng thiết bị của chính họ**.
- Rule có thể **quản lý tập trung** trên nhiều account và nhiều VPC bằng **AWS Firewall Manager**.

### Kiểm soát chi tiết
- Hỗ trợ **hàng nghìn rule** ở cấp VPC.
- Lọc theo **IP và port** – hàng chục nghìn IP.
- Lọc theo **giao thức** – ví dụ **chặn SMB** cho traffic outbound.
- Lọc ở **cấp domain** – ví dụ chỉ cho phép outbound tới domain `mycorp` hoặc kho phần mềm bên thứ ba được cho phép.
- **Pattern matching** tổng quát bằng **regex**…
- Hành động: **allow**, **drop**, hoặc **alert** với traffic khớp rule.
- **Active flow inspection** → khả năng **ngăn chặn xâm nhập (IPS)** như với Gateway Load Balancer, nhưng **do AWS quản lý**.
- Mọi kết quả khớp rule gửi được tới **S3, CloudWatch Logs, Kinesis Data Firehose** để phân tích.

Nhớ: đây là tường lửa **ở cấp VPC**, làm **lọc traffic** và **kiểm tra luồng (flow inspection)**.

---

## 2. Phân tích & tóm tắt kiến thức

### Các lớp bảo vệ mạng

| Dịch vụ | Phạm vi | Lớp |
|---|---|---|
| **Security Group** | ENI/instance | L3–L4, stateful |
| **NACL** | Subnet | L3–L4, stateless |
| **WAF** | ALB, CloudFront, API GW, AppSync, Cognito | **L7 HTTP** |
| **Shield / Advanced** | Edge, ELB, EIP… | DDoS L3/L4 (+L7 với Advanced) |
| **Network Firewall** | **Toàn VPC** | **L3–L7**, IPS, domain/regex |
| **Firewall Manager** | **Nhiều account** | Quản lý tập trung các cái trên |

### Network Firewall trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Hướng | VPC↔VPC, Internet in/out, DX, VPN |
| Bên dưới | **Gateway Load Balancer** (AWS quản lý thiết bị) |
| Rule | IP/port, protocol, **domain**, **regex**, Suricata |
| Hành động | Allow / Drop / Alert |
| IPS | ✅ active flow inspection |
| Log | S3, CloudWatch Logs, Data Firehose |
| Quản lý đa account | **Firewall Manager** |

### 💡 Mẹo thi SAA
- **"Lọc outbound theo domain / chặn giao thức / IPS cho toàn VPC, managed"** → **AWS Network Firewall**.
- **"Dùng thiết bị bảo mật bên thứ ba"** → **Gateway Load Balancer**.
- **"Lọc request HTTP (SQL injection, XSS)"** → **WAF**.

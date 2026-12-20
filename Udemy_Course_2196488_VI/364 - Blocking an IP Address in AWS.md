# Bài 364 – Chặn một địa chỉ IP trên AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bàn một chút về mạng để hiểu cách **chặn một địa chỉ IP** trên AWS.

### Kiến trúc 1: EC2 trong public subnet
Client muốn truy cập EC2 ở public subnet.
- **Tuyến phòng thủ thứ nhất: Network ACL (NACL)** ở public subnet – **rẻ và đơn giản**, viết rule **deny hoặc allow** rõ ràng để chặn hoặc cho phép client.
- Nếu NACL mặc định (cho qua hết) → **tuyến thứ hai: Security Group**. **Không có deny rule**, chỉ có **allow** → nếu biết trước IP của client, chỉ cho **đúng các client đó** tới EC2.
- Nếu traffic tới được EC2 → có thể **chạy phần mềm firewall trên EC2** kiểm tra mọi gói tin. Kiểm soát nhiều hơn (giải pháp tùy biến, không phụ thuộc AWS), nhưng **tốn CPU** của instance, có thể làm chậm nó.

### Kiến trúc 2: NACL + ALB + EC2
- Client kết nối thẳng tới **ALB** ở **public subnet**, ALB chuyển traffic tới EC2 → EC2 nằm được ở **private subnet** – tốt hơn cho bảo mật.
- EC2 có private IP; **SG của EC2 chỉ cho phép kết nối từ ALB** (đã học).
- ALB thực hiện **kết thúc kết nối (connection termination)**: client kết nối ALB, ALB kết nối EC2 → quản lý bảo mật được **ở cấp ALB** bằng **security group** hoặc tính năng bổ sung của ALB.
- Vẫn dùng **NACL** làm allow/deny ở cấp public subnet.
- Tương tự với **NLB** có security group nối tới EC2 – **giống nhau cho ALB và NLB** về bảo mật.

### WAF trên ALB
- Ghép ALB với **AWS WAF** → ví dụ **lọc địa chỉ IP** ngay trong WAF.
- Có chi phí vì có firewall ở cấp ALB, nhưng WAF còn **nhiều tính năng hơn** lọc IP → nhiều kiểm soát và phòng thủ khi expose ALB trực tiếp.

### CloudFront đứng trước
- CloudFront trước **ALB public**: CloudFront gửi traffic từ các edge location, dùng **IP public của edge**, vào ALB.
- Lúc này **NACL không giúp lọc IP client** – vì **client không chạm tới AWS (VPC)**, **CloudFront** mới chạm.
- → Phải thiết lập bảo mật ở **SG của ALB**: chỉ cho phép **các IP public của CloudFront** vào hạ tầng.
- Client từ một **quốc gia** cụ thể tấn công → dùng **Geo Restriction** của CloudFront chặn quốc gia đó.
- Tuyến khác: **WAF ở cấp CloudFront** – ví dụ **lọc địa chỉ IP**.

Nếu khó hiểu các rule, hãy **vẽ đường đi của traffic mạng** – sẽ thấy hợp lý vì sao áp rule ở từng cấp.

---

## 2. Phân tích & tóm tắt kiến thức

### Chặn IP theo kiến trúc

| Kiến trúc | Chặn IP bằng |
|---|---|
| Client → **EC2 public** | **NACL deny** (tốt nhất) / SG (chỉ allow) / firewall trên EC2 |
| Client → **ALB/NLB** → EC2 private | **NACL** subnet của LB, **SG của LB**, **WAF trên ALB** |
| Client → **CloudFront** → ALB | **WAF trên CloudFront** (IP set), **Geo Restriction**; NACL **vô dụng**; SG ALB chỉ cho **IP CloudFront** |

### Sơ đồ
```text
1) Client ─► [NACL] ─► [SG] ─► EC2 (firewall app)
2) Client ─► [NACL] ─► ALB [SG][+WAF] ─► [SG: chỉ từ ALB] EC2 private
3) Client ─► CloudFront [WAF][Geo Restriction] ─► ALB [SG: chỉ prefix list CloudFront] ─► EC2
                 └ client IP không tới VPC → NACL không thấy IP client
```

### NACL vs SG khi chặn IP

| | **NACL** | **Security Group** |
|---|---|---|
| **Deny rule** | ✅ | ❌ |
| Chặn 1 IP cụ thể | ✅ | ❌ (chỉ allow danh sách) |

### 💡 Mẹo thi SAA
- **"Chặn một IP tấn công EC2/ALB trong VPC"** → **NACL deny** (hoặc WAF trên ALB).
- **"Có CloudFront phía trước, chặn IP"** → **WAF trên CloudFront** – **không phải NACL**.
- **"Chặn cả một quốc gia"** → **CloudFront Geo Restriction** (hoặc WAF geo match).

> 📝 Ghi chú: Hiện có **AWS-managed prefix list `com.amazonaws.global.cloudfront.origin-facing`** để SG của ALB chỉ cho phép IP của CloudFront, và **CloudFront VPC Origins** cho phép ALB nằm hẳn trong private subnet.

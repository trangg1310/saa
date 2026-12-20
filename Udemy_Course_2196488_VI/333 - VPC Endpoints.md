# Bài 333 – VPC Endpoints

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **VPC Endpoints**. Các dịch vụ AWS như **DynamoDB** truy cập được **công khai**: hạ tầng của bạn đi qua **NAT Gateway** rồi **Internet Gateway** (hoặc trực tiếp qua IGW) để tới DynamoDB – **mọi traffic đi qua Internet công cộng**. Các dịch vụ khác như **CloudWatch**, **S3** cũng vậy. Ta muốn truy cập chúng **riêng tư (private)**, không qua Internet.

→ Dùng **VPC endpoint**: instance **không phải đi qua Internet**, đi thẳng qua **mạng private của AWS** tới dịch vụ.

### Ví dụ
Kiến trúc quen thuộc: public subnet có NAT Gateway và EC2, private subnet, IGW. Truy cập **Amazon SNS**:
- EC2 private → **NAT Gateway** → **IGW** → SNS công khai; EC2 public → IGW → SNS.
- Hoạt động, nhưng **tốn nhiều tiền** (NAT Gateway có phí; IGW không phí) và nhiều bước, **không hiệu quả**.
- Thay vào đó: **VPC endpoint** triển khai **trong VPC**; EC2 private đi qua endpoint thẳng tới SNS – **traffic không rời AWS**.

### Đặc điểm
- Mọi dịch vụ AWS đều public, có URL public. VPC endpoint được hỗ trợ bởi **AWS PrivateLink** → truy cập dịch vụ **riêng tư**.
- Endpoint **dự phòng** và **scale ngang**.
- **Bỏ nhu cầu dùng IGW hay NAT Gateway** để truy cập dịch vụ AWS → **đơn giản hóa** hạ tầng mạng rất nhiều.
- Có sự cố → kiểm tra **cài đặt DNS resolution** của VPC và **route table**.

### Hai loại VPC endpoint

**1. Interface Endpoint (PrivateLink):**
- **Provision một ENI** – private IP trong VPC – làm **điểm vào** dịch vụ AWS.
- Vì có ENI nên **phải gắn security group**.
- Hỗ trợ **hầu hết (nếu không phải tất cả) dịch vụ AWS**.
- **Có phí**: theo **giờ** và theo **GB dữ liệu xử lý**.

**2. Gateway Endpoint:**
- Provision một **gateway**, dùng làm **target trong route table**.
- **Không dùng IP**, **không dùng security group** – chỉ là target trong route table.
- **Chỉ có hai target: Amazon S3 và DynamoDB**.
- **Miễn phí**, **tự scale** – vì chỉ là route.

### Gateway hay Interface cho S3/DynamoDB?
Có hai cách truy cập S3: **Gateway** hoặc **Interface** endpoint.
- Trong đề, **Gateway thường là đáp án được ưu tiên**: chỉ sửa route table, **miễn phí**, scale tốt hơn; Interface có phí.
- Interface **có thể tốt hơn** khi cần truy cập **từ on-premises** (qua **Site-to-Site VPN** hay **Direct Connect**), hoặc **từ VPC khác** – đây là use case nâng cao.

---

## 2. Phân tích & tóm tắt kiến thức

### Gateway vs Interface Endpoint (học thuộc)

| | **Gateway Endpoint** | **Interface Endpoint (PrivateLink)** |
|---|---|---|
| Dịch vụ | **Chỉ S3 và DynamoDB** | **Hầu hết dịch vụ** (SNS, SQS, KMS, SSM, CloudWatch, S3…) |
| Cơ chế | **Target trong route table** | **ENI** (private IP) trong subnet |
| Security Group | ❌ | ✅ **bắt buộc** |
| DNS | – | Private DNS (cần bật DNS hostnames/resolution) |
| Giá | **Miễn phí** | **$/giờ + $/GB** |
| Truy cập từ on-prem / VPC khác | ❌ | ✅ |

### Sơ đồ
```text
Không endpoint:  EC2 private ─► NAT GW ($) ─► IGW ─► Internet ─► S3/SNS
Gateway EP:      EC2 private ─► route (pl-xxx → vpce-gw) ─► S3 / DynamoDB  (free)
Interface EP:    EC2 private ─► ENI (vpce, SG) ─► SNS / SQS / ... (PrivateLink)
On-prem ─DX/VPN─► Interface EP ─► S3   (gateway EP không hỗ trợ)
```

### 💡 Mẹo thi SAA
- **"EC2 private truy cập S3/DynamoDB không qua Internet, rẻ nhất"** → **Gateway Endpoint**.
- **"Giảm chi phí NAT Gateway khi đẩy nhiều dữ liệu vào S3"** → **Gateway Endpoint cho S3**.
- **"Truy cập private tới SQS/SNS/KMS..."** → **Interface Endpoint**.
- **"Truy cập S3 private từ on-premises"** → **Interface Endpoint cho S3**.
- Endpoint lỗi → kiểm tra **DNS resolution/hostnames** của VPC và **route table**.

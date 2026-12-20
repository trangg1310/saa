# Bài 334 – VPC Endpoints: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Terminate **DefaultVPCInstance** (không cần nữa). Vào **BastionHost**, rồi SSH sang **instance private**.

### Cấp quyền S3 cho instance private
Instance private chưa có IAM role → **Actions → Security → Modify IAM role → Create new role**: use case **EC2**, policy **AmazonS3ReadOnlyAccess**, tên **DemoRoleEC2-S3ReadOnly** → gắn vào instance (có chút độ trễ).

Trong instance: **`aws s3 ls`** → liệt kê **4 bucket** – instance đang có Internet (qua NAT). `curl google.com` cũng chạy.

### Cắt Internet
**PrivateRouteTable → Edit routes**: **xóa route tới NAT Gateway** → instance **mất Internet**: `aws s3 ls` và `curl google.com` đều **không chạy**. Mục tiêu: truy cập S3 **riêng tư** qua VPC endpoint.

### Tạo endpoint
**Endpoints → Create endpoint** → **AWS services** → danh sách dịch vụ và **loại endpoint**:
- Gõ "dynamodb" → loại **Gateway**.
- **Interface** (ví dụ chọn dịch vụ đầu tiên): chọn **VPC**, bật **DNS name** (cần cài đặt DNS của VPC – đã làm trước đó), chọn **AZ/subnet** đặt endpoint (PrivateSubnetA, PrivateSubnetB), chọn **security group** cho endpoint – quy định cách các instance khác truy cập endpoint.
- Phổ biến nhất: **Gateway endpoint cho S3**: chọn **DemoVPC**, chọn **route table cần cập nhật** → **PrivateRouteTable** (mọi request từ private subnet sẽ được định tuyến tới gateway endpoint), policy **Full access** → **Create endpoint**.

Endpoint đã tạo, gắn với PrivateRouteTable. Xem **routes**: có route mới **tự động thêm** (destination là **prefix list** S3) → traffic đi thẳng vào endpoint. **Không xóa được** route này vì gắn với endpoint.

### Kiểm tra
SSH lại vào instance private qua bastion (bị ngắt kết nối):
- `curl google.com` → **vẫn không chạy** (không có route ra Internet) – đúng.
- `aws s3 ls` → **không chạy**!? Thực ra do **CLI**: region mặc định của CLI là **us-east-1**. Chạy **`aws s3 ls --region eu-central-1`** (region bạn đang dùng) → traffic được chuyển tới **VPC endpoint của region** → **liệt kê được bucket**, dù instance **không có Internet**.

Đó là sức mạnh của VPC endpoint.

---

## 2. Phân tích & tóm tắt kiến thức

### PrivateRouteTable sau khi tạo Gateway Endpoint
| Destination | Target |
|---|---|
| 10.0.0.0/16 | local |
| **pl-xxxx (com.amazonaws.eu-central-1.s3)** | **vpce-xxxx** |
| (đã xóa) 0.0.0.0/0 | ~~nat-…~~ |

### Bài học
- Instance cần **IAM role** để gọi S3 (endpoint chỉ cung cấp **đường mạng**, không cấp quyền).
- **Gateway endpoint là theo region** → CLI phải gọi **đúng region** (`--region`), nếu không request đi tới endpoint S3 của region khác → cần Internet → lỗi.
- **Endpoint policy** (Full access hoặc tùy biến) có thể giới hạn bucket truy cập qua endpoint.

### 💡 Mẹo thi SAA
- **"EC2 có gateway endpoint nhưng vẫn không truy cập được S3"** → kiểm tra **IAM role**, **endpoint policy**, **bucket policy**, **route table**, **region**.
- Bucket policy có thể **chỉ cho phép truy cập qua endpoint**: condition **`aws:SourceVpce`**.

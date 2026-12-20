# Bài 167 – CloudFront: ALB/EC2 làm Origin

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Có **hai cách** kết nối CloudFront tới **ALB** hoặc **EC2** làm origin.

### Cách mới, tốt hơn – VPC Origins
- Phân phối nội dung **trực tiếp** từ ứng dụng nằm trong **private subnet** của VPC.
- **Mọi thứ vẫn private** – không cần expose gì ra internet.
- Hỗ trợ: **ALB private**, **NLB private**, **EC2 private**.
- Cơ chế: tạo CloudFront distribution (nhiều edge location), user truy cập CloudFront. Từ CloudFront tạo **VPC origin** kết nối tới backend (ALB/NLB/EC2). CloudFront chuyển traffic qua VPC origin tới private subnet và ứng dụng.
- Về mạng, đây là **cách bảo mật nhất**: ứng dụng vẫn host **private nội bộ**, bạn chọn những gì expose qua CloudFront.

### Cách cũ – qua mạng public
(Trước khi có VPC origins; vẫn nên biết.)
- **EC2 phải public**. Có danh sách **public IP của các edge location** (lấy từ trang AWS liệt kê **dải IP của CloudFront**) → sửa **security group** của EC2 để **chỉ cho phép các public IP đó** → EC2 public nhưng chỉ giới hạn cho edge locations.
- Tương tự với **ALB**: ALB **phải public**, EC2 phía sau có thể **private** (ALB ↔ EC2 qua security group). Security group của ALB phải cho phép **mọi public IP của CloudFront**.
- **Nhược điểm**:
  - **Tẻ nhạt**: phải tìm các public IP và sửa security group.
  - **Rủi ro**: ai đó sửa security group của ALB/EC2 → instance bị public **cho nhiều hơn** chỉ CloudFront.

→ Cách mới tốt hơn: **VPC Origins**.

---

## 2. Tóm tắt kiến thức

| | **VPC Origin (mới)** | **Public origin (cũ)** |
|---|---|---|
| Backend | ALB/NLB/EC2 **private** | ALB/EC2 **public** |
| Bảo mật | **Không expose internet** – an toàn nhất | SG chỉ cho phép **dải IP CloudFront** |
| Vận hành | Đơn giản | Phải cập nhật danh sách IP, dễ cấu hình sai |

### Mẹo thi SAA
- "CloudFront trước ALB/EC2 mà backend **hoàn toàn private**" → **VPC Origins**.
- Cách cũ: security group cho phép **CloudFront IP ranges** (hoặc dùng *managed prefix list* của CloudFront).

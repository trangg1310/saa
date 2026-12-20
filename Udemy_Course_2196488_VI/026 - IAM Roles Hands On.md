# Bài 026 – Thực hành IAM Roles

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Thực hành với roles. Ở menu trái bấm **Roles** – có thể đã có sẵn vài role được tạo cho tài khoản (hai hoặc nhiều hơn, không quan trọng). Ta sẽ tự tạo role của mình.

Role là cách cấp quyền cho các thực thể AWS để làm việc trên AWS. Có nhiều loại role – hiện có **5 loại trusted entity** – nhưng loại cần biết cho bài thực hành và cho kỳ thi là **AWS service** (role cho dịch vụ AWS).

- Chọn **AWS service**, rồi chọn dịch vụ mà role áp dụng. Có các dịch vụ thường dùng như **EC2** và **Lambda**, và gần như mọi dịch vụ AWS đều có thể dùng role. Đây là kiến thức rất phổ biến trong AWS.
- Ta sẽ tạo role cho **EC2 instance** (dùng ở section EC2): chọn **EC2**, use case là **EC2** (bỏ qua các lựa chọn khác) → Next.
- Gắn policy: chọn **IAMReadOnlyAccess** để EC2 instance đọc được thông tin trong IAM → Next.
- Đặt tên role: **DemoRoleForEC2**.
- Xem phần **Trusted entities**: role này **có thể được assume bởi dịch vụ EC2** – đây là điều định nghĩa nó là role cho Amazon EC2.
- Kiểm tra permissions: có IAMReadOnlyAccess → **Create role**.

Role đã được tạo và hiện trong danh sách; có thể kiểm tra permissions của nó. Chưa dùng được ngay vì cần tới section EC2, nhưng giờ bạn đã biết cách tạo role cho EC2 và gắn đúng quyền.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước tạo role cho EC2
1. IAM → **Roles** → **Create role**.
2. Trusted entity type: **AWS service** → Use case: **EC2**.
3. Gắn permission policy: `IAMReadOnlyAccess`.
4. Đặt tên: `DemoRoleForEC2` → Create.

### Trust policy được AWS tự tạo
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": { "Service": "ec2.amazonaws.com" },
    "Action": "sts:AssumeRole"
  }]
}
```
→ Đây là lý do role được gọi là "role for EC2": **Principal là dịch vụ EC2**, hành động **`sts:AssumeRole`**.

### Hai loại policy trên một role
| Policy | Trả lời câu hỏi |
|---|---|
| **Trust policy** | *Ai* được phép đảm nhận (assume) role? |
| **Permission policy** | Khi đã assume, *được làm gì*? |

### Các loại trusted entity
AWS service · AWS account (cross-account) · Web identity · SAML 2.0 federation · Custom trust policy. Thi SAA hay gặp nhất: **AWS service** và **AWS account (cross-account)**.

👉 Role `DemoRoleForEC2` sẽ được dùng ở bài **043 – EC2 Instance Roles Demo**.

# Bài 027 – Công cụ bảo mật IAM

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Sắp kết thúc section, nhưng trước hết hãy nói về các công cụ bảo mật trong IAM.

1. **IAM Credentials Report** – ở **cấp tài khoản (account-level)**. Báo cáo liệt kê **tất cả user** trong tài khoản và **trạng thái các loại thông tin xác thực** của họ. Ta sẽ tạo và xem báo cáo này ngay.

2. **IAM Access Advisor** – ở **cấp user (user-level)**. Access Advisor hiển thị **các quyền dịch vụ được cấp cho một user** và **lần cuối các dịch vụ đó được truy cập**. Công cụ này rất hữu ích vì ta đã nói về **nguyên tắc đặc quyền tối thiểu**: dùng nó, ta thấy được quyền nào **không được sử dụng** và thu hẹp quyền của user cho phù hợp với least privilege.

Bài sau sẽ hướng dẫn cách dùng.

---

## 2. Phân tích & tóm tắt kiến thức

| Công cụ | Phạm vi | Cho biết gì | Dùng để |
|---|---|---|---|
| **IAM Credentials Report** | **Account-level** | Danh sách mọi user + trạng thái mật khẩu, MFA, access keys (tạo khi nào, dùng lần cuối, rotate lần cuối) | Audit tổng thể, tìm user/credential rủi ro |
| **IAM Access Advisor** | **User-level** | Dịch vụ user được cấp quyền + **lần truy cập cuối** | Gỡ quyền không dùng → **least privilege** |

### Mẹo thi SAA
- Câu hỏi "**liệt kê tất cả user và trạng thái credentials**" → **Credentials Report**.
- Câu hỏi "**quyền nào user không dùng tới / thu hẹp quyền**" → **Access Advisor**.
- Mẹo nhớ: **Report = Account**, **Advisor = User**.

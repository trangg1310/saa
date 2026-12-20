# Bài 028 – Thực hành công cụ bảo mật IAM

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Credentials Report
Ở menu trái, bấm **Credential report** → **Download credential report** → tải về một file **CSV**.

Vì là tài khoản học tập nên báo cáo không có gì nhiều – chỉ có 2 dòng: **root account** và user **stephane**. Các cột cho biết:
- User được tạo khi nào.
- Mật khẩu có được bật không, **dùng lần cuối** và **đổi lần cuối** khi nào.
- Lần **rotate** mật khẩu tiếp theo (nếu bật xoay vòng mật khẩu).
- **MFA có bật không**: bật cho root, **chưa bật** cho stephane.
- **Access keys** có được tạo không: có cho stephane, không có cho root; lần cuối rotate, lần cuối sử dụng…
- Thông tin về access key thứ hai, certificates…

Báo cáo rất hữu ích để tìm những user **không đổi mật khẩu**, **không sử dụng** mật khẩu hoặc tài khoản – giúp bạn biết user nào cần chú ý về mặt bảo mật.

### Access Advisor
Vào user **stephane** → tab **Access Advisor** (Last Accessed). Nó cho thấy **dịch vụ nào đã được user truy cập và khi nào**: Organizations, Health, IAM, EC2, Resource Explorer… đều đã được truy cập (do user click trên giao diện). Có những dịch vụ **chưa từng truy cập**, ví dụ Alexa for Business, AWS App2Container…

Dùng Access Advisor để xem user có **đúng quyền** không. Có thể có tới 37 trang dịch vụ, nhưng user có lẽ chỉ cần vài dịch vụ. Giao diện cho phép đi sâu chi tiết; với dịch vụ đã truy cập (ví dụ EC2), nó còn cho biết **policy nào cấp quyền** đó (ở đây là AdministratorAccess).

Tóm lại, Access Advisor rất hữu ích khi cần **phân quyền chi tiết (granular)** cho user trên AWS.

---

## 2. Phân tích & tóm tắt kiến thức

### Các cột quan trọng trong Credentials Report
| Cột | Ý nghĩa |
|---|---|
| `user_creation_time` | Thời điểm tạo user |
| `password_enabled`, `password_last_used`, `password_last_changed` | Tình trạng mật khẩu |
| `mfa_active` | MFA đã bật chưa |
| `access_key_1_active`, `access_key_1_last_rotated`, `access_key_1_last_used_date` | Tình trạng access key |

### Dùng báo cáo để phát hiện rủi ro
- User **chưa bật MFA** → yêu cầu bật.
- Access key **lâu chưa rotate** (vd. > 90 ngày) hoặc **không dùng** → vô hiệu hóa/xóa.
- User **lâu không đăng nhập** → cân nhắc xóa.

### Access Advisor → Least privilege
- Xem **"Last accessed"** từng dịch vụ.
- Dịch vụ "Not accessed" trong thời gian dài → gỡ khỏi policy.
- Biết được **policy nào** đang cấp quyền cho dịch vụ đó → sửa đúng chỗ.

Thực tế: có thể tạo báo cáo qua CLI: `aws iam generate-credential-report` rồi `aws iam get-credential-report`.

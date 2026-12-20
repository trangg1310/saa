# Bài 017 – Thực hành IAM MFA & Password Policy

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Phần 1 – Thiết lập Password Policy

Bấm **Account settings** ở menu bên trái IAM, tìm mục **Password policy** và bấm **Edit**. Có thể dùng **IAM default password policy** (gồm một số yêu cầu mặc định) hoặc **tùy chỉnh**:

- Bắt buộc độ dài tối thiểu.
- Yêu cầu chữ hoa, chữ thường, số, ký tự đặc biệt.
- Bật **password expiration**, ví dụ hết hạn sau 90 ngày.
- Yêu cầu **admin reset** khi mật khẩu hết hạn.
- Cho phép user tự đổi mật khẩu.
- Ngăn dùng lại mật khẩu cũ.

Password policy chỉnh trực tiếp trong IAM console – đây là phần bảo mật thứ nhất.

### Phần 2 – Bật MFA cho root account

Bấm vào tên tài khoản (góc trên phải) → **Security credentials**. Nếu đang đăng nhập root, bạn sẽ thấy *My security credentials (root user)*. Root user là tài khoản quan trọng nhất, và có thể bảo vệ bằng MFA.

⚠️ **Cảnh báo:** đã có học viên **tự khóa mình ra khỏi tài khoản** vì mất thiết bị MFA. Nếu bạn nghĩ mình có nguy cơ mất điện thoại, **đừng làm** – chỉ cần xem video là đủ. Nếu muốn làm theo cũng được, và bạn có thể **xóa thiết bị MFA** sau khi kích hoạt.

**Các bước gán thiết bị MFA:**
1. **Assign MFA device**, đặt tên (ví dụ `my-iPhone`).
2. Chọn loại thiết bị: **Authenticator app** (ảo), **Security key**, hoặc **Hardware TOTP token**. Chọn authenticator app.
3. AWS hiển thị danh sách app tương thích cho Android và iOS. Giảng viên dùng **Twilio Authy Authenticator**.
4. Mở app trên điện thoại, bấm **Show QR code** trên AWS, thêm tài khoản trong app và **quét mã QR**. App lưu tài khoản và bắt đầu sinh mã.
5. Nhập **hai mã MFA liên tiếp** (ví dụ `301935` rồi `792843`). Mã sinh theo thời gian thực và thay đổi liên tục. AWS yêu cầu hai mã để chắc chắn thiết bị được cài đúng và mã chính xác.
6. Bấm **Add MFA**.

Hiện tại có thể gắn **tối đa 8 thiết bị MFA** cho một user. Thiết bị vừa tạo xuất hiện trong danh sách, có thể gỡ nếu muốn.

**Sử dụng MFA:** đăng xuất, đăng nhập lại root bằng email + mật khẩu → sau khi đúng mật khẩu, AWS yêu cầu **MFA code** → mở app, nhập mã, Submit → đăng nhập thành công. Tài khoản đã có thêm một lớp bảo mật.

---

## 2. Phân tích & tóm tắt kiến thức

### Checklist thực hành
- [ ] IAM → **Account settings** → **Password policy** → Edit → tùy chỉnh.
- [ ] Tài khoản → **Security credentials** → **Assign MFA device**.
- [ ] Chọn **Authenticator app** → quét QR → nhập **2 mã liên tiếp**.
- [ ] Đăng xuất/đăng nhập lại để kiểm tra.

### Điểm cần nhớ
- Mỗi user (kể cả root) có thể gắn **tối đa 8 thiết bị MFA** → nên đăng ký thêm thiết bị dự phòng.
- Mã TOTP (Time-based One-Time Password) đổi khoảng mỗi 30 giây.
- Tùy chọn "**Password expiration requires administrator reset**": khi hết hạn, user không tự đổi được mà phải nhờ admin.

### Lời khuyên thực tế
- **Luôn bật MFA cho root**, và nên đăng ký **2 thiết bị** (ví dụ điện thoại + YubiKey) để tránh bị khóa ngoài.
- Với IAM user, có thể dùng policy có `Condition` `aws:MultiFactorAuthPresent` để bắt buộc MFA khi thực hiện thao tác nhạy cảm.
- Nếu mất MFA của root: phải qua quy trình khôi phục của AWS (xác minh email + số điện thoại) → rất phiền.

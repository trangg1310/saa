# Bài 016 – Tổng quan IAM MFA (và Password Policy)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ đã tạo user và group, đến lúc bảo vệ chúng khỏi bị xâm nhập. Có **hai cơ chế phòng thủ**.

### Cơ chế 1 – Password Policy (chính sách mật khẩu)

Mật khẩu càng mạnh thì tài khoản càng an toàn. Trong AWS, bạn có thể thiết lập password policy với nhiều tùy chọn:

- Đặt **độ dài tối thiểu** của mật khẩu.
- Yêu cầu các loại ký tự cụ thể: **chữ hoa, chữ thường, số, ký tự đặc biệt** (non-alphanumeric, ví dụ dấu `?`).
- Cho phép hoặc không cho phép IAM user **tự đổi mật khẩu**.
- Yêu cầu đổi mật khẩu sau một khoảng thời gian (**password expiration**), ví dụ mỗi 90 ngày.
- **Ngăn dùng lại mật khẩu cũ** (prevent password reuse).

Password policy rất hữu ích để chống **tấn công brute force**.

### Cơ chế 2 – MFA (Multi-Factor Authentication – Xác thực đa yếu tố)

Có thể bạn đã dùng MFA trên một số website, nhưng trên AWS đây là **điều bắt buộc** và rất được khuyến nghị. User có quyền truy cập tài khoản, có thể làm rất nhiều việc – đặc biệt nếu là administrator: đổi cấu hình, xóa tài nguyên… Vì vậy bạn **nhất định phải bảo vệ ít nhất root account**, và tốt nhất là tất cả IAM user.

**MFA là gì?** Là kết hợp **mật khẩu bạn biết** + **thiết bị bảo mật bạn sở hữu**. Hai thứ kết hợp an toàn hơn nhiều so với chỉ mật khẩu.

Ví dụ: Alice biết mật khẩu và có một thiết bị tạo mã MFA. Dùng cả hai khi đăng nhập thì mới đăng nhập thành công. Lợi ích: kể cả khi mật khẩu của Alice bị lộ/bị đánh cắp, tài khoản vẫn không bị chiếm vì hacker còn cần thiết bị vật lý của Alice (ví dụ điện thoại) – điều này khó xảy ra hơn nhiều.

### Các loại thiết bị MFA trên AWS (cần biết khi đi thi)

1. **Virtual MFA device** (thiết bị MFA ảo) – sẽ dùng trong phần thực hành:
   - **Google Authenticator** (chỉ trên một điện thoại tại một thời điểm).
   - **Authy** – hỗ trợ nhiều token trên một thiết bị.
   - Với virtual MFA, bạn có thể lưu root account, IAM user, tài khoản khác… bao nhiêu cũng được trên cùng một thiết bị → rất dễ dùng.
2. **U2F Security Key** (Universal 2nd Factor) – thiết bị vật lý, ví dụ **YubiKey** của **Yubico** (bên thứ ba, không phải AWS cung cấp). Tiện vì gắn vào móc khóa. YubiKey hỗ trợ **nhiều root và IAM user trên một khóa duy nhất**, không cần mỗi user một khóa.
3. **Hardware Key Fob MFA Device** – ví dụ của **Gemalto** (bên thứ ba).
4. **Hardware Key Fob cho AWS GovCloud (US)** – cloud dành cho chính phủ Mỹ, cung cấp bởi **SurePassID** (bên thứ ba).

Đó là lý thuyết về bảo vệ tài khoản; bài sau sẽ thực hành.

---

## 2. Phân tích & tóm tắt kiến thức

### Password Policy – các tùy chọn

| Tùy chọn | Mục đích |
|---|---|
| Minimum length | Tăng độ khó đoán |
| Yêu cầu chữ hoa / thường / số / ký tự đặc biệt | Tăng độ phức tạp |
| Cho phép user tự đổi mật khẩu | Linh hoạt |
| Password expiration (vd. 90 ngày) | Hạn chế thời gian mật khẩu bị lộ còn hiệu lực |
| Prevent password reuse | Không quay lại mật khẩu cũ |

### MFA = Something you **know** + Something you **have**

### Bảng thiết bị MFA (hay ra thi)

| Loại | Ví dụ | Nhà cung cấp | Ghi chú |
|---|---|---|---|
| Virtual MFA | Google Authenticator, Authy | App trên điện thoại | Nhiều tài khoản trên 1 thiết bị |
| U2F Security Key | **YubiKey** | Yubico (bên thứ 3) | Nhiều user trên 1 key |
| Hardware Key Fob | Token hiển thị mã | **Gemalto** (bên thứ 3) | |
| Hardware Key Fob – GovCloud | | **SurePassID** (bên thứ 3) | Chỉ cho AWS GovCloud (US) |

### Mẹo thi SAA
- "Bảo vệ root account" → **bật MFA** + không dùng root hằng ngày.
- "Chống brute force" → **password policy**.
- Nhớ cặp tên: **YubiKey → U2F**, **Gemalto → hardware key fob**, **SurePassID → GovCloud**.

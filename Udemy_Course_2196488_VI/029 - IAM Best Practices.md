# Bài 029 – IAM Best Practices

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Đây là các hướng dẫn chung và best practices về IAM, để bạn không mắc lỗi khi dùng AWS:

- **Không dùng root account**, trừ khi thiết lập tài khoản AWS ban đầu. Đến giờ bạn nên có hai tài khoản: root account và tài khoản cá nhân của bạn.
- **Một AWS user = một người thật.** Nếu bạn bè muốn dùng AWS, đừng đưa thông tin đăng nhập của bạn – hãy **tạo user khác cho họ**.
- **Gán user vào group** và **gán quyền cho group**, để bảo mật được quản lý ở cấp group.
- Tạo **password policy mạnh**.
- Dùng và **bắt buộc dùng MFA** để đảm bảo tài khoản an toàn hơn trước hacker.
- **Tạo và dùng Roles** mỗi khi cấp quyền cho dịch vụ AWS – bao gồm cả **EC2 instances** (máy chủ ảo).
- Nếu dùng AWS bằng lập trình hoặc qua CLI/SDK, bạn phải tạo **access keys** – chúng giống như mật khẩu, rất bí mật, hãy giữ cho riêng mình.
- Để **kiểm tra (audit) quyền** trong tài khoản, dùng **IAM Credentials Report** hoặc **IAM Access Advisor**.
- Cuối cùng: **tuyệt đối, tuyệt đối không bao giờ chia sẻ IAM user và access keys**. Giảng viên rất nghiêm túc về điều này.

Vậy là sắp hết section – bạn đã biết mọi thứ về IAM.

---

## 2. Checklist Best Practices (dùng để ôn thi)

| # | Best practice | Liên quan |
|---|---|---|
| 1 | Không dùng root trừ lúc setup | Bài 011, 012 |
| 2 | 1 user = 1 người thật | Bài 011 |
| 3 | Quản lý quyền qua **Group** | Bài 014, 015 |
| 4 | **Password policy** mạnh | Bài 016, 017 |
| 5 | Bật & bắt buộc **MFA** | Bài 016, 017 |
| 6 | Dùng **Roles** cho dịch vụ AWS (EC2, Lambda…) | Bài 025, 026 |
| 7 | Access keys cho CLI/SDK – giữ bí mật | Bài 018, 022 |
| 8 | Audit bằng **Credentials Report** & **Access Advisor** | Bài 027, 028 |
| 9 | **Không chia sẻ** user và access keys | Toàn section |
| + | Áp dụng **Least privilege** | Xuyên suốt |

💡 Trong đề thi, các đáp án vi phạm checklist này (dùng root, chia sẻ key, lưu key trên EC2, cấp `*:*` không cần thiết) gần như luôn là **đáp án sai**.

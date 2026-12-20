# Bài 030 – Tổng kết IAM

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tổng kết phần IAM:

- **IAM Users**: nên ánh xạ tới **một người thật** trong công ty, có **mật khẩu** để đăng nhập AWS Console.
- **Groups**: gom các user lại; group **chỉ chứa user**.
- **Policies**: tài liệu **JSON** mô tả quyền cho user hoặc group.
- **Roles**: cũng là định danh, nhưng dành cho **EC2 instances** hoặc **các dịch vụ AWS khác**.
- **Security**: bật **MFA** và đặt **password policy** cho user.
- **AWS CLI**: quản lý dịch vụ AWS bằng **dòng lệnh**.
- **AWS SDK**: quản lý dịch vụ AWS bằng **ngôn ngữ lập trình**.
- **Access Keys**: dùng để truy cập AWS qua **CLI hoặc SDK**.
- **Audit**: kiểm tra việc sử dụng IAM bằng **IAM Credentials Report** và **IAM Access Advisor**.

---

## 2. Sơ đồ tư duy toàn bộ section IAM (bài 011–030)

```
IAM (Global service)
├── Định danh
│   ├── Root user ........ chỉ dùng để setup, bật MFA, không chia sẻ
│   ├── Users ............ 1 user = 1 người, password / access keys
│   ├── Groups ........... chỉ chứa users, không lồng nhau
│   └── Roles ............ cho dịch vụ AWS (EC2, Lambda), credentials tạm thời
├── Quyền
│   └── Policies (JSON) .. Version, Statement{Sid, Effect, Principal, Action, Resource, Condition}
│       ├── AWS managed / Customer managed / Inline
│       └── Nguyên tắc: Least privilege
├── Bảo mật
│   ├── Password policy .. độ dài, ký tự, hết hạn, chống dùng lại
│   └── MFA .............. Virtual (Authenticator/Authy), U2F (YubiKey), Hardware (Gemalto, SurePassID)
├── Truy cập
│   ├── Console .......... user + password (+MFA)
│   ├── CLI .............. access keys (hoặc CloudShell)
│   └── SDK .............. access keys / role
└── Audit
    ├── Credentials Report (account-level)
    └── Access Advisor    (user-level)
```

## 3. Câu hỏi tự kiểm tra
1. IAM là dịch vụ Regional hay Global? → **Global**.
2. Group có thể chứa group khác không? → **Không**.
3. Ứng dụng trên EC2 cần đọc S3, cách đúng? → **Gắn IAM Role** cho EC2.
4. Công cụ liệt kê trạng thái MFA/access key của mọi user? → **Credentials Report**.
5. Công cụ xem dịch vụ nào user chưa dùng để gỡ quyền? → **Access Advisor**.
6. YubiKey thuộc loại MFA nào? → **U2F Security Key**.
7. 4 thành phần quan trọng nhất của một statement? → **Effect, Principal, Action, Resource**.

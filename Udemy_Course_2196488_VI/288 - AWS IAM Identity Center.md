# Bài 288 – AWS IAM Identity Center

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **AWS IAM Identity Center** – kế nhiệm của **AWS Single Sign-On (SSO)**. Cùng dịch vụ, chỉ đổi tên.

### Chức năng
**Một lần đăng nhập (single sign-on)** cho:
- **Mọi AWS account trong AWS Organizations**;
- **Ứng dụng cloud doanh nghiệp**: **Salesforce, Box, Microsoft 365**… hoặc bất kỳ ứng dụng nào có **tích hợp SAML 2.0**;
- **EC2 Windows instance**.

Đề thi nhiều khả năng sẽ hỏi về **một lần đăng nhập vào nhiều AWS account**.

### Identity provider (nơi lưu user)
- **Built-in identity store** trong IAM Identity Center;
- Hoặc **IdP bên thứ ba**: **Active Directory (AD)**, **OneLogin**, **Okta**…

### Luồng đăng nhập
Vào trang đăng nhập → nhập username/password → vào **cổng IAM Identity Center**. Thấy các AWS account được cấp quyền, bấm vào account muốn dùng → vào thẳng **Management Console** của account đó, đã đăng nhập. Không cần biết cách đăng nhập từng console – chỉ đăng nhập cổng Identity Center là có SSO tới account, ứng dụng doanh nghiệp… Nếu có nhiều AWS account, **rất khuyên dùng**.

### Cách hoạt động
- Trình duyệt kết nối tới trang đăng nhập của Identity Center.
- Tích hợp với **user store**: **Active Directory** (cloud hoặc on-prem) – quản lý user/group ở AD; hoặc **built-in identity store** – định nghĩa user/group như trong IAM.
- Tích hợp SSO với **organization**, **Windows EC2**, **ứng dụng cloud**, **ứng dụng SAML 2.0 tùy biến**.
- Khi đăng nhập không có quyền với mọi thứ: định nghĩa **permission sets** để quy định ai được truy cập gì.

### Permission sets – ví dụ
Organization, Identity Center thiết lập ở **management account**. Có hai OU **Development** và **Production**, mỗi OU có account riêng. Có hai developer **Bob** và **Alice**.
- Tạo **group Developers** cho Bob và Alice.
- Tạo **permission set** **admin access** → gán vào **account development** → gán cho **group Developers** → Bob và Alice **assume role full access** ở account dev.
- Tạo **permission set read-only** → gán vào **account production** → gán cho Bob và Alice → họ có **read-only** ở prod.

### Quyền chi tiết
**Multi-account permissions:** quản lý truy cập qua nhiều account trong org; **permission set** = **tập một hoặc nhiều IAM policy** gán cho user/group.
- Ví dụ permission set **DB admins**: truy cập **RDS và Aurora** ở account dev và prod. Identity Center **tự tạo IAM role tương ứng** ở các account. User trong group DB admins đăng nhập qua Identity Center và vào console dev/prod sẽ **tự assume IAM role** với đúng quyền.

**Application assignments:** định nghĩa user/group nào truy cập ứng dụng nào; cung cấp sẵn **URL, certificate, metadata** cần thiết.

**Attribute-Based Access Control (ABAC):** quyền chi tiết dựa trên **thuộc tính người dùng** lưu trong identity store của Identity Center – ví dụ **cost center**, **chức danh** (junior/senior), **locale** (chỉ truy cập region cụ thể). Định nghĩa permission set **một lần** dựa trên thuộc tính, sau đó chỉ cần **đổi thuộc tính** để thay đổi quyền truy cập của user/group.

---

## 2. Phân tích & tóm tắt kiến thức

### IAM Identity Center trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Tên cũ | **AWS SSO** |
| SSO tới | **Mọi account trong Organization**, ứng dụng **SAML 2.0** (Salesforce, Box, M365), **EC2 Windows** |
| Identity source | **Built-in store**, **Active Directory**, IdP ngoài (**Okta, OneLogin**…) |
| Phân quyền | **Permission sets** (= tập IAM policy) → tự tạo **IAM role** ở account đích |
| Gán | Permission set + **account** + **user/group** |
| Nâng cao | **ABAC** theo thuộc tính user |

### Ví dụ gán quyền
```text
Group Developers (Bob, Alice)
 ├─ Permission set "AdminAccess"   → Account Dev
 └─ Permission set "ReadOnlyAccess" → Account Prod A, Prod B
→ Đăng nhập portal → chọn account → tự assume role tương ứng
```

### 💡 Mẹo thi SAA
- **"Một lần đăng nhập vào nhiều AWS account trong Organization"** → **IAM Identity Center**.
- **"SSO tới ứng dụng SaaS SAML 2.0"** → IAM Identity Center.
- **"Dùng user Active Directory công ty để đăng nhập AWS console"** → Identity Center + AD (bài 289).

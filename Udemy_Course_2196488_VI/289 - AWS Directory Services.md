# Bài 289 – AWS Directory Services

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Microsoft Active Directory** và **AWS Directory Services**.

### Microsoft Active Directory là gì
- Phần mềm có trên mọi **Windows Server** với **AD Domain Services**.
- Là **database của các object**: **user account, máy tính, máy in, file share, security group**. Mọi user trong hệ sinh thái Microsoft on-prem được quản lý bởi AD.
- **Quản lý bảo mật tập trung**: tạo account, gán quyền…
- Object tổ chức thành **cây (tree)**; nhóm các cây gọi là **rừng (forest)**.

**Ví dụ:** có **domain controller**, tạo account `John` / `Password`. Mọi máy Windows trong mạng **kết nối tới domain controller**. Dùng John/Password trên máy đầu tiên → máy tra cứu ở controller → có login đó → cho đăng nhập. Nhờ vậy user dùng được trên **mọi máy**.

### AWS Directory Services – 3 loại
Cung cấp cách tạo Active Directory trên AWS. Cần hiểu khác biệt ba loại:

**1. AWS Managed Microsoft AD:**
- Tạo **AD riêng trên AWS**, **quản lý user tại chỗ**, hỗ trợ **MFA**.
- Có thể tạo **trust connection** với **AD on-prem**: AWS tin on-prem và ngược lại. User xác thực bằng account không có trong AWS thì có thể tra cứu ở AD on-prem, và ngược lại → **user được chia sẻ** giữa AD on-prem và AWS.

**2. AD Connector:**
- **Gateway proxy** để **chuyển hướng tới AD on-prem**, hỗ trợ **MFA**.
- **User chỉ được quản lý ở AD on-prem**.
- Khi user xác thực với AD Connector, nó **proxy** yêu cầu về AD on-prem để tra cứu.

**3. Simple AD:**
- Directory **tương thích AD**, managed trên AWS, **không dùng Microsoft AD**.
- **Không kết nối được** với AD on-prem.
- Dùng khi **không có AD on-prem** nhưng cần AD trên AWS cloud – một thực thể độc lập.

Mục đích có directory trên AWS: tạo **EC2 Windows** có thể **join domain controller**, chia sẻ login và credential – directory **gần EC2 Windows** hơn.

**Đề thi hỏi ở mức rất cao:**
- **Proxy user về on-prem** → **AD Connector**;
- **Quản lý user trên cloud AWS + MFA** → **AWS Managed Microsoft AD**;
- **Chỉ cần Simple AD, không có gì on-prem** → **Simple AD**.

### Tích hợp IAM Identity Center với Active Directory
- AD **managed trên AWS** (Directory Service) → tích hợp **có sẵn (out of the box)**: chỉ cần cho Identity Center kết nối tới AWS Managed Microsoft AD.
- AD **tự quản lý (self-managed)**, ví dụ on-prem → hai cách:
  1. **Two-way trust relationship** qua **AWS Managed Microsoft AD**: tạo Managed AD, thiết lập trust hai chiều với AD on-prem, rồi dùng tích hợp sẵn của Identity Center cho SSO.
  2. **AD Connector**: tích hợp với Identity Center, tự động **proxy** mọi yêu cầu về directory tự quản lý.
- Chọn cách nào? Muốn **quản lý user trên cloud** trong AD → cách 1 tốt hơn. Chỉ muốn **proxy** → cách 2, nhưng **độ trễ cao hơn** một chút.

---

## 2. Phân tích & tóm tắt kiến thức

### So sánh 3 loại (học thuộc)

| | **AWS Managed Microsoft AD** | **AD Connector** | **Simple AD** |
|---|---|---|---|
| Bản chất | **AD thật** trên AWS | **Proxy** tới AD on-prem | AD-compatible (Samba) |
| User quản lý ở | **AWS** (+ on-prem qua **trust**) | **Chỉ on-prem** | AWS |
| Kết nối on-prem | ✅ **Trust** 2 chiều | ✅ Proxy | ❌ |
| MFA | ✅ | ✅ | ❌ |
| Dùng khi | Quản lý user trên cloud + tích hợp on-prem | Chỉ dùng AD on-prem có sẵn | **Không có AD on-prem**, nhu cầu đơn giản |

### Identity Center + AD
```text
AWS Managed AD ──(out of the box)──► IAM Identity Center
On-prem AD ──two-way trust──► AWS Managed AD ──► IAM Identity Center
On-prem AD ◄──proxy── AD Connector ──► IAM Identity Center  (latency cao hơn)
```

### 💡 Mẹo thi SAA
- **"Proxy xác thực về AD on-prem, không lưu user trên AWS"** → **AD Connector**.
- **"Quản lý user AD trên AWS, có trust với on-prem, MFA"** → **AWS Managed Microsoft AD**.
- **"Cần AD đơn giản, không có on-prem"** → **Simple AD**.

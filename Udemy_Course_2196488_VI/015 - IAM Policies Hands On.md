# Bài 015 – Thực hành IAM Policies

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ ta sẽ xem kỹ IAM policies. Đầu tiên vào **Users**: user Stephane thuộc group admin, nên có quyền **AdministratorAccess**. Dùng user Stephane vào IAM console → Users, ta thấy được user Stephane. Stephane có quyền làm mọi thứ vì là administrator.

**Thử gỡ quyền:**
- Mình vào group **admins** và **gỡ user Stephane** khỏi group. Khi đó Stephane mất quyền ở cửa sổ bên phải.
- Kiểm tra: refresh trang → thấy 0 user và báo **Access denied**, không có quyền thực hiện `iam:ListUsers`. Vì đã gỡ Stephane khỏi group admin nên mất quyền xem user.

**Sửa lại bằng cách gắn policy trực tiếp:**
- Vào IAM → Users → Stephane: hiện có 0 permission policy.
- **Add permissions**: có thể thêm lại vào group (không phải điều ta muốn), hoặc **gắn policy trực tiếp** (attach policies directly). Ta gắn **IAMReadOnlyAccess** – cho phép đọc mọi thứ trong IAM.
- Refresh → lại xem được danh sách user, user groups.
- Thử **tạo group** `developers` → **không được**, vì chỉ có quyền read-only. Điều này cho thấy có thể cấp quyền cho user **đúng với những gì họ cần làm**. Muốn tạo được group thì phải gắn quyền lớn hơn như **IAMFullAccess**.

**Thử thừa kế từ nhiều nguồn:**
- (Ở phiên admin) vào **User groups** → tạo group `developers`, thêm Stephane, gắn tạm một policy bất kỳ (ví dụ `AlexaForBusiness…`, không quan trọng).
- Vào group admin, **thêm lại** Stephane.
- Xem user Stephane: có **3 permission policy**:
  1. **AdministratorAccess** – thừa hưởng từ group admin.
  2. **AlexaForBusiness…** – managed policy gắn qua group developers.
  3. **IAMReadOnlyAccess** – gắn trực tiếp.

→ User nhận các quyền khác nhau tùy theo cách chúng được gắn.

**Xem chi tiết policy (menu Policies):**
- **AdministratorAccess**: phần summary cho thấy cho phép **tất cả dịch vụ** AWS (con số có thể thay đổi theo thời gian). Xem dạng **JSON**: `"Effect": "Allow", "Action": "*", "Resource": "*"`. Dấu `*` trong AWS nghĩa là **bất kỳ**, tức cho phép mọi hành động trên mọi tài nguyên – chính là quyền administrator.
- **IAMReadOnlyAccess**: IAM được cấp **Full: List** và **Limited: Read**. Có thể bấm vào để xem tất cả API được phép. Dạng JSON: Effect Allow và liệt kê các API, trong đó có `Get*` – mọi API bắt đầu bằng `Get` (như GetUser, GetGroup) đều được phép; tương tự `List*` (ListUsers, ListGroups…). Dùng dấu `*` để gom nhiều API lại. Tất cả áp dụng trên `Resource: *`.

**Tự tạo policy:**
- **Create policy** → có **Visual editor** hoặc **JSON editor**.
- Dùng visual editor: chọn dịch vụ IAM, chọn action **ListUsers** và **GetUser** (1/38 trong nhóm List, 1/32 trong nhóm Read), áp dụng cho **All resources**.
- Đặt tên `MyIAMPermissions` → tạo. Xem JSON: cho phép `iam:ListUsers` và `iam:GetUser` trên `Resource: *`. Policy này có thể gắn vào group, user…

**Dọn dẹp:** xóa group `developers`, gỡ `IAMReadOnlyAccess` gắn trực tiếp khỏi Stephane. Giờ Stephane chỉ thuộc group admin với AdministratorAccess, kiểm tra lại thấy mọi thứ hoạt động bình thường.

---

## 2. Phân tích & tóm tắt kiến thức

### Những gì bài thực hành chứng minh
1. **Quyền có hiệu lực ngay lập tức** khi thêm/gỡ user khỏi group.
2. Thiếu quyền → lỗi **Access Denied** kèm tên API (vd. `iam:ListUsers`) – rất hữu ích khi debug.
3. **Read-only ≠ Write**: đọc được nhưng không tạo được → minh họa **least privilege**.
4. Quyền của user = tổng hợp từ **mọi group + gắn trực tiếp + inline**.

### Các policy mẫu

**AdministratorAccess**
```json
{ "Version": "2012-10-17",
  "Statement": [{ "Effect": "Allow", "Action": "*", "Resource": "*" }] }
```

**IAMReadOnlyAccess (rút gọn)**
```json
{ "Version": "2012-10-17",
  "Statement": [{ "Effect": "Allow",
    "Action": ["iam:GenerateCredentialReport", "iam:Get*", "iam:List*", "..."],
    "Resource": "*" }] }
```

**Policy tự tạo – MyIAMPermissions**
```json
{ "Version": "2012-10-17",
  "Statement": [{ "Effect": "Allow",
    "Action": ["iam:ListUsers", "iam:GetUser"],
    "Resource": "*" }] }
```

### Loại policy

| Loại | Ví dụ | Ghi chú |
|---|---|---|
| **AWS managed** | AdministratorAccess, IAMReadOnlyAccess | AWS tạo & cập nhật |
| **Customer managed** | MyIAMPermissions | Bạn tự tạo, tái sử dụng được |
| **Inline** | Nhúng thẳng vào 1 user/group/role | Không tái sử dụng |

### Mẹo thi
- `*` (wildcard) trong Action/Resource = "tất cả"; `Get*`, `List*` = nhóm API theo tiền tố.
- Gặp tình huống "user cần quyền X nhưng không hơn" → tạo **customer managed policy** chỉ chứa đúng action cần.

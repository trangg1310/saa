# Bài 012 – Thực hành IAM: Users & Groups

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ chúng ta sẽ thực hành dùng dịch vụ IAM để tạo user trong AWS. Trên thanh tìm kiếm, gõ **IAM** và vào **IAM console**.

Khi vào **IAM Dashboard**, sẽ có một số khuyến nghị bảo mật (security recommendations) mà tạm thời chưa cần quan tâm. Điều mình muốn bạn chú ý là mục **Users** ở menu bên trái – đây là nơi tạo user.

Nhưng trước hết, hãy để ý: ở góc trên bên phải, nếu bấm vào **Global**, bạn sẽ thấy không thể chọn Region. Điều đó có nghĩa **IAM là một dịch vụ toàn cầu**, không có Region nào để chọn. Khi tạo user trong IAM, user đó dùng được ở mọi nơi. Còn nhiều console khác trong khóa học sẽ là **theo từng Region** (region-specific).

Vậy tại sao phải tạo user? Vì hiện tại chúng ta đang dùng **root user**. Nếu bấm vào góc trên bên phải, bạn chỉ thấy **Account ID** – đó là dấu hiệu đang dùng root account, và dùng root account **không phải best practice**. Vì thế ta muốn tạo các user, ví dụ user quản trị (admin), để dùng tài khoản an toàn hơn.

**Tạo user:**
- Bấm tạo user, nhập username, ví dụ `Stephane`.
- Tick cho phép truy cập **Management Console**.
- Có hai lựa chọn: dùng **Identity Center** (được khuyến nghị) hoặc **tạo IAM user**. Mình chọn cách thứ hai vì đơn giản hơn, và theo góc độ đề thi thì đây là cái bạn cần biết. Lựa chọn này không ảnh hưởng tới phần còn lại của khóa học.
- Đặt mật khẩu: nếu là user cho người khác, nên để **auto-generated password** và bắt **user phải đổi mật khẩu ở lần đăng nhập tiếp theo**. Vì là chính mình nên mình đặt **custom password** và bỏ tick yêu cầu đổi mật khẩu.

**Gán quyền:** có thể gán trực tiếp hoặc thông qua group. Ta tạo group tên **admin** với policy **AdministratorAccess**, rồi thêm user vào group admin.

**Review & Tags:** xem lại username, quyền qua group, và **tags**. Tags có ở khắp nơi trong AWS – chúng không bắt buộc nhưng cho phép gắn **metadata** vào tài nguyên. Ví dụ: `Department = Engineering`. Mình sẽ không gắn tag ở mọi chỗ trong khóa học, nhưng muốn chỉ cho bạn một lần cách làm.

User đã được tạo thành công. Có thể gửi email hướng dẫn đăng nhập hoặc tải file CSV.

Quay lại danh sách user: có user `Stephane`. Vào **User groups** → group `admins` có 1 user là Stephane, và trong tab permissions có **AdministratorAccess** gắn vào group. Vào user Stephane → **Permission policies** cũng có AdministratorAccess, nhưng **không gắn trực tiếp mà gắn qua group admin**. Nghĩa là Stephane **thừa hưởng (inherit)** mọi quyền của group mà mình thuộc về. Đó là lý do đưa user vào group – quản lý quyền đơn giản hơn.

**Đăng nhập bằng IAM user:**
- Trên Dashboard có **Account ID** và **Sign-in URL**.
- Có thể tùy biến Sign-in URL bằng cách tạo **account alias**, ví dụ `aws-stephane-v5`. Alias phải **duy nhất** (chưa ai dùng).
- Để đăng nhập user Stephane, có thể dùng cùng trình duyệt hoặc mở **cửa sổ ẩn danh (private window)**. Lợi ích: dùng được 2 cửa sổ AWS song song. Nếu đăng nhập Stephane trên cùng một cửa sổ thường, phiên root ở cửa sổ kia sẽ bị đăng xuất. Mẹo: root ở cửa sổ thường bên trái, IAM user ở cửa sổ ẩn danh bên phải (Chrome, Firefox, Safari… đều có).
- Dán Sign-in URL → trang đăng nhập có hai lựa chọn: **Root user** hoặc **IAM user**. Với IAM user, nhập Account ID hoặc alias, rồi nhập username `Stephane` và mật khẩu đã đặt.
- Sau khi đăng nhập, góc trên bên phải hiển thị **Account ID + tên IAM user**; còn bên root chỉ hiển thị Account ID.

⚠️ **Đừng làm mất thông tin đăng nhập root và admin**, nếu không bạn sẽ gặp rắc rối lớn và phải liên hệ AWS Support – giảng viên không thể giúp việc này.

Trong khóa học, nên dùng IAM user thay vì root. Đôi khi giảng viên dùng root, đôi khi dùng IAM user, và sẽ báo rõ khi nào cần dùng cái nào. Hãy giữ hai cửa sổ này mở cho phần còn lại của section.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước thực hành chính

1. Vào IAM console → nhận thấy **Region = Global**.
2. Tạo IAM user (Console access, đặt mật khẩu).
3. Tạo group `admin` + gắn policy `AdministratorAccess`, thêm user vào group.
4. (Tùy chọn) Thêm tag.
5. Tạo **account alias** để có Sign-in URL dễ nhớ.
6. Đăng nhập IAM user ở cửa sổ ẩn danh.

### Điểm cần nhớ

| Điểm | Giải thích |
|---|---|
| IAM là **Global** | Không chọn Region; user dùng ở mọi Region |
| Nhận biết root | Góc phải chỉ hiện Account ID (không có tên user) |
| Quyền qua group | User **thừa hưởng** policy của group (hiển thị "Attached via group") |
| Tags | Cặp key–value metadata, tùy chọn, dùng cho quản lý/chi phí |
| Account alias | Thay Account ID trong Sign-in URL, phải duy nhất toàn cầu |
| Password policy khi tạo user | Nên auto-generate + bắt đổi lần đầu với user của người khác |

### Mẹo thi & thực tế

- Đề thi tập trung vào **IAM user**; **IAM Identity Center** (trước đây là AWS SSO) sẽ học ở phần nâng cao, dùng để quản lý đăng nhập nhiều tài khoản.
- Best practice: tạo một IAM user admin cho bản thân và **ngừng dùng root** sau khi thiết lập xong.
- Lưu trữ an toàn mật khẩu root và admin (password manager), bật MFA (bài 016–017).

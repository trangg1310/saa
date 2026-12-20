# Bài 043 – Demo IAM Role cho EC2 Instance

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Thực hành dùng **IAM role** cho EC2 instance. Đầu tiên kết nối vào instance – dùng SSH hoặc **EC2 Instance Connect** (giảng viên dùng cách này cho đơn giản). Prompt hiển thị `ec2-user@<private-ip>` – dù dùng Instance Connect, SSH hay PuTTY, nếu thấy vậy là ta đang ở cùng một trạng thái.

Có thể chạy lệnh Linux bất kỳ, ví dụ `ping google.com` (Ctrl+C để dừng). Không cần biết các lệnh này cho kỳ thi – đây chỉ là một terminal Linux trên cloud. Gõ `clear` để xóa màn hình.

### Chạy lệnh IAM
**Amazon Linux AMI có sẵn AWS CLI.** Thử:
```
aws iam list-users
```
→ Lỗi **"Unable to locate credentials. You can configure credentials by running aws configure"**.

Ta *có thể* chạy `aws configure` và nhập Access Key ID, Secret Access Key, region… nhưng đây là **ý tưởng cực kỳ tồi**. Lý do: nếu nhập thông tin cá nhân vào EC2, **bất kỳ ai khác** trong tài khoản cũng có thể kết nối vào instance (vd. qua EC2 Instance Connect) và **lấy được credentials** đó.

⚠️ **Quy tắc: KHÔNG BAO GIỜ nhập IAM API key (Access Key ID & Secret Access Key) vào EC2 instance.** Nếu thấy ai làm vậy, hãy cho họ xem video này. Thay vào đó, **dùng IAM Role**.

### Gắn IAM Role
Nhớ lại: ở bài 026 ta đã tạo role **DemoRoleForEC2** với policy **IAMReadOnlyAccess**. Giờ gắn role này vào instance để cung cấp credentials.

- Tab **Security** của instance: hiện **không có IAM role**.
- **Instances → Actions → Security → Modify IAM role** → chọn **DemoRoleForEC2** → **Save** (Update IAM role).
- Tab Security giờ hiển thị IAM role **DemoRoleForEC2**.

Chạy lại `aws iam list-users` → **có kết quả** danh sách user. Ta **không hề chạy `aws configure`**, chỉ gắn role là chạy được.

### Kiểm chứng
- Vào role, **gỡ policy** IAMReadOnlyAccess → chạy lại lệnh → **Access Denied**. Role thực sự liên kết với instance.
- **Gắn lại** policy → chạy lệnh → lúc đầu vẫn Access Denied vì **thay đổi IAM cần chút thời gian để lan truyền** → chạy thêm lần nữa → có kết quả.

👉 Đây là cách **duy nhất** nên dùng để cấp AWS credentials cho EC2 instance: **qua IAM Role**.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước
1. Kết nối instance (Instance Connect).
2. `aws iam list-users` → lỗi thiếu credentials.
3. **Actions → Security → Modify IAM role** → chọn `DemoRoleForEC2`.
4. Chạy lại → thành công.
5. Gỡ/gắn policy để thấy quyền thay đổi theo role.

### Cơ chế phía sau
- Role gắn vào EC2 qua **Instance Profile**.
- Instance lấy **credentials tạm thời** từ **Instance Metadata Service (IMDS)** tại `http://169.254.169.254/latest/meta-data/iam/security-credentials/<role-name>`.
- CLI/SDK **tự động** dùng credentials này, tự **xoay vòng** trước khi hết hạn.

### Vì sao không dùng `aws configure` trên EC2?
| `aws configure` (access keys) | IAM Role |
|---|---|
| Key dài hạn, lưu ở `~/.aws/credentials` | Credentials tạm thời, tự xoay |
| Ai vào được instance là lấy được key | Không có key cố định để đánh cắp lâu dài |
| Phải tự rotate | AWS tự quản lý |

### Thi SAA
- "Ứng dụng trên EC2 cần truy cập S3/DynamoDB… cách **an toàn nhất**?" → **IAM Role gắn vào EC2**.
- Có thể **thay đổi role của instance đang chạy** mà không cần dừng.
- Mỗi instance chỉ gắn **một** IAM role (instance profile) tại một thời điểm.

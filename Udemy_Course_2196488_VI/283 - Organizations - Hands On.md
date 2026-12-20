# Bài 283 – AWS Organizations: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Thực hành với **Organizations** – dịch vụ **global** vì liên quan tới việc gom các account. Tôi tạo **hai account mới** (một master, một child) để không dùng account chính; nếu muốn làm theo, hãy tạo hai account mới.

### Tạo organization
Từ account master → **Create organization** → organization được tạo ngay, có **Root OU**, trong đó có account master (gọi là **management account**).

### Thêm account
**Add account** – hai cách:
- **Create account**: nhập tên, email chủ account, và **IAM role** sẽ được tạo trong account đích để organization quản lý.
- **Invite existing account**: nhập email hoặc account ID.

Tôi mời account child bằng email → **Send invitation**. Lời mời **hết hạn sau 2 tuần** nếu không được chấp nhận.

Ở account child: **Organizations → Invitations** → refresh → thấy lời mời. Lưu ý: organization này **bật full features** và **có thể nắm toàn quyền account của bạn** – tham gia organization là chấp nhận bị kiểm soát bởi master. **Accept** → account child đã vào organization; account có thể **rời organization**.

### Tạo OU
Ở master: **AWS accounts** → Root có 2 account. **Actions → Create new OU** trên root: **Dev**, **Test**, **Prod**; trong Prod tạo **HR** và **Finance** – OU **lồng nhau** bao nhiêu cũng được.

**Move** account child vào **Prod → Finance**. Best practice: **để management account ở root OU**.

### Bật Policies
**Policies** có **4 loại**, mặc định tắt:
- **Service control policies** – bật (để giới hạn account con);
- **Backup policies** – triển khai **backup plan toàn organization**;
- **Tag policies** – **chuẩn hóa tag** trên mọi account;
- (loại còn lại: AI services opt-out).
Với đề thi, chủ yếu **SCP**.

### Tạo SCP
SCP mặc định đã có: **FullAWSAccess** (cho mọi account dùng mọi dịch vụ). **Create policy** **DenyAccessS3**: statement chọn dịch vụ **S3**, **All actions**, resource `*`, **Effect: Deny**, Sid `DenyS3` → Create.

### Kế thừa
- Root OU: **FullAWSAccess gắn trực tiếp** → root và mọi con được dùng mọi dịch vụ.
- Prod OU: FullAWSAccess **gắn trực tiếp** + **kế thừa từ root** (bị gắn trùng vì bật SCP sau khi tạo OU).
- Finance: 3 policy (từ Prod, từ root, trực tiếp); account child: **4 lần FullAWSAccess**. Hiểu được khái niệm **kế thừa từ tầng trên**.

Gắn **DenyAccessS3** vào **Finance OU** → account child **kế thừa** từ Finance.

### Kiểm tra
Ở account child, mở **S3 console** → "**không có quyền list bucket**" → không dùng được S3, do policy gắn vào OU. Rất mạnh: dù tôi đang đăng nhập bằng **root user** của account child, vẫn **không truy cập được S3**.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước
```text
1. Master: Create organization (Root OU + management account)
2. Add account: Create mới (có IAM role OrganizationAccountAccessRole) / Invite (hết hạn 2 tuần)
3. Child: Accept invitation (chấp nhận bị org kiểm soát)
4. Tạo OU: Dev, Test, Prod → Prod/HR, Prod/Finance
5. Move account vào OU (giữ management ở Root)
6. Enable policy type: SCP (+ Backup, Tag, AI opt-out)
7. Tạo SCP DenyAccessS3, attach vào Finance OU
8. Child (kể cả root user) không dùng được S3
```

### Các loại policy trong Organizations

| Loại | Mục đích |
|---|---|
| **SCP** | Giới hạn quyền tối đa của account |
| **Backup policy** | Backup plan toàn org |
| **Tag policy** | Chuẩn hóa tag |
| AI services opt-out | Không cho AWS dùng dữ liệu để cải thiện AI |

> 📝 Hiện có thêm **RCP (Resource Control Policies)**, **declarative policies**, **chatbot policies**…

### 💡 Mẹo thi SAA
- **SCP ảnh hưởng cả root user** của member account.
- Account **được tạo** từ org có sẵn role **OrganizationAccountAccessRole** để management account quản trị.

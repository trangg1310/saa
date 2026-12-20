# Bài 304 – AWS CloudHSM

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Đã thấy KMS, giờ xem **CloudHSM**.

- Với **KMS**: AWS quản lý **phần mềm** mã hóa và **kiểm soát key mã hóa**.
- Với **CloudHSM**: AWS **provision phần cứng mã hóa** – thiết bị **HSM (Hardware Security Module)** chuyên dụng – và **bạn tự quản lý hoàn toàn key mã hóa**, không phải AWS → **toàn quyền kiểm soát key**.

### Đặc điểm
- Thiết bị HSM nằm trong cloud AWS nhưng **chống can thiệp (tamper resistant)**, tuân thủ **FIPS 140-2 Level 3** – ai cố truy cập thủ công thiết bị sẽ bị chặn.
- Hỗ trợ key **symmetric** và **asymmetric** → ví dụ lưu được key **SSL/TLS**.
- **Không có free tier**.
- Phải dùng **CloudHSM client software** (khá phức tạp, ngoài phạm vi).
- **Tích hợp Redshift** để dùng CloudHSM cho mã hóa database và quản lý key.
- **Ứng viên rất tốt cho SSE-C** trên S3: bạn tự quản lý key và lưu trong CloudHSM.

### Phân chia trách nhiệm
- AWS **quản lý phần cứng**, còn dịch vụ thì **bạn tự dùng**.
- **IAM permission** dùng để **CRUD HSM cluster** ở mức cao.
- **Phần mềm CloudHSM** dùng để **quản lý key**, **user** và **quyền truy cập key** – khác KMS, nơi mọi thứ quản lý bằng **IAM**.

### High Availability
CloudHSM cluster có thể **HA**, trải **nhiều AZ** – rất quan trọng. Ví dụ hai AZ, một HSM nhân bản từ cái kia; client kết nối tới bất kỳ cái nào.

### Tích hợp CloudHSM với KMS
Muốn dùng CloudHSM **trong suốt** với mã hóa của dịch vụ AWS: trong KMS định nghĩa **KMS Custom Key Store** là **CloudHSM** → có mã hóa CloudHSM cho **EBS, S3, RDS**…
- Tạo CloudHSM cluster → định nghĩa **KMS custom key store** kết nối với cluster.
- Tạo RDS instance có EBS mã hóa bằng KMS → nội bộ, mã hóa KMS **dùng key trong CloudHSM cluster**.
- Lợi ích: (1) thực sự dùng CloudHSM của mình; (2) mọi API call qua KMS tới CloudHSM **được ghi vào CloudTrail**.

### So sánh KMS vs CloudHSM
- **Tenancy**: KMS **multi-tenant**; CloudHSM **single-tenant**.
- **Chuẩn**: cả hai cùng chuẩn (FIPS 140-2 Level 3).
- **Master key**: KMS có 3 loại – **AWS owned, AWS managed, customer managed**; CloudHSM **chỉ customer managed** vì AWS không truy cập được HSM của bạn.
- **Loại key**: KMS – symmetric, asymmetric, digital signing; CloudHSM – symmetric, asymmetric, digital signing **và hashing**.
- **Khả năng truy cập key**: KMS dùng được ở nhiều region (multi-region key); CloudHSM triển khai trong VPC, **chia sẻ qua VPC peering** → có thể truy cập đa region.
- **Tăng tốc mật mã**: KMS không có; CloudHSM có **SSL/TLS acceleration** (ở tầng load balancer) và **Oracle TDE acceleration** cho database Oracle.
- **Truy cập & xác thực**: KMS dùng **IAM**; CloudHSM có **cơ chế bảo mật riêng** quản lý user, quyền, key.
- **HA**: KMS là dịch vụ managed, luôn sẵn sàng; CloudHSM cần **nhiều HSM ở các AZ khác nhau**.
- **Audit**: KMS – **CloudTrail, CloudWatch**; CloudHSM – thêm hỗ trợ **MFA**.
- **Free tier**: KMS **có**; CloudHSM **không**.

---

## 2. Phân tích & tóm tắt kiến thức

### KMS vs CloudHSM (học thuộc)

| | **KMS** | **CloudHSM** |
|---|---|---|
| Tenancy | **Multi-tenant** | **Single-tenant** (phần cứng riêng) |
| Ai quản lý key | AWS (hoặc bạn qua IAM) | **Bạn hoàn toàn** |
| Chuẩn | FIPS 140-2 Level 3 | **FIPS 140-2 Level 3** |
| Loại master key | AWS owned, AWS managed, **customer managed** | **Chỉ customer managed** |
| Loại key | Symmetric, asymmetric, signing | + **hashing** |
| Truy cập & phân quyền | **IAM** | **CloudHSM users** (phần mềm client) |
| Crypto acceleration | ❌ | **SSL/TLS offload**, **Oracle TDE** |
| HA | Managed | **Cluster nhiều AZ** |
| MFA | – | ✅ |
| Free tier | ✅ | ❌ |

### KMS Custom Key Store
```text
EBS / S3 / RDS ─► KMS (Custom Key Store) ─► CloudHSM cluster (multi-AZ)
                  └─ API call ghi vào CloudTrail
```

### 💡 Mẹo thi SAA
- **"Phải tự kiểm soát hoàn toàn key / phần cứng riêng / FIPS 140-2 Level 3 / single-tenant"** → **CloudHSM**.
- **"Dùng HSM riêng nhưng vẫn mã hóa EBS/S3/RDS như bình thường"** → **KMS Custom Key Store + CloudHSM**.
- **"SSE-C với key tự quản lý"**, **"SSL offloading"**, **"Oracle TDE"** → CloudHSM.

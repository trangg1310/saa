# Bài 065 – Mã hóa EBS (EBS Encryption)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Thao tác cuối: **mã hóa EBS volume**.

Khi tạo một **EBS volume được mã hóa**, bạn có ngay:
- **Dữ liệu at rest** (lưu trữ) bên trong volume được mã hóa.
- **Dữ liệu in flight** (đang truyền) giữa instance và volume được mã hóa.
- **Mọi snapshot** đều được mã hóa.
- **Mọi volume tạo từ snapshot** đều được mã hóa.

Mã hóa ở khắp nơi, và toàn bộ cơ chế mã hóa/giải mã được xử lý **trong suốt (transparent)** – bạn không phải làm gì, EC2 và EBS lo phía sau.

Nên dùng mã hóa vì **ảnh hưởng tới độ trễ rất nhỏ**, gần như không có. Mã hóa dùng **key từ KMS** – thuật toán **AES-256**. Khi copy một snapshot chưa mã hóa, có thể bật mã hóa.

### Mã hóa một EBS volume chưa được mã hóa
1. Tạo **EBS snapshot** của volume.
2. **Mã hóa snapshot** bằng chức năng **copy**.
3. **Tạo EBS volume mới** từ snapshot → volume này cũng được mã hóa.
4. **Gắn volume đã mã hóa** vào instance ban đầu.

### Demo trên console
- Tạo volume **1 GB**, **không tick** mã hóa → trạng thái encryption: **Not encrypted**.
- Tạo snapshot từ volume này → snapshot cũng **Not encrypted** (snapshot từ volume chưa mã hóa thì chưa mã hóa).
- Vào **Snapshots** → **Actions → Copy snapshot** → có tùy chọn **Encrypt this snapshot** (cùng Region đích), chọn **KMS key** → Copy.
- Từ snapshot đã mã hóa (Completed) → **Create volume from snapshot** → volume 1 GB, **mã hóa tự động bật** vì snapshot gốc đã mã hóa → Create → volume hiển thị **Encrypted**.

**Đường tắt:** từ **snapshot chưa mã hóa** → **Create volume from snapshot** → **bật mã hóa ngay tại đây**, chọn KMS key → tạo được volume đã mã hóa trực tiếp từ snapshot chưa mã hóa.

**Dọn dẹp:** xóa các snapshot (gõ `delete` để xác nhận) và các EBS volume.

---

## 2. Phân tích & tóm tắt kiến thức

### Khi bật mã hóa EBS
✅ Data at rest · ✅ Data in transit (instance ↔ volume) · ✅ Snapshots · ✅ Volume tạo từ snapshot
→ **Trong suốt**, **độ trễ không đáng kể**, dùng **KMS (AES-256)**.

### Quy trình mã hóa volume chưa mã hóa (hay ra thi)
```
Volume (unencrypted)
   → Create Snapshot (unencrypted)
   → Copy Snapshot + Enable Encryption (KMS)
   → Create Volume from encrypted snapshot (encrypted)
   → Attach vào instance
```
*Đường tắt:* Create volume from unencrypted snapshot **+ bật encryption**.

### Lưu ý
- **Không thể** bật mã hóa trực tiếp trên volume đang có – phải qua snapshot.
- Có thể bật **"EBS encryption by default"** cho cả Region (EC2 → Settings) để mọi volume mới tự mã hóa.
- Chia sẻ snapshot/AMI mã hóa sang tài khoản khác cần chia sẻ cả **KMS key (CMK)** – học ở phần KMS (bài 298).

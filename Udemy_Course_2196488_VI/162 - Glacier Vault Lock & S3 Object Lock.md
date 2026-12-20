# Bài 162 – Glacier Vault Lock & S3 Object Lock

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### S3 Glacier Vault Lock
- Khóa Glacier Vault theo mô hình **WORM – Write Once Read Many** (ghi một lần, đọc nhiều lần).
- Đưa object vào **Glacier Vault**, rồi **khóa** để **không bao giờ sửa hay xóa** được.
- Cách làm: tạo **Vault Lock Policy** cho Glacier, rồi **khóa chính policy đó** để không ai sửa sau này.
- Một khi đã đặt và khóa Vault Lock Policy, **không ai thay đổi hay xóa được** – rất hữu ích cho **compliance** và **lưu giữ dữ liệu (data retention)**.
- Object đã vào vault có Vault Lock Policy thì **không bao giờ bị xóa** – **kể cả administrator hay AWS**.

### S3 Object Lock
Tương tự cho S3 bucket nhưng phức tạp hơn.
- Phải **bật versioning** trước.
- Cũng theo mô hình **WORM**, nhưng **không phải khóa ở cấp toàn bucket** – khóa được **từng object** trong bucket.
- Mục đích: **chặn xóa một object version cụ thể** trong **một khoảng thời gian**.

**Hai retention mode:**
- **Compliance mode** (giống Glacier Vault Lock):
  - Object version **không thể bị ghi đè hay xóa** bởi **bất kỳ user nào, kể cả root**.
  - **Retention mode không thể đổi**, **retention period không thể rút ngắn**.
  - → Khi cần **tuân thủ cực kỳ nghiêm ngặt**.
- **Governance mode** (linh hoạt hơn):
  - **Phần lớn user** không ghi đè/xóa được object version hay sửa lock setting.
  - Nhưng **một số user (admin)** có **quyền đặc biệt qua IAM** có thể **đổi retention** hoặc **xóa object** trực tiếp.

→ Compliance **rất nghiêm ngặt**, Governance **dễ hơn** – admin có một số quyền.

**Retention Period:** cả hai mode đều phải đặt **thời gian lưu giữ** – bảo vệ object trong **khoảng thời gian cố định**; có thể **gia hạn (extend)**.

**Legal Hold:**
- **Bảo vệ object vô thời hạn**, **độc lập với retention period**.
- Ví dụ: object rất quan trọng, cần dùng trong **vụ kiện** → đặt **legal hold** → object được bảo vệ **mãi mãi**, bất kể retention mode/period trước đó.
- User có quyền IAM **`s3:PutObjectLegalHold`** có thể **đặt hoặc gỡ** legal hold. Khi cuộc điều tra pháp lý kết thúc → gỡ bằng quyền đó.

---

## 2. Tóm tắt kiến thức

| | **Glacier Vault Lock** | **S3 Object Lock** |
|---|---|---|
| Mô hình | **WORM** | **WORM** |
| Phạm vi | **Vault** (policy được khóa) | **Từng object version** |
| Điều kiện | — | **Versioning bật** |
| Xóa được? | **Không ai**, kể cả admin/AWS | Tùy mode |

### S3 Object Lock – các chế độ
| | **Compliance** | **Governance** | **Legal Hold** |
|---|---|---|---|
| Ai xóa/ghi đè được | **Không ai (kể cả root)** | Admin có **quyền IAM đặc biệt** | Không ai, đến khi gỡ hold |
| Đổi mode / rút ngắn | ❌ | Admin được | — |
| Thời hạn | Retention period | Retention period | **Vô thời hạn** |
| Quyền điều khiển | — | IAM (bypass governance) | **`s3:PutObjectLegalHold`** |

### Mẹo thi SAA
- "Dữ liệu không ai được xóa/sửa, kể cả root, vì quy định" → **Compliance mode** / **Glacier Vault Lock**.
- "Chống xóa nhưng admin vẫn có thể ngoại lệ" → **Governance mode**.
- "Giữ object vô thời hạn cho vụ kiện" → **Legal Hold**.

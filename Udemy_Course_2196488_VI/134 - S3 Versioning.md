# Bài 134 – S3 Versioning

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Ta đã tạo website, nhưng muốn **cập nhật an toàn** → dùng **versioning** cho file trong S3.

- Versioning là thiết lập bật **ở cấp bucket**.
- Khi user upload file → tạo một **version** của file tại key đó.
- Upload lại **cùng key** (ghi đè) → thay vì mất bản cũ, tạo **version 2**, rồi **version 3**…

**Best practice: bật versioning cho bucket.** Lý do:
- **Bảo vệ khỏi xóa nhầm**: khi xóa file, thực chất chỉ thêm một **delete marker** → có thể **khôi phục** các version trước.
- **Dễ dàng rollback** về version trước – vd. muốn quay về trạng thái 2 ngày trước.

**Lưu ý:**
- File **chưa có version trước khi bật versioning** sẽ có version **`null`**.
- **Tạm dừng (suspend)** versioning **không xóa** các version trước → thao tác an toàn.

---

## 2. Tóm tắt kiến thức

| Điểm | Chi tiết |
|---|---|
| Cấp | **Bucket** |
| Ghi đè cùng key | Tạo **version mới** (1, 2, 3…) |
| Xóa (không chỉ định version) | Thêm **delete marker** – khôi phục được |
| Xóa version cụ thể | **Xóa vĩnh viễn** |
| File trước khi bật | Version **`null`** |
| Suspend | **Không xóa** version cũ |
| Tắt hẳn? | Không thể quay về "unversioned", chỉ **suspend** |

### Mẹo thi SAA
- "Chống xóa nhầm / ghi đè nhầm, khôi phục version cũ" → **Versioning**.
- Versioning là **điều kiện bắt buộc** cho **Replication** (CRR/SRR) và **MFA Delete**, **Object Lock**.
- Kết hợp **Lifecycle rules** để xóa/chuyển version cũ, tránh tốn chi phí lưu trữ.

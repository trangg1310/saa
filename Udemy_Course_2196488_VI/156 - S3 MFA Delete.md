# Bài 156 – S3 MFA Delete

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**MFA Delete** là tính năng bảo mật. **MFA (multi-factor authentication)** buộc user tạo **mã trên một thiết bị** – vd. điện thoại với Google Authenticator, hoặc thiết bị MFA phần cứng – và phải **nhập mã đó vào S3** trước khi thực hiện **thao tác quan trọng**.

**MFA bắt buộc khi:**
- **Xóa vĩnh viễn một object version** → bảo vệ chống xóa vĩnh viễn.
- **Tạm dừng (suspend) Versioning** trên bucket.
(Cả hai đều mang tính **phá hủy**.)

**MFA KHÔNG bắt buộc khi:**
- **Bật Versioning**.
- **Liệt kê các version đã xóa**.
(Không nguy hiểm.)

**Điều kiện:**
- Phải **bật Versioning** trước (vì MFA Delete liên quan tới versioning).
- **Chỉ chủ bucket – root account** mới **bật/tắt** được MFA Delete. Khá phức tạp vì không nên dùng root nhiều (xem hands-on).

→ MFA Delete là **lớp bảo vệ thêm** chống **xóa vĩnh viễn** các object version.

---

## 2. Tóm tắt kiến thức

| Thao tác | Cần MFA? |
|---|---|
| **Xóa vĩnh viễn object version** | ✅ |
| **Suspend versioning** | ✅ |
| Bật versioning | ❌ |
| List deleted versions | ❌ |

| Điều kiện | Chi tiết |
|---|---|
| Versioning | **Bắt buộc bật** |
| Ai bật/tắt | **Chỉ root account** (chủ bucket) |
| Cách bật | **CLI/API** (không qua console) |

### Mẹo thi SAA
- "Ngăn **xóa vĩnh viễn** object version, kể cả admin" → **MFA Delete**.
- "Ai bật được MFA Delete?" → **Root account** (+ versioning bật).

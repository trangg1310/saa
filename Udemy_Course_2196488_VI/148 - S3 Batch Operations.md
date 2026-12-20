# Bài 148 – S3 Batch Operations

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**S3 Batch Operations** cho phép thực hiện **thao tác hàng loạt** trên **object S3 đã có** chỉ với **một request**.

**Use cases:**
- **Sửa metadata và properties** của nhiều object cùng lúc.
- **Copy object** giữa các bucket theo lô.
- **Mã hóa mọi object chưa được mã hóa** trong bucket (**có thể ra thi**).
- **Sửa ACL** hoặc **tags**.
- **Restore** nhiều object cùng lúc từ **S3 Glacier**.
- **Gọi Lambda function** để thực hiện **hành động tùy chỉnh** trên từng object.

Một **job** gồm: **danh sách object**, **hành động** cần làm, và **tham số tùy chọn**.

**Vì sao không tự viết script?** S3 Batch Operations có:
- **Quản lý retry**,
- **Theo dõi tiến độ**,
- **Gửi thông báo hoàn tất**,
- **Tạo báo cáo**…

**Tạo danh sách object cho batch:**
- Dùng **S3 Inventory** để lấy danh sách object trong bucket.
- Dùng **Athena** để **truy vấn và lọc** danh sách đó.
- Truyền danh sách đã lọc + thao tác + tham số vào S3 Batch → S3 Batch xử lý các object.

**Use case chính:** dùng **S3 Inventory** tìm mọi **object chưa mã hóa** → **mã hóa tất cả một lần** bằng **S3 Batch Operations**.

---

## 2. Tóm tắt kiến thức

```
S3 Inventory (liệt kê object) → Athena (lọc) → S3 Batch Operations (action + params) → xử lý object
```

| Thao tác hỗ trợ | Ví dụ |
|---|---|
| Copy | Giữa các bucket |
| Encrypt | **Mã hóa object chưa mã hóa** |
| Metadata / Tags / ACL | Sửa hàng loạt |
| Restore | Từ **Glacier** |
| Invoke Lambda | Hành động tùy chỉnh |
| (Replicate) | **Batch Replication** object có sẵn (bài 137) |

### Mẹo thi SAA
- "Mã hóa toàn bộ object hiện có chưa mã hóa" → **S3 Inventory + S3 Batch Operations**.
- Ưu điểm so với script: **retry, theo dõi tiến độ, báo cáo, thông báo**.

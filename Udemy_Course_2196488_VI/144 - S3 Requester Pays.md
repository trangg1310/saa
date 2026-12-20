# Bài 144 – S3 Requester Pays

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tính năng có thể ra thi: **S3 Requester Pays** – tên đã nói lên tất cả.

**Thông thường:** **chủ bucket trả** toàn bộ chi phí **lưu trữ** S3 và **chi phí truyền dữ liệu** liên quan tới bucket. Ví dụ: một requester (user) tải file từ bucket → **phí mạng** cũng tính cho **chủ bucket**.

**Với Requester Pays:** khi có nhiều file lớn và khách hàng muốn tải về, bật **Requester Pays bucket** → **người yêu cầu (requester)** trả **phí tải dữ liệu** thay cho chủ bucket.
- Chủ bucket **vẫn trả phí lưu trữ**.
- Requester trả **phí mạng** của lượt tải.
- Rất hữu ích khi **chia sẻ bộ dữ liệu lớn** với tài khoản khác.
- Requester **không được ẩn danh (anonymous)** – phải **được xác thực trên AWS**, để AWS biết **tính tiền ai** cho lượt tải đó.

---

## 2. Tóm tắt kiến thức

| | Bucket thường | **Requester Pays** |
|---|---|---|
| Phí lưu trữ | Chủ bucket | Chủ bucket |
| Phí request & truyền dữ liệu | Chủ bucket | **Requester** |
| Điều kiện | — | Requester **phải xác thực AWS** (không anonymous) |

### Mẹo thi SAA
- "Chia sẻ dataset lớn, muốn **bên tải về chịu phí**" → **Requester Pays**.

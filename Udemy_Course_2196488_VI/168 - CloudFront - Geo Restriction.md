# Bài 168 – CloudFront: Geo Restriction

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Geo restriction** cho phép giới hạn ai truy cập distribution dựa trên **quốc gia** họ truy cập từ đó.
- **Allowlist**: danh sách **quốc gia được phép**.
- **Blocklist**: danh sách **quốc gia bị cấm**.
- Quốc gia được xác định bằng **cơ sở dữ liệu Geo-IP của bên thứ ba**, đối chiếu IP user với quốc gia.
- **Use case**: **luật bản quyền (copyright)** – kiểm soát quyền truy cập nội dung.

### Demo
Muốn dùng geo restriction phải **đổi plan**: Free plan ghi có "geographic traffic blocking" nhưng tùy chọn **chưa khả dụng**; cần chuyển sang **Pay as you go**, nhưng việc đổi cũng chưa khả dụng ngay (giao diện đang cập nhật chậm).

Giảng viên tạo một distribution khác loại **Pay as you go** → tab **Security** → **CloudFront geographic restrictions** → **Edit** → chọn **Allow list** hoặc **Block list** → chọn quốc gia (vd. chặn 2 nước) → Save changes.

Có lẽ sau này Free plan sẽ có đủ tùy chọn trong Security. Hiện tại: chọn **paid plan** hoặc **pay as you go** để dùng các tùy chọn bảo mật này.

---

## 2. Tóm tắt kiến thức

| Đặc điểm | Chi tiết |
|---|---|
| Kiểu | **Allowlist** / **Blocklist** theo quốc gia |
| Xác định quốc gia | **Third-party Geo-IP database** |
| Use case | **Copyright laws**, cấp phép nội dung theo quốc gia |
| Cấu hình | Distribution → Security → Geographic restrictions |

### Mẹo thi SAA
- "Chỉ cho phép xem nội dung ở một số quốc gia (bản quyền)" → **CloudFront Geo Restriction**.
- Phân biệt: Route 53 **Geolocation routing** là định tuyến DNS theo vị trí, không phải chặn truy cập.

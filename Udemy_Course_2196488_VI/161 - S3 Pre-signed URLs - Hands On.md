# Bài 161 – Thực hành S3 Pre-signed URLs

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Lấy một bucket **không public**, chọn `coffee.jpg`.
- Bấm **Object URL** → **Access Denied** – public URL không chạy vì bucket không public.
- Bấm **Open** → mở tab mới và **thấy ảnh**. Vì phần đầu URL giống nhau, nhưng phía sau là **pre-signed URL** – được ký bằng **credentials của bạn** nên truy cập được.

### Tạo pre-signed URL cho người khác
Hai cách: **CLI**, hoặc **từ console**:
- **Object actions** → **Share with a presigned URL**.
- Thông báo: **ai có URL đều truy cập được object cho tới khi hết hạn**, kể cả khi bucket và object là private.
- Chọn thời hạn theo **phút** hoặc **giờ** – vd. **5 phút** → **Create presigned URL**.
- URL được tạo, chia sẻ cho bất kỳ ai → họ dán vào trình duyệt là **xem được ảnh**.

Rất tiện để **chia sẻ nhanh** file trong bucket, và URL **hết hạn** để bảo mật tối đa.

---

## 2. Tóm tắt

| Cách | Thao tác |
|---|---|
| Console | Object → **Object actions → Share with a presigned URL** → chọn thời hạn (≤ 12h) |
| CLI | `aws s3 presign s3://bucket/coffee.jpg --expires-in 300 --region eu-west-1` (≤ 7 ngày) |

💡 Nút **Open** trong console thực chất cũng dùng pre-signed URL với credentials của bạn.

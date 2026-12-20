# Bài 158 – S3 Access Logs

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Vì mục đích **audit**, có thể muốn **ghi log mọi truy cập** vào S3 bucket.
- **Mọi request** tới bucket, từ **bất kỳ tài khoản nào**, **được phép hay bị từ chối**, đều được ghi thành **file vào một S3 bucket khác**.
- Dữ liệu này sau đó có thể **phân tích** bằng công cụ như **Amazon Athena**.
- **Bucket đích (logging bucket) phải cùng AWS Region**.

**Cơ chế:** request tới bucket → bật **access logs** → mọi request được ghi vào **logging bucket**. Log có **định dạng cụ thể** (xem tài liệu AWS về log format).

### ⚠️ Cảnh báo
**Tuyệt đối không** đặt **logging bucket trùng với bucket đang được giám sát** → tạo **vòng lặp ghi log (logging loop)** vô hạn → bucket **phình to theo cấp số nhân**: PutObject vào bucket → ghi log vào chính nó → lại ghi log → … → tốn **rất nhiều tiền**. Đừng thử!

---

## 2. Tóm tắt kiến thức

| Điểm | Chi tiết |
|---|---|
| Ghi lại | **Mọi request** (authorized & denied, mọi account) |
| Lưu ở | **Bucket khác**, **cùng Region** |
| Phân tích | **Amazon Athena** |
| Cấm | Logging bucket **= bucket được giám sát** (logging loop) |

### Mẹo thi SAA
- "Audit mọi request tới bucket" → **S3 Server Access Logs** (+ Athena).
- Phân biệt: **CloudTrail** ghi API call (management events / data events) – học sau.

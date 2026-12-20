# Bài 142 – S3 Lifecycle Rules (kèm S3 Analytics)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Chuyển object giữa các storage class
Có thể chuyển (transition) object giữa các class theo sơ đồ: **Standard → Standard-IA → Intelligent-Tiering → One Zone-IA → Glacier Flexible Retrieval / Deep Archive**… (sơ đồ thể hiện mọi khả năng chuyển hợp lệ).
- Biết object **ít được truy cập** → chuyển sang **Standard-IA**.
- Biết sẽ **archive** → chuyển sang **Glacier** hoặc **Deep Archive**.

Có thể chuyển thủ công, nhưng **tự động hóa bằng Lifecycle Rules**.

### Thành phần của Lifecycle Rules
- **Transition Actions**: chuyển object sang storage class khác. Ví dụ: sang **Standard-IA 60 ngày sau khi tạo**; sang **Glacier sau 6 tháng** để archive.
- **Expiration Actions**: **xóa (expire)** object sau một thời gian. Ví dụ:
  - **Access log** xóa sau **365 ngày**.
  - **Xóa các version cũ** (nếu bật versioning).
  - **Xóa multi-part upload chưa hoàn tất** – vd. quá **2 tuần** (lẽ ra đã upload xong).
- Áp dụng cho **cả bucket**, hoặc theo **prefix** (đường dẫn cụ thể).
- Áp dụng theo **object tags** – vd. chỉ cho `Department: Finance`.

### Tình huống 1 (dạng câu hỏi thi)
Ứng dụng trên EC2 tạo **thumbnail** cho ảnh profile upload lên S3. Thumbnail **tạo lại được dễ dàng**, chỉ cần giữ **60 ngày**. Ảnh gốc cần **truy xuất ngay** trong 60 ngày, sau đó user **chấp nhận chờ tới 6 giờ**. Thiết kế thế nào?
- **Ảnh gốc**: **Standard**, lifecycle chuyển sang **Glacier** sau **60 ngày**.
- **Thumbnail** (dùng **prefix** để phân biệt với ảnh gốc): **One Zone-IA** (ít truy cập, tạo lại được), lifecycle **expire/xóa sau 60 ngày**.

### Tình huống 2
Quy định công ty: khôi phục được **object bị xóa ngay lập tức trong 30 ngày** (hiếm khi xảy ra). Sau đó, **tới 365 ngày**, object bị xóa phải khôi phục được **trong 48 giờ**.
- **Bật S3 Versioning** → object bị xóa thực chất bị **delete marker** che đi → khôi phục được.
- Rule chuyển **non-current versions** (các version không phải mới nhất) sang **Standard-IA**.
- Sau đó chuyển non-current versions sang **Glacier Deep Archive** để lưu trữ.

### Amazon S3 Analytics – xác định số ngày tối ưu
- Làm sao biết **số ngày tối ưu** để chuyển object? → **S3 Analytics**.
- Đưa ra **khuyến nghị** cho **Standard** và **Standard-IA** – **không hỗ trợ One Zone-IA hay Glacier**.
- Chạy trên bucket, tạo **báo cáo CSV** gồm khuyến nghị và thống kê.
- Báo cáo **cập nhật hằng ngày**; mất **24–48 giờ** mới bắt đầu có dữ liệu phân tích.
- Là bước đầu tốt để **xây dựng hoặc cải thiện** lifecycle rules.

---

## 2. Tóm tắt kiến thức

| Loại action | Ví dụ |
|---|---|
| **Transition** | Standard → Standard-IA (60 ngày) → Glacier (6 tháng) |
| **Expiration** | Xóa log sau 365 ngày; xóa **old versions**; xóa **incomplete multi-part uploads** |
| Phạm vi | Toàn bucket, **prefix**, **object tags** |

### Giải mẫu tình huống
| Yêu cầu | Giải pháp |
|---|---|
| Ảnh gốc: tức thì 60 ngày, sau đó chờ ≤ 6h | **Standard → Glacier** (60 ngày) |
| Thumbnail tạo lại được, giữ 60 ngày | **One Zone-IA + expire 60 ngày** |
| Khôi phục xóa tức thì 30 ngày, ≤ 48h tới 365 ngày | **Versioning** + non-current → **Standard-IA** → **Deep Archive** |

### S3 Analytics
Khuyến nghị cho **Standard & Standard-IA** · báo cáo **CSV** · cập nhật **hằng ngày** · có dữ liệu sau **24–48h**.

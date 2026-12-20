# Bài 261 – Tổng quan Amazon Personalize

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tiếp theo là **Amazon Personalize** – dịch vụ machine learning **fully managed** để xây ứng dụng có **gợi ý cá nhân hóa thời gian thực (real-time personalized recommendations)**.

**Gợi ý là gì?** Ví dụ **gợi ý sản phẩm cá nhân hóa**, **xếp hạng lại (re-ranking)**, **marketing trực tiếp tùy biến**. Ví dụ người dùng đã mua nhiều dụng cụ làm vườn, bạn muốn gợi ý món tiếp theo nên mua dựa trên dịch vụ cá nhân hóa.

Đây là **cùng công nghệ Amazon.com dùng**: khi mua sắm trên Amazon.com, sau vài sản phẩm, Amazon bắt đầu gợi ý sản phẩm cùng loại hoặc loại hoàn toàn khác dựa trên cách bạn tìm kiếm, mua sắm, sở thích… Personalize là cách dùng công nghệ này trong AWS.

### Cách hoạt động
- Đọc **dữ liệu đầu vào từ Amazon S3**, ví dụ **tương tác của người dùng**;
- Hoặc dùng **Amazon Personalize API** để **tích hợp dữ liệu real-time**;
- Personalize expose một **API cá nhân hóa tùy biến** cho **website, ứng dụng, ứng dụng mobile**;
- Cũng có thể gửi **SMS hoặc email** cá nhân hóa.
- **Mất vài ngày, không phải vài tháng** để dựng mô hình. **Không cần tự build, train, deploy** giải pháp ML – dùng luôn như gói có sẵn.

**Use case:** **cửa hàng bán lẻ**, **media và giải trí**.

Với đề thi: hễ thấy **dịch vụ ML để xây gợi ý / gợi ý cá nhân hóa** → nghĩ **Amazon Personalize**.

---

## 2. Phân tích & tóm tắt kiến thức

| Thuộc tính | Giá trị |
|---|---|
| Chức năng | **Real-time personalized recommendations** |
| Công nghệ | Giống **Amazon.com** |
| Đầu vào | **S3** (lịch sử tương tác) + **Personalize API** (real-time events) |
| Đầu ra | API gợi ý cho web/mobile, SMS, email |
| Thời gian triển khai | **Vài ngày** |
| Use case | Bán lẻ, media & giải trí |

### 💡 Mẹo thi SAA
- **"Gợi ý sản phẩm / nội dung cá nhân hóa"** → **Personalize** (không phải SageMaker nếu đề nhấn mạnh "không cần chuyên môn ML").

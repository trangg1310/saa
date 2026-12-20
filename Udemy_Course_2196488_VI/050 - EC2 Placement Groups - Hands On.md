# Bài 050 – Thực hành EC2 Placement Groups

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Thực hành placement groups. Menu trái → kéo xuống **Network & Security → Placement Groups** → **Create placement group**.

1. **my-high-performance-group** – strategy **Cluster**, vì muốn instance ở rất gần nhau để có năng lực mạng tối đa.
2. **my-critical-group** – strategy **Spread**, vì muốn instance phân tán nhiều nhất có thể. **Spread level**: **Rack** (mặc định) hoặc **Host** (chỉ dùng cho **Outposts** – ta không dùng). Chọn Rack – đây là cái cần biết.
3. **my-distributed-group** – strategy **Partition**, chọn số partition từ **1 đến 7**, ví dụ **4** → Create.

Ba group đã được tạo. Để khởi chạy instance trong một group: **Launch instances** → kéo xuống cuối **Advanced details** → trường **Placement group name** → chọn my-critical-group, my-distributed-group hoặc my-high-performance-group tùy chiến lược.

Bài ngắn, nhưng giờ bạn đã biết các tùy chọn nằm ở đâu.

---

## 2. Tóm tắt

| Tên group | Strategy | Tùy chọn |
|---|---|---|
| my-high-performance-group | **Cluster** | — |
| my-critical-group | **Spread** | Spread level: **Rack** (Host chỉ cho Outposts) |
| my-distributed-group | **Partition** | Số partition: 1–7 (vd. 4) |

- Gán instance vào group: **Launch instance → Advanced details → Placement group name**.
- Placement group **miễn phí** – có thể để lại hoặc xóa.
- Lưu ý thực tế: Cluster nên dùng **cùng instance type** và khởi chạy **cùng lúc** để tránh lỗi *insufficient capacity*.

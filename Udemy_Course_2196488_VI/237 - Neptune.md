# Bài 237 – Amazon Neptune

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Neptune** – **database graph được quản lý hoàn toàn**.

### Graph dataset là gì
Ví dụ quen thuộc: **mạng xã hội**. Người ta kết bạn, like, kết nối, đọc, bình luận… Người dùng có bạn bè, bài viết có bình luận, bình luận có lượt like từ người dùng, người dùng chia sẻ và like bài viết. Tất cả **liên kết với nhau** → tạo thành **đồ thị (graph)**. Vì thế Neptune là lựa chọn tuyệt vời cho dữ liệu graph.

### Đặc điểm
- **Nhân bản qua 3 AZ**, tới **15 read replica**.
- Xây dựng và chạy ứng dụng với dữ liệu **kết nối dày đặc** như mạng xã hội; Neptune **tối ưu cho query phức tạp** trên graph.
- Lưu tới **hàng tỷ quan hệ** và query graph với **độ trễ mili-giây**.
- **High availability** với nhân bản qua nhiều AZ.
- Tuyệt vời để lưu **knowledge graph** – ví dụ **Wikipedia** là một knowledge graph vì mọi bài viết liên kết với nhau.
- Use case: **phát hiện gian lận (fraud detection)**, **recommendation engine**, **mạng xã hội**.

Trong đề: thấy gì liên quan tới **graph database** → nghĩ ngay **Neptune**.

### Neptune Streams
**Chuỗi dữ liệu có thứ tự, thời gian thực** cho **mọi thay đổi** trong dữ liệu graph. Khi ứng dụng ghi vào Neptune, thay đổi **có ngay** trong Neptune Stream.
- **Không trùng lặp**, **thứ tự nghiêm ngặt**.
- Ghi vào graph → vào Neptune cluster và cả Neptune Stream.
- Dữ liệu stream truy cập qua **HTTP REST API** → ứng dụng đọc stream lấy mọi thay đổi theo thời gian thực.

Use case của Neptune Streams:
- **Gửi thông báo** khi dữ liệu graph thay đổi;
- **Đồng bộ dữ liệu** sang kho khác: **S3, OpenSearch, ElastiCache**…;
- **Nhân bản dữ liệu qua nhiều region**: đọc mọi thay đổi trong stream rồi ghi lại vào Neptune cluster đích.

---

## 2. Phân tích & tóm tắt kiến thức

### Neptune trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Loại | **Graph database** |
| HA | **3 AZ**, tới **15 read replicas** |
| Quy mô | **Hàng tỷ quan hệ**, query **ms** |
| Use case | **Social network**, **knowledge graph** (Wikipedia), **fraud detection**, **recommendation** |
| Ngôn ngữ query | Gremlin, openCypher, SPARQL |

### Neptune Streams

| Thuộc tính | Chi tiết |
|---|---|
| Nội dung | Mọi thay đổi trên graph, **real-time** |
| Đảm bảo | **Không trùng**, **thứ tự nghiêm ngặt** |
| Truy cập | **HTTP REST API** |
| Dùng để | Thông báo, **đồng bộ sang S3/OpenSearch/ElastiCache**, **nhân bản cross-region** |

### Ví dụ graph mạng xã hội
```text
(User A) ─FRIEND─ (User B)
   │                 │
 POSTED            LIKED
   ▼                 ▼
 (Post 1) ◄─ON─ (Comment) ◄─LIKED─ (User C)
```

### 💡 Mẹo thi SAA
- **"Graph", "relationships", "social network", "fraud ring", "recommendation dựa trên quan hệ"** → **Neptune**.
- **Đồng bộ thay đổi của Neptune sang OpenSearch/S3** → **Neptune Streams**.

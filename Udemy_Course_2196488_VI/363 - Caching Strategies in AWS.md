# Bài 363 – Chiến lược caching trên AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về các chiến lược caching trên AWS và hệ quả của chúng. Kiến trúc mẫu (của bạn có thể khác rất nhiều):
- **Route động**: **CloudFront** → **API Gateway** → **logic ứng dụng** (EC2 hoặc Lambda) → **database**; có thể dùng **cache nội bộ** như **Redis, Memcached, DAX**.
- **Route tĩnh**: client → **CloudFront** → lấy dữ liệu từ **S3**.

### CloudFront – caching ở edge
- Cache **càng gần người dùng càng tốt**. Bật cache, người dùng **trúng cache** → phản hồi **ngay lập tức**, rất nhanh.
- Nhưng vì ở edge, có khả năng backend **đã thay đổi** và cache **bị lỗi thời**. Dùng **TTL** để cache được làm mới thường xuyên, lấy dữ liệu mới từ backend.
- Phải **cân bằng** giữa cache bao nhiêu ở edge và bao nhiêu ở logic ứng dụng.

### API Gateway – caching theo region
- API Gateway cũng có caching, **không nhất thiết** dùng với CloudFront.
- API Gateway là dịch vụ **regional** → cache **theo region** → vẫn có **độ trễ mạng** giữa client và API Gateway khi trúng cache.

### Logic ứng dụng – cache dùng chung
- Logic ứng dụng thường không tự cache, mà dùng cache như **Redis, Memcached**, hoặc **DAX** nếu dùng DynamoDB.
- Không muốn liên tục gọi database (không có khả năng caching). Kết quả của **query thường xuyên** hoặc **query phức tạp** được lưu vào **cache dùng chung** mà logic ứng dụng truy cập dễ hơn.
- Lợi ích: **giảm áp lực lên database**, **tăng read capacity**.

### Không có cache ở database/S3
Database, S3… **không có caching**. Càng đi sâu dọc chuỗi, càng có **chi phí tính toán** và **độ trễ**.

### Kết luận
Không có cách đúng/sai. Tất cả phụ thuộc mục tiêu và cách bạn muốn ứng dụng hoạt động. Câu hỏi cần trả lời:
- Cache **ở đâu**?
- Cache **thế nào**?
- Cache **bao lâu**?
- Chấp nhận **độ trễ** (dữ liệu cũ) tới đâu?
- **Nội dung nào** thực sự nên cache?

---

## 2. Phân tích & tóm tắt kiến thức

### Các lớp cache
```text
Client ─► [CloudFront: Edge cache, TTL] ─► [API Gateway: Regional cache] ─► [App: EC2/Lambda]
                                                                              │
                                                       [Redis/Memcached/DAX: shared cache]
                                                                              │
                                                                         [Database] (không cache)
Static:  Client ─► [CloudFront] ─► S3
```

| Lớp | Phạm vi | Lợi ích | Rủi ro |
|---|---|---|---|
| **CloudFront** | **Edge** (gần user nhất) | Latency thấp nhất, giảm tải origin | **Dữ liệu cũ** → TTL, invalidation |
| **API Gateway cache** | **Regional** | Giảm gọi backend | Vẫn có latency tới region |
| **ElastiCache / DAX** | Trong VPC | **Giảm tải DB**, tăng read capacity | Đồng bộ cache–DB (lazy loading / write-through) |
| **Database / S3** | – | – | Không có cache |

### Quy tắc
- Cache càng **gần user** → càng **nhanh**, nhưng càng **khó giữ tươi**.
- Cache càng **gần DB** → dữ liệu **tươi hơn** nhưng latency/chi phí tính toán cao hơn.

### 💡 Mẹo thi SAA
- **"Giảm latency nội dung tĩnh/động cho user toàn cầu"** → **CloudFront**.
- **"DynamoDB đọc micro-giây"** → **DAX**.
- **"Giảm tải RDS cho query lặp lại"** → **ElastiCache**.
- **"Cache response REST API theo stage"** → **API Gateway caching**.

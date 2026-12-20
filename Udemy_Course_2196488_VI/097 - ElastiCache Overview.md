# Bài 097 – Tổng quan Amazon ElastiCache

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giống như RDS cho database quan hệ được quản lý, **ElastiCache** cung cấp **Redis** hoặc **Memcached** được quản lý – các công nghệ **cache**.

### Cache là gì?
- **Database in-memory** với **hiệu năng rất cao** và **độ trễ thấp**.
- Giúp **giảm tải cho database** với workload **đọc nhiều (read-intensive)**: các truy vấn phổ biến được cache lại → không phải truy vấn database mỗi lần.
- Giúp **ứng dụng stateless** bằng cách đặt **trạng thái (state)** của ứng dụng vào ElastiCache.
- Lợi ích như RDS: AWS lo **bảo trì OS, patching, tối ưu, setup, cấu hình, giám sát, khôi phục lỗi và backup**.
- ⚠️ Dùng ElastiCache **đòi hỏi sửa code ứng dụng khá nhiều** – không phải bật lên là có cache. Ứng dụng phải truy vấn cache trước/sau khi truy vấn database (các chiến lược xem sau).

### Kiến trúc 1 – DB Cache
- Ứng dụng hỏi **ElastiCache** trước xem truy vấn đã có chưa:
  - Có → **cache hit** → lấy kết quả ngay từ ElastiCache, **tiết kiệm một lượt** truy vấn database.
  - Không → **cache miss** → đọc từ **database (RDS)**, rồi **ghi kết quả vào cache** để lần sau (ứng dụng/instance khác) truy vấn tương tự sẽ là cache hit.
- Giảm tải cho RDS.
- Vì lưu dữ liệu trong cache nên cần **chiến lược vô hiệu hóa cache (cache invalidation)** để đảm bảo chỉ dùng dữ liệu mới nhất – đây là **khó khăn lớn nhất** của caching.

### Kiến trúc 2 – User Session Store
- User **đăng nhập** vào một instance ứng dụng → ứng dụng **ghi session** vào ElastiCache.
- User bị chuyển sang **instance khác** → instance đó **lấy session từ ElastiCache** → user **vẫn đăng nhập**, không phải đăng nhập lại.
- → Ứng dụng trở thành **stateless**.

### Redis vs Memcached
**Redis:**
- **Multi-AZ** với **auto-failover**.
- **Read replicas** để mở rộng đọc và **high availability**.
- **Độ bền dữ liệu** với **AOF persistence**.
- Tính năng **backup và restore**.
- Hỗ trợ **Sets** và **Sorted Sets** – tạo **leaderboard** rất hay.
- Hình dung: một node Redis được **sao chép (replicate)** sang node khác.

**Memcached:**
- **Nhiều node** để **phân vùng dữ liệu (sharding)**.
- **Không có high availability**, **không replication** (có thể khác với bản serverless).
- **Không bền vững (non-persistent)** – gặp sự cố có thể **mất toàn bộ cache**.
- **Backup & restore chỉ có ở bản Serverless**, không có ở bản tự quản lý.
- Kiến trúc **đa luồng (multi-threaded)** – tốt cho hiệu năng.
- Hình dung: nhiều node cạnh nhau, **chia nhau** dữ liệu (sharding).

Đề thi có thể không hỏi nhiều về chọn Redis hay Memcached, nhưng nên biết để tham chiếu theo use case.

---

## 2. Tóm tắt kiến thức

| | **Redis** | **Memcached** |
|---|---|---|
| HA | **Multi-AZ, auto-failover** | ❌ |
| Replication | **Read replicas** | ❌ |
| Phân vùng | (Cluster mode) | **Sharding** nhiều node |
| Bền vững | **AOF persistence** | ❌ Non-persistent |
| Backup/restore | ✅ | Chỉ **Serverless** |
| Cấu trúc dữ liệu | **Sets, Sorted Sets** (leaderboard) | Đơn giản (key-value) |
| Kiến trúc | — | **Multi-threaded** |

### Mẹo thi SAA
- "Giảm tải đọc cho RDS" → **ElastiCache** (cần sửa code).
- "Ứng dụng stateless, lưu session" → **ElastiCache** (hoặc DynamoDB).
- "Cần HA, replication, persistence, backup" → **Redis**.
- "Đơn giản, đa luồng, sharding, chấp nhận mất cache" → **Memcached**.

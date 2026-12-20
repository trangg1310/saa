# Bài 233 – Tóm tắt Amazon ElastiCache

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Ta đã học ElastiCache, giờ tóm tắt nhanh.

- ElastiCache là **Redis hoặc Memcached được quản lý** – giống RDS nhưng cho công nghệ **cache**.
- **Cache** là **kho dữ liệu in-memory**, cho độ trễ đọc **dưới 1 mili-giây**.
- Phải **provision loại instance** cho cache.
- Với **Redis**: hỗ trợ **Clustering**, **Multi-AZ**, **Read Replicas** cho **sharding**.
- **Bảo mật**: **IAM**, **security group**, mã hóa **at-rest bằng KMS**, và **Redis AUTH** cho Redis.
- Có tính năng tương tự RDS cho **backup, snapshot, point-in-time restore**.
- **Bảo trì được quản lý và lên lịch**.

**Điều quan trọng nhất cho đề thi:** nếu dùng ElastiCache để cache trên/kết hợp với RDS, **phải sửa code ứng dụng** để tận dụng ElastiCache. Nếu đề hỏi giải pháp cache **không cần đổi code** → **ElastiCache không phải lựa chọn tốt**.

**Use case:**
- **Key/value store**;
- **Đọc thường xuyên** trên database → cache **kết quả query**;
- Lưu **session data** cho người dùng website.

Lưu ý: **không dùng SQL** trên ElastiCache được.

---

## 2. Phân tích & tóm tắt kiến thức

### ElastiCache trong một bảng

| Chủ đề | Điểm cần nhớ |
|---|---|
| Engine | **Redis** (nay có cả **Valkey**), **Memcached** |
| Độ trễ | **Sub-millisecond** |
| Provisioning | Chọn **instance type** (hoặc ElastiCache Serverless) |
| Redis | Cluster, **Multi-AZ**, **Read Replicas**, sharding, backup/snapshot |
| Bảo mật | IAM, Security Groups, KMS, **Redis AUTH**, TLS |
| Truy vấn | **Không SQL** (key/value) |
| Ứng dụng | **Phải sửa code** (cache-aside / write-through) |
| Use case | Cache query DB, **session store**, leaderboard |

### Chọn cache nào

| Tình huống | Giải pháp |
|---|---|
| Cache cho RDS/Aurora, chấp nhận sửa code | **ElastiCache** |
| Cache cho DynamoDB, **không sửa code** | **DAX** |
| Cache nội dung tĩnh/response HTTP | **CloudFront**, **API Gateway cache** |

> 📝 Ghi chú: Hiện có **ElastiCache Serverless** (không cần chọn instance) và engine **Valkey** (fork mã nguồn mở của Redis, rẻ hơn).

### 💡 Mẹo thi SAA
- **"Caching không cần thay đổi code"** → **không** phải ElastiCache (xem DAX nếu là DynamoDB).
- **"Lưu session người dùng để các EC2 sau ALB dùng chung (stateless app)"** → **ElastiCache** hoặc **DynamoDB**.

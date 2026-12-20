# Bài 099 – ElastiCache cho Solutions Architect

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Bảo mật ElastiCache
- ElastiCache hỗ trợ **IAM authentication chỉ cho Redis**; các trường hợp khác dùng **username/password**.
- **IAM policies** định nghĩa trên ElastiCache **chỉ dùng cho bảo mật ở cấp AWS API** (tạo/xóa cluster…).
- **Redis AUTH**: bảo mật bên trong Redis – đặt **password/token** khi tạo cluster Redis → thêm một lớp bảo mật **ngoài security group**. Hỗ trợ **mã hóa in-flight SSL**.
- **Memcached**: hỗ trợ xác thực dựa trên **SASL** – cơ chế khá nâng cao, chỉ cần nhớ tên.

Tóm lại: EC2 client có thể dùng **Redis AUTH** để kết nối Redis cluster được bảo vệ bởi **Redis security group**, có **in-flight encryption**; hoặc dùng **IAM authentication cho Redis**.

### Các mẫu nạp dữ liệu vào ElastiCache
1. **Lazy Loading**: mọi dữ liệu đọc được cache; dữ liệu trong cache **có thể bị cũ (stale)**.
2. **Write Through**: **thêm/cập nhật dữ liệu vào cache mỗi khi ghi vào database** → **không có dữ liệu cũ**.
3. **Session Store**: dùng ElastiCache lưu session (như đã thấy), có thể **hết hạn session** bằng **TTL (time to live)**.

Caching rất khó. Câu nói nổi tiếng: *"Chỉ có hai điều khó trong khoa học máy tính: vô hiệu hóa cache và đặt tên."*

**Minh họa Lazy Loading:** ứng dụng → nếu **cache hit** thì lấy dữ liệu từ cache; nếu **cache miss** thì **đọc từ database** và **ghi vào cache**. Gọi là "lazy" vì **chỉ khi không có cache hit** mới nạp dữ liệu vào ElastiCache.

### Use case Redis cần biết cho kỳ thi: Gaming Leaderboard
- Leaderboard game rất phức tạp: cần biết ai số 1, số 2, số 3 **tại mọi thời điểm**.
- Redis có tính năng **Sorted Sets** – đảm bảo **tính duy nhất (uniqueness)** và **thứ tự phần tử (ordering)**.
- Mỗi khi thêm phần tử, nó được **xếp hạng theo thời gian thực** và đặt đúng vị trí.
- Với Redis cluster, có thể tạo **leaderboard thời gian thực**, mọi node cache đều có cùng leaderboard → client truy cập ElastiCache Redis đều thấy leaderboard realtime, **không cần lập trình tính năng này ở phía ứng dụng**.
- Điều này có thể ra thi.

---

## 2. Tóm tắt kiến thức

### Bảo mật
| | Redis | Memcached |
|---|---|---|
| IAM auth | ✅ | ❌ |
| Cơ chế xác thực | **Redis AUTH** (password/token) | **SASL** |
| In-flight encryption | ✅ SSL/TLS | (✅) |
| IAM policy | Chỉ bảo mật **AWS API level** | Chỉ **AWS API level** |

### Chiến lược caching
| Chiến lược | Cách làm | Ưu | Nhược |
|---|---|---|---|
| **Lazy Loading** | Cache miss → đọc DB → ghi cache | Chỉ cache dữ liệu được đọc | **Stale data**, miss lần đầu chậm |
| **Write Through** | Ghi DB → ghi cache luôn | **Không stale** | Cache chứa cả dữ liệu ít đọc |
| **Session Store** | Lưu session + **TTL** | Ứng dụng stateless | — |

### Mẹo thi SAA
- "Leaderboard realtime / xếp hạng" → **Redis Sorted Sets**.
- "Dữ liệu cache không được cũ" → **Write Through**.
- "Session tự hết hạn" → **TTL**.
- "Bảo mật Redis thêm ngoài security group" → **Redis AUTH**.

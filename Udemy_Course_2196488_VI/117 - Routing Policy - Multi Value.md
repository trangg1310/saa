# Bài 117 – Routing Policy: Multi-Value Answer

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Multi-Value** là routing policy cuối cùng: dùng khi muốn định tuyến traffic tới **nhiều tài nguyên**, Route 53 trả về **nhiều giá trị**.

- Có thể **gắn health check** → **chỉ trả về các tài nguyên có health check healthy**.
- Trả về **tối đa 8 record healthy** cho mỗi truy vấn Multi-Value.
- Trông giống ELB nhưng **không thay thế được ELB** – đây là **cân bằng tải phía client (client-side load balancing)**.

**Ví dụ:** nhiều A record cho `example.com`, mỗi record gắn health check. Client truy vấn → nhận **tối đa 8 record**, rồi **client tự chọn** một. Nhờ health check, biết chắc các record trả về đều **healthy** → client truy vấn an toàn.

**Khác với Simple routing có nhiều giá trị:** Simple **không hỗ trợ health check** → có thể trả về tài nguyên unhealthy. Vì vậy Multi-Value **mạnh hơn**.

### Demo
Tạo record **`multi.stephanetheteacher.com`**:
1. IP **us-east-1**, routing **Multivalue answer**, health check `us-east-1`, record ID `US`, TTL 60s.
2. IP **ap-southeast-1**, Multivalue, health check `ap-southeast-1`, record ID `Asia`, TTL 60s.
3. IP **eu-central-1**, Multivalue, health check `eu-central-1`, record ID `EU`, TTL 60s.
→ Create.

**Kiểm tra bằng CloudShell:** `dig multi.stephanetheteacher.com` → **3 câu trả lời** (3 IP) vì 3 health check đều healthy.

Làm health check `eu-central-1` unhealthy bằng mẹo: **Edit** → tick **Invert health check status** (đảo healthy ↔ unhealthy). Đợi chuyển Unhealthy → `dig` lại → **chỉ còn 2 giá trị** → Multi-Value hoạt động tốt.

Khôi phục: Edit health check, bỏ tick Invert.

---

## 2. Tóm tắt kiến thức

| | **Simple (nhiều giá trị)** | **Multi-Value Answer** |
|---|---|---|
| Số giá trị trả về | Tất cả | **Tối đa 8** healthy |
| Health check | ❌ | ✅ – chỉ trả record healthy |
| Ai chọn | Client ngẫu nhiên | Client |
| Thay ELB? | Không | **Không** (client-side LB) |

### Mẹo thi SAA
- "Trả về nhiều IP nhưng **chỉ IP healthy**" → **Multi-Value**.
- "Thay thế ELB?" → **Không**.
- Mẹo test: **Invert health check status** để giả lập unhealthy.

### Tổng kết 8 Routing Policies
| Policy | Dùng khi |
|---|---|
| **Simple** | 1 tài nguyên, không health check |
| **Weighted** | Chia % traffic, canary |
| **Latency** | Độ trễ thấp nhất |
| **Failover** | Active-passive DR |
| **Geolocation** | Theo vị trí user (localization, hạn chế nội dung) |
| **Geoproximity** | Theo khoảng cách + **bias** để dịch traffic |
| **IP-based** | Theo CIDR client |
| **Multi-Value** | Nhiều giá trị healthy (≤ 8) |

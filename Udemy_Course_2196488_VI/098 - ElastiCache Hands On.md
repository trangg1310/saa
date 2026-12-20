# Bài 098 – Thực hành ElastiCache

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Chọn engine & kiểu triển khai
- **Engine**: **Valkey** (thay thế Redis – **được khuyến nghị**), **Memcached**, hoặc **Redis OSS**. Giảng viên dùng **Redis** (tùy chọn giống hệt Valkey).
- **Deployment option**: **Serverless** hoặc **Node-based cluster** → chọn **node-based** để hiểu rõ cách hoạt động.
- **Creation method**: **Restore from backup**, **Easy create** (cấu hình best-practice cho Production / Dev-Test / Demo), hoặc **Cluster cache** – cấu hình mọi thứ (chọn cái này để xem hết tùy chọn).

### Cấu hình
- **Cluster mode**:
  - **Disabled**: **một shard** với **1 primary node** và **tối đa 5 read replica**.
  - **Enabled**: **nhiều shard** trải trên nhiều server.
  - → Chọn **Disabled**.
- **Name**: `DemoCluster`.
- **Location**: **AWS Cloud** (hoặc on-premises qua **AWS Outposts**).
- **Multi-AZ**: rất hữu ích cho **HA** và **failover** khi primary node hỏng – **tắt** để tránh tốn thêm chi phí.
- **Auto-failover**: để **enabled**.
- **Cluster settings**: engine version, port, parameter group; **node type** loại micro – **t2.micro, t3.micro, t4g.micro** (t2/t3 có free tier) → chọn **cache.t2.micro**.
- **Number of replicas**: **0** (để tiết kiệm). Với Multi-AZ thì nên có nhiều replica.
- **Subnet group**: tạo mới `my-first-subnet-group` – chỉ định **subnet nào** cache được chạy. Chọn VPC, subnet được chọn tự động (hoặc tự chọn).
- **AZ placement**: chỉ định replica ở AZ nào – không quan trọng vì không dùng Multi-AZ.

### Bảo mật
- **Encryption at rest**: nếu bật cần chỉ định **key (KMS)**.
- **Encryption in transit**: mã hóa giữa client và server. Nếu bật, có thêm **Access control**:
  - **Redis AUTH**: dùng **password / AUTH token** để kết nối cluster Redis.
  - **User group access control list** – tạo user group ngay trong console ElastiCache.
  - Giảng viên **tắt** encryption in transit.
- **Security groups**: quản lý ứng dụng nào được truy cập cluster ở mức mạng.

### Khác
- **Backup**: bật/tắt.
- **Maintenance window**: thời gian nâng cấp minor version.
- **Logs**: **slow logs**, **engine logs** gửi tới **CloudWatch Logs**.
- **Tags**.

Tương tự RDS nên đi nhanh hơn. Review → **Create**.

### Sau khi tạo
Có **Primary endpoint** (và **Reader endpoint** nếu có read replica) để ứng dụng đọc/ghi cache. Không demo kết nối Redis vì cần viết code, khá phức tạp. Console hiển thị chi tiết: **nodes, metrics, logs, network & security**… – rất giống RDS vì là dịch vụ tương tự nhưng cho Redis/Memcached.

### Xóa
**Actions → Delete** → không cần backup → gõ tên cluster → Delete.

---

## 2. Tóm tắt

| Thiết lập | Giá trị |
|---|---|
| Engine | Valkey (khuyến nghị) / **Redis OSS** / Memcached |
| Deployment | Serverless / **Node-based cluster** |
| Cluster mode | **Disabled**: 1 shard, 1 primary + tối đa **5 replica**; Enabled: nhiều shard |
| Multi-AZ | Tắt (demo); bật cho production |
| Node type | cache.t2.micro / t3.micro |
| Subnet group | `my-first-subnet-group` |
| Encryption | At rest (KMS), In transit (+ **Redis AUTH** / user group ACL) |
| Logs | Slow log, engine log → CloudWatch |

### Ghi nhớ
- **Redis AUTH** chỉ có khi bật **encryption in transit**.
- **Cluster mode disabled** = 1 shard + tối đa 5 replica; **enabled** = sharding để mở rộng ghi.
- ElastiCache có thể chạy on-premises qua **Outposts**.

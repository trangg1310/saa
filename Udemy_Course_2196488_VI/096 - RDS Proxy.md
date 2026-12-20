# Bài 096 – Amazon RDS Proxy

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Ta có thể triển khai RDS trong VPC, giờ còn có thể triển khai **database proxy được quản lý hoàn toàn** cho RDS: **RDS Proxy**.

### Vì sao cần proxy?
"Truy cập RDS trực tiếp được rồi, sao cần proxy?" – RDS Proxy cho phép ứng dụng **gom (pool) và chia sẻ các kết nối database**.
- Thay vì mọi ứng dụng kết nối trực tiếp vào RDS instance, chúng **kết nối vào proxy**, proxy **gom** thành **ít kết nối hơn** tới RDS instance.
- Hợp lý khi có **rất nhiều kết nối** → **tăng hiệu quả database** bằng cách **giảm áp lực tài nguyên** (CPU, RAM), **giảm số kết nối mở và timeout**. → Điều cần để ý trong đề thi.

### Đặc điểm
- **Hoàn toàn serverless**, **tự động mở rộng** – không cần quản lý capacity.
- **Highly available**, trải qua **nhiều AZ**.
- **Giảm thời gian failover tới 66%** (cho cả RDS và Aurora): khi RDS failover từ primary sang standby, thay vì mỗi ứng dụng tự xử lý failover, chúng kết nối vào RDS Proxy – proxy **không bị ảnh hưởng bởi failover** và **tự xử lý** failover → cải thiện thời gian failover. → Cũng cần để ý trong đề thi.
- Hỗ trợ: **MySQL, PostgreSQL, MariaDB, Microsoft SQL Server**, và **Aurora MySQL/PostgreSQL**.
- **Không cần sửa code** ứng dụng – chỉ đổi từ kết nối RDS/Aurora sang kết nối **RDS Proxy**.

### Bắt buộc IAM authentication
- Lợi ích thứ ba: **bắt buộc xác thực IAM** cho database – đảm bảo chỉ kết nối được bằng IAM.
- Credentials lưu an toàn trong **AWS Secrets Manager**.
- → Cần cách **bắt buộc IAM authentication** cho database → nghĩ **RDS Proxy**.

### Không bao giờ public
- RDS Proxy **không bao giờ truy cập được từ internet** – **chỉ từ trong VPC** → tăng bảo mật.

### RDS Proxy + Lambda
- **Lambda functions** (học sau) thực thi đoạn code; chúng có thể **nhân lên rất nhiều** và **xuất hiện/biến mất rất nhanh**.
- Hàng trăm, hàng nghìn Lambda mở kết nối vào RDS → **kết nối treo, timeout**, rất hỗn loạn.
- Giải pháp: dùng **RDS Proxy** để **gom kết nối** cho Lambda. Lambda dồn tải vào proxy (proxy được thiết kế để chịu tải), proxy gom thành ít kết nối tới RDS → giải quyết vấn đề.

---

## 2. Tóm tắt kiến thức

| Lợi ích RDS Proxy | Chi tiết |
|---|---|
| **Connection pooling** | Giảm số kết nối, giảm CPU/RAM, giảm timeout |
| **Failover nhanh hơn** | Giảm tới **66%** (RDS & Aurora) |
| **Bắt buộc IAM auth** | Credentials trong **Secrets Manager** |
| Quản lý | **Serverless**, auto scaling, **Multi-AZ** |
| Truy cập | **Chỉ trong VPC** (không public) |
| Engine | MySQL, PostgreSQL, MariaDB, SQL Server, Aurora |
| Code | **Không cần sửa** – chỉ đổi endpoint |

### Mẹo thi SAA (3 dấu hiệu nhận biết)
1. "**Quá nhiều kết nối / Lambda mở kết nối liên tục** vào RDS" → **RDS Proxy**.
2. "**Giảm thời gian failover**" → **RDS Proxy**.
3. "**Bắt buộc IAM authentication** + Secrets Manager" → **RDS Proxy**.

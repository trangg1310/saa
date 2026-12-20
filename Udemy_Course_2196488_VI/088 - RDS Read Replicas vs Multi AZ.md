# Bài 088 – RDS Read Replicas vs Multi-AZ

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Khi đi thi, **cực kỳ quan trọng** phải hiểu sự khác nhau giữa **RDS Read Replicas** và **Multi-AZ**, và use case của từng cái.

### Read Replicas – mở rộng khả năng đọc
Ứng dụng đọc/ghi vào một RDS instance chính, nhưng instance chính không đủ sức vì quá nhiều request đọc.
- Tạo được **tới 15 Read Replicas**.
- Vị trí: **cùng AZ**, **khác AZ (cross-AZ)**, hoặc **khác Region (cross-region)** – ba lựa chọn rất quan trọng cần nhớ.
- Sao chép giữa instance chính và các replica là **bất đồng bộ (ASYNC)** → đọc là **eventually consistent**: nếu ứng dụng đọc replica trước khi dữ liệu kịp sao chép, có thể đọc phải **dữ liệu cũ**.
- Replica có thể được **promote (thăng cấp) thành database riêng** – nhận ghi; sau đó nó **thoát khỏi cơ chế replication** và có vòng đời riêng.
- Muốn dùng read replica, ứng dụng phải **cập nhật connection string** để dùng danh sách các read replica.

### Use case kinh điển của Read Replica
Database production đang chịu tải bình thường (đọc + ghi). Một team mới muốn chạy **báo cáo và phân tích (reporting/analytics)** trên dữ liệu. Nếu cắm ứng dụng báo cáo vào database chính sẽ **quá tải** và làm chậm production.
→ Giải pháp: tạo **Read Replica**, sao chép async, ứng dụng báo cáo **chỉ đọc từ replica** → production **không bị ảnh hưởng**.

Read replica **chỉ dùng cho câu lệnh SELECT** (đọc) – không dùng **INSERT, UPDATE, DELETE**.

### Chi phí mạng của Read Replica
Thông thường AWS tính phí khi dữ liệu đi từ AZ này sang AZ khác, nhưng có ngoại lệ – thường với **managed service**.
- Read replica **cùng Region, khác AZ** → **miễn phí** phí replication (vd. us-east-1a → us-east-1b).
- Read replica **khác Region** (vd. us-east-1 → eu-west-1) → **phải trả phí** replication mạng.

### Multi-AZ – Disaster Recovery
- Ứng dụng đọc/ghi vào **Master** ở AZ A.
- **Sao chép đồng bộ (SYNC)** tới một **standby instance** ở AZ B – mọi thay đổi trên master phải được sao chép sang standby thì mới được chấp nhận.
- Ứng dụng dùng **một DNS name duy nhất**. Khi master gặp sự cố → **tự động failover** sang standby nhờ DNS name đó.
- Tăng **availability** – failover khi **mất cả AZ**, **mất mạng**, hoặc **instance/storage của master hỏng**. Standby trở thành master mới.
- **Không cần can thiệp thủ công** vào ứng dụng – chỉ cần ứng dụng tự kết nối lại, sẽ failover sang standby được promote.
- **Không dùng để scale**: standby **chỉ để dự phòng** – không ai đọc, không ai ghi vào nó.

**Câu hỏi hay ra thi:** Read Replica có thể cấu hình **Multi-AZ** cho DR không? → **Có**.

### Chuyển từ Single-AZ sang Multi-AZ
- **Không có downtime (zero downtime)** – không cần dừng database.
- Chỉ cần **Modify** database và **bật Multi-AZ**.
- Phía sau (đề thi không hỏi sâu nhưng nên biết):
  1. RDS tự động chụp **snapshot** database chính.
  2. Snapshot được **restore thành standby database mới**.
  3. Thiết lập **đồng bộ** giữa hai database → standby bắt kịp master → có Multi-AZ.

---

## 2. Bảng so sánh (rất quan trọng)

| | **Read Replicas** | **Multi-AZ** |
|---|---|---|
| Mục đích | **Scale đọc** | **Disaster Recovery / HA** |
| Replication | **ASYNC** (eventually consistent) | **SYNC** |
| Số lượng | Tới **15** | 1 standby |
| Vị trí | Cùng AZ, cross-AZ, **cross-Region** | Khác AZ (cùng Region) |
| Đọc được? | ✅ (SELECT) | ❌ standby không đọc/ghi |
| Endpoint | Mỗi replica 1 endpoint (sửa connection string) | **1 DNS name**, failover tự động |
| Promote | Thành DB độc lập | Tự động khi failover |
| Phí mạng | Miễn phí cùng Region; **tính phí cross-Region** | — |

### Mẹo thi SAA
- "Chạy analytics/reporting không ảnh hưởng production" → **Read Replica**.
- "Tự động failover khi AZ sập" → **Multi-AZ**.
- "Read Replica có Multi-AZ được không?" → **Có**.
- "Bật Multi-AZ có downtime không?" → **Không** (Modify → bật).
- Replica khác Region → có phí truyền dữ liệu.

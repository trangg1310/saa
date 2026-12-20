# Bài 124 – Case study: MyWordPress.com

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Lại một ứng dụng web **stateful**: **MyWordPress.com** – website **WordPress** có khả năng mở rộng hoàn toàn. WordPress rất phổ biến; có bản hosted, nhưng nhiều người thích tự triển khai trên AWS.

**Yêu cầu:**
- Hiển thị đúng **ảnh được upload** – WordPress lưu ảnh trên **ổ đĩa**, và **mọi instance** phải truy cập được dữ liệu đó.
- Dữ liệu user, nội dung blog… lưu trong **database MySQL**.
- **Mở rộng toàn cầu**.

### Tầng database
- Kiến trúc quen thuộc: **RDS Multi-AZ** ở backend, các EC2 kết nối tới.
- Muốn mở rộng mạnh hơn → thay bằng **Aurora MySQL**: Multi-AZ, read replicas, thậm chí **Global Database**.
- Aurora giúp **giảm công vận hành (less operations)**, scale tốt hơn, dễ vận hành hơn. Đây là lựa chọn của giảng viên, không bắt buộc.

### Lưu trữ ảnh – vấn đề với EBS
**Một EC2 + một EBS (một AZ):**
- User gửi ảnh qua load balancer → lưu vào **EBS**. Đọc ảnh cũng từ EBS → trả về user. Chạy tốt khi chỉ có một instance.

**Khi scale (2 EC2 ở 2 AZ, mỗi cái một EBS riêng):**
- Gửi ảnh tới instance 1 → lưu ở EBS của instance 1.
- Đọc ảnh: nếu request tới instance 1 → đọc được; nhưng **lỗi phổ biến**: request tới **instance 2** → EBS của nó **không có ảnh** → không truy cập được ảnh → rất tệ.
- → **EBS chạy tốt với một instance**, nhưng **có vấn đề khi scale** ra nhiều instance/nhiều AZ.

### Giải pháp – EFS
- Cùng kiến trúc nhưng lưu vào **EFS** (Network File System – NFS).
- EFS tạo **ENI (Elastic Network Interface)** trong **mỗi AZ**; mọi EC2 dùng ENI để truy cập ổ EFS.
- **Storage được chia sẻ** giữa mọi instance: gửi ảnh tới instance M5 → qua ENI → lưu trên EFS. Đọc ảnh từ instance khác → qua ENI → đọc từ EFS → **có ảnh** → trả về.
- → Cách **rất phổ biến** để mở rộng storage website trên nhiều EC2, mọi instance truy cập cùng file, **bất kể AZ và số lượng instance**.

### Tổng kết
- **Aurora** → giảm vận hành, Multi-AZ, read replicas.
- **EBS** → tốt cho ứng dụng **một instance**, không tốt khi nhiều instance.
- **EFS** → ứng dụng phân tán **Multi-AZ**.
- **Chi phí**: **EBS rẻ hơn EFS**, nhưng EFS có nhiều lợi thế cho use case này. Solutions Architect phải hiểu **đánh đổi**, lý do và chi phí.

---

## 2. Tóm tắt kiến thức

```
Users → Route 53 → ELB (Multi-AZ) → ASG EC2 (Multi-AZ)
                                     ├─> EFS (qua ENI mỗi AZ) – ảnh/upload dùng chung
                                     └─> Aurora MySQL (Multi-AZ, read replicas, Global)
```

| Lưu trữ | Phù hợp | Vấn đề |
|---|---|---|
| **EBS** | 1 instance, rẻ | Mỗi instance có EBS riêng → **dữ liệu không đồng bộ** khi scale |
| **EFS** | Nhiều instance, **nhiều AZ** | Đắt hơn |

### Mẹo thi SAA
- "WordPress/CMS chạy nhiều EC2 cần **chia sẻ file upload**" → **EFS**.
- "Giảm công vận hành DB MySQL, scale toàn cầu" → **Aurora MySQL** (Global Database).

# Bài 064 – EBS Multi-Attach

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tính năng **Multi-Attach** của EBS cho phép **gắn cùng một EBS volume vào nhiều EC2 instance trong cùng một AZ**.

Ví dụ: nhiều EC2 instance và một volume **io2** bật Multi-Attach → volume này được gắn vào nhiều instance cùng lúc. Tính năng này **chỉ có cho họ io1 và io2**.

- Mỗi instance có **toàn quyền đọc và ghi** vào volume hiệu năng cao → tất cả có thể **đọc và ghi đồng thời**.

**Use case:**
- Đạt **tính sẵn sàng cao hơn** cho **ứng dụng Linux dạng cluster** (vd. **Teradata**).
- Ứng dụng phải **quản lý các thao tác ghi đồng thời (concurrent write)**.

**Giới hạn:**
- Chỉ trong **một AZ xác định** – không gắn được volume từ AZ này sang AZ khác.
- Tối đa **16 EC2 instance** cùng gắn một volume – **cần nhớ con số 16 cho kỳ thi**.
- Phải dùng **file system có nhận biết cluster (cluster-aware)** – không phải **XFS** hay **EXT4** thông thường.

---

## 2. Tóm tắt kiến thức

| Đặc điểm | Giá trị |
|---|---|
| Loại volume hỗ trợ | **io1, io2** (Provisioned IOPS) |
| Phạm vi | **Cùng 1 AZ** |
| Số instance tối đa | **16** |
| Quyền | Mỗi instance **read/write** đầy đủ |
| File system | **Cluster-aware** (không phải XFS/EXT4) |
| Use case | Cluster Linux (Teradata), HA, concurrent writes |

### Mẹo thi SAA
- "Nhiều EC2 **cùng AZ** dùng chung một block storage" → **EBS Multi-Attach (io1/io2)**.
- "Nhiều EC2 **khác AZ** dùng chung file system" → **EFS** (bài 066), không phải EBS.
- Nhớ con số **16**.

# Bài 058 – EBS Snapshots

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**EBS Snapshot** là **bản sao lưu (backup)** của EBS volume tại **một thời điểm bất kỳ**.
- **Không bắt buộc** phải tháo (detach) EBS khỏi EC2 khi chụp snapshot, nhưng **được khuyến nghị**.
- Có thể **sao chép snapshot qua AZ khác hoặc Region khác**.

Ví dụ: EC2 ở **us-east-1a** có EBS volume, và một EC2 ở **us-east-1b**. Chụp snapshot EBS volume, rồi **khôi phục (restore)** nó ở AZ khác → đây là cách **chuyển EBS volume từ AZ này sang AZ khác**.

### Các tính năng của EBS Snapshot

**1. EBS Snapshot Archive**
- Chuyển snapshot sang **"archive tier"** – **rẻ hơn tới 75%**.
- Khôi phục từ archive mất **24 đến 72 giờ** – không tức thì.

**2. Recycle Bin cho EBS Snapshots**
- Khi xóa snapshot, thay vì **xóa vĩnh viễn**, nó vào **Recycle Bin (thùng rác)**.
- Giúp **khôi phục khi xóa nhầm**.
- Thời gian lưu giữ (retention) đặt từ **1 ngày đến 1 năm**.

**3. Fast Snapshot Restore (FSR)**
- **Buộc khởi tạo đầy đủ** snapshot để **không có độ trễ ở lần sử dụng đầu tiên**.
- Rất hữu ích khi snapshot **rất lớn** và cần khởi tạo EBS volume hoặc instance từ nó **rất nhanh**.
- Tính năng này **rất tốn tiền** – cẩn thận khi dùng.

---

## 2. Phân tích & tóm tắt kiến thức

| Tính năng | Lợi ích | Đánh đổi |
|---|---|---|
| **Snapshot** | Backup point-in-time, copy **qua AZ/Region** | Nên detach để nhất quán dữ liệu |
| **Snapshot Archive** | **Rẻ hơn 75%** | Restore mất **24–72h** |
| **Recycle Bin** | Khôi phục khi **xóa nhầm**, retention **1 ngày – 1 năm** | — |
| **Fast Snapshot Restore** | **Không latency** lần đọc đầu | **Đắt** |

### Mẹo thi SAA
- Chuyển EBS **sang AZ/Region khác** → **Snapshot + copy + restore**.
- Disaster Recovery cho EBS → copy snapshot **sang Region khác**.
- "Lưu trữ snapshot lâu dài, ít truy cập, chi phí thấp" → **Snapshot Archive**.
- "Bảo vệ snapshot khỏi xóa nhầm" → **Recycle Bin**.
- "Volume từ snapshot cần hiệu năng đầy đủ ngay lập tức" → **Fast Snapshot Restore**.
- Snapshot là **incremental** (chỉ lưu block thay đổi) và được lưu trong S3 (do AWS quản lý).

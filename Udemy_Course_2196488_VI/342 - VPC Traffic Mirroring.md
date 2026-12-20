# Bài 342 – VPC Traffic Mirroring

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tính năng bảo mật rất hay: **VPC Traffic Mirroring**. Ý tưởng: **thu thập và kiểm tra traffic mạng** trong VPC theo cách **không xâm phạm (non-intrusive)** – **định tuyến traffic tới các thiết bị bảo mật** do ta quản lý.

- Định nghĩa **nguồn**: các **ENI** muốn thu traffic.
- Định nghĩa **đích**: nơi gửi traffic tới – **ENI** của ta hoặc **Network Load Balancer**.

### Ví dụ
EC2 có ENI, hoạt động tốt, truy cập Internet và được truy cập → nhiều traffic inbound/outbound qua ENI. Muốn phân tích traffic:
- Dựng **NLB**, phía sau là **Auto Scaling group** các EC2 chạy **phần mềm bảo mật**.
- Muốn thu **mọi traffic** từ **Source A** mà **không làm gián đoạn** Source A → thiết lập **VPC Traffic Mirroring**, tùy chọn có **filter** để chỉ lấy một phần.
- Mọi traffic gửi tới ENI của Source A **cũng được gửi tới NLB**. Source A vẫn chạy bình thường, **không biết** gì, nhưng traffic **được nhân bản (mirror)** sang NLB để phân tích.
- Áp dụng cho **nhiều nguồn**: EC2 thứ hai với ENI khác cũng mirror được vào NLB.

### Điều kiện
**Nguồn và đích** trong **cùng VPC**, hoặc **khác VPC** nếu đã bật **VPC Peering**.

### Use case
**Kiểm tra nội dung (content inspection)**, **giám sát mối đe dọa (threat monitoring)**, **troubleshooting** mạng.

Rất khó demo, nhưng sơ đồ này là đủ.

---

## 2. Phân tích & tóm tắt kiến thức

### Sơ đồ
```text
EC2 A (ENI A) ──traffic thật──► bình thường
      └─ mirror (copy, filter tùy chọn) ─┐
EC2 B (ENI B) ── mirror ─────────────────┼─► NLB ─► ASG (IDS/IPS, phân tích bảo mật)
```

### Thành phần

| Thành phần | Mô tả |
|---|---|
| **Source** | ENI cần thu traffic |
| **Target** | ENI hoặc **NLB** (hoặc Gateway LB endpoint) |
| **Filter** | Chọn traffic theo hướng, protocol, port, CIDR |
| **Session** | Nối source → target + filter |
| Phạm vi | Cùng VPC hoặc VPC **peering** |

### Flow Logs vs Traffic Mirroring

| | **VPC Flow Logs** | **Traffic Mirroring** |
|---|---|---|
| Dữ liệu | **Metadata** (IP, port, ACCEPT/REJECT) | **Toàn bộ gói tin (payload)** |
| Dùng cho | Troubleshoot kết nối, audit | **Deep packet inspection**, IDS |

### 💡 Mẹo thi SAA
- **"Kiểm tra nội dung gói tin / IDS mà không ảnh hưởng instance"** → **VPC Traffic Mirroring**.

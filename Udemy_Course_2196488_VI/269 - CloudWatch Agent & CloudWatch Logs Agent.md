# Bài 269 – CloudWatch Agent & CloudWatch Logs Agent

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về cách dùng **CloudWatch Agent** để đưa **log** và **metric** từ **EC2** lên CloudWatch.

### Vì sao cần agent
**Mặc định, không có log nào** đi từ EC2 vào CloudWatch. Phải tạo và khởi chạy một **agent** – chương trình nhỏ trên EC2 – để **đẩy các file log** bạn muốn.
- EC2 chạy **CloudWatch Logs Agent** để gửi log vào CloudWatch Logs.
- Để hoạt động, EC2 phải có **IAM role** cho phép gửi log vào CloudWatch Logs.
- Agent này cũng cài được trên **server on-premises** – ví dụ máy ảo **VMware** on-prem – cùng agent (chương trình Linux nhỏ), log vẫn vào CloudWatch Logs.

### Hai loại agent
- **CloudWatch Logs Agent**: **bản cũ**, chỉ gửi **log** vào CloudWatch Logs.
- **CloudWatch Unified Agent**: **bản mới**, thu thập thêm **metric cấp hệ thống** như **RAM, processes**…, đồng thời gửi **log** vào CloudWatch Logs. Tốt hơn vì làm cả metric và log – nên gọi là **Unified**. Ngoài ra **cấu hình tập trung** dễ dàng qua **SSM Parameter Store** – tính năng bản cũ không có.

### Metric mà Unified Agent thu thập (trên EC2 / server Linux)
Chi tiết hơn nhiều:
- **CPU**: active, guest, idle, system, user, steal (không cần nhớ, chỉ để thấy độ chi tiết);
- **Disk**: free, used, total;
- **Disk IO**: số lần write, read, byte, IOPS;
- **RAM**: free, inactive, used, total, cached;
- **Netstat**: số kết nối TCP và UDP, gói tin, byte;
- **Processes**: tổng, dead, blocked, idle, running, sleep;
- **Swap space**: free, used, used %.

Mấu chốt: Unified Agent cho **nhiều metric hơn, chi tiết hơn** so với monitoring thường của EC2. Nhắc lại: EC2 mặc định có thông tin **disk, CPU, network** ở mức cao – **không có memory, không có swap**. Muốn chi tiết hơn → **CloudWatch Unified Agent**.

---

## 2. Phân tích & tóm tắt kiến thức

### Logs Agent vs Unified Agent

| | **CloudWatch Logs Agent** (cũ) | **CloudWatch Unified Agent** (mới) |
|---|---|---|
| Log → CloudWatch Logs | ✅ | ✅ |
| Metric hệ thống (RAM, swap, process, disk chi tiết) | ❌ | ✅ |
| Cấu hình tập trung qua **SSM Parameter Store** | ❌ | ✅ |
| Chạy trên | EC2, on-prem | EC2, on-prem |

### Metric mặc định EC2 vs Unified Agent

| Metric | EC2 mặc định | Unified Agent |
|---|---|---|
| CPU | ✅ (tổng) | ✅ chi tiết |
| Network | ✅ | ✅ (netstat TCP/UDP) |
| Disk | ✅ (IO cơ bản) | ✅ free/used/total, IOPS |
| **RAM** | ❌ | ✅ |
| **Swap** | ❌ | ✅ |
| **Processes** | ❌ | ✅ |

### Yêu cầu
- EC2 cần **IAM role** (vd policy `CloudWatchAgentServerPolicy`).
- On-prem: cài cùng agent + credential IAM.

### 💡 Mẹo thi SAA
- **"Giám sát RAM / disk free / swap của EC2"** → **CloudWatch Unified Agent** (custom metric).
- **"Đưa log file từ EC2 hoặc server on-prem lên CloudWatch"** → **CloudWatch Agent** + **IAM role**.
- Log không lên CloudWatch → kiểm tra **IAM role** của instance.

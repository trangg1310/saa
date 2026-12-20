# Bài 063 – Các loại EBS Volume

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

EBS hiện có **6 loại** volume, chia thành các nhóm:

- **gp2 / gp3** – **General Purpose SSD**: cân bằng giá và hiệu năng cho nhiều loại workload. Đây là loại ta dùng từ đầu khóa học.
- **io1 / io2 Block Express** – **SSD hiệu năng cao nhất**: cho workload **quan trọng (mission-critical)**, **độ trễ thấp**, **thông lượng cao**.
- **st1** – **HDD giá thấp**, cho workload **truy cập thường xuyên**, **nặng về throughput**.
- **sc1** – **HDD giá thấp nhất**, cho workload **ít truy cập**.

EBS volume được đặc trưng bởi **Size (dung lượng)**, **Throughput (thông lượng)**, **IOPS** (I/O operations per second). Khi nghi ngờ, hãy xem tài liệu.

**Boot volume** (nơi chạy OS gốc) chỉ có thể là **gp2, gp3, io1, io2**.

gp2/gp3 và Provisioned IOPS là **quan trọng nhất** cho kỳ thi.

### General Purpose SSD (gp2, gp3)
- Lưu trữ **tiết kiệm chi phí, độ trễ thấp**.
- Dùng cho: **boot volume** hệ thống, **virtual desktop**, môi trường **dev & test**.
- Dung lượng **1 GiB – 16 TiB**.
- **gp3** (thế hệ mới):
  - Baseline **3.000 IOPS** và **125 MiB/s** throughput.
  - Tăng **IOPS tới 16.000** và **throughput tới 1.000 MiB/s** **một cách độc lập** – không liên kết với nhau.
- **gp2** (cũ hơn):
  - Volume gp2 nhỏ có thể **burst tới 3.000 IOPS**.
  - **Dung lượng và IOPS liên kết**: mỗi GB thêm **3 IOPS**, tối đa **16.000 IOPS** → ở **5.334 GB** đạt mức tối đa 16.000 IOPS.

→ Nhớ: gp2/gp3 là lưu trữ tiết kiệm, độ trễ thấp; **gp3 chỉnh IOPS và throughput độc lập**, còn **gp2 thì IOPS gắn với dung lượng**.

### Provisioned IOPS SSD (io1, io2 Block Express)
- Cho **ứng dụng kinh doanh quan trọng** cần **duy trì hiệu năng IOPS ổn định**, hoặc ứng dụng cần **hơn 16.000 IOPS**.
- Góc độ thi: thấy **workload database nhạy cảm với hiệu năng và độ ổn định lưu trữ** → **Provisioned IOPS**.
- **io1**: **4 GiB – 16 TiB**; max PIOPS **64.000** với **instance Nitro**, **32.000** với instance khác. Tăng provisioned IOPS **độc lập** với dung lượng.
- **io2 Block Express**: tới **64 TiB**, **độ trễ dưới 1 mili-giây (sub-millisecond)**, max IOPS **256.000**, tỉ lệ **IOPS:GiB = 1.000:1**.
- Provisioned IOPS hỗ trợ **EBS Multi-Attach** (bài sau).

### HDD (st1, sc1)
- **Không thể** làm boot volume.
- Dung lượng tới **16 TiB**.
- **st1 – Throughput Optimized HDD**: **Big Data**, **Data Warehouse**, **xử lý log**. Max throughput **500 MiB/s**, max IOPS **500**.
- **sc1 – Cold HDD**: dữ liệu **lưu trữ (archive)**, **ít truy cập**, khi cần **chi phí thấp nhất**. Max throughput **250 MiB/s**, max IOPS **250**.

Không cần nhớ hết chi tiết, chỉ cần hiểu khác biệt ở mức tổng quan: General Purpose SSD vs Provisioned IOPS SSD (cho database) vs st1/sc1 (throughput cao / chi phí thấp nhất). Nhớ thêm: muốn **trên 32.000 IOPS** cần **EC2 Nitro + io1 hoặc io2**.

---

## 2. Bảng tổng hợp (rất hay ra thi)

| Loại | Nhóm | Boot? | Size | Max IOPS | Max Throughput | Use case |
|---|---|---|---|---|---|---|
| **gp3** | SSD đa dụng | ✅ | 1 GiB–16 TiB | 16.000 (baseline 3.000) | 1.000 MiB/s (baseline 125) | Boot, dev/test, đa số workload |
| **gp2** | SSD đa dụng | ✅ | 1 GiB–16 TiB | 16.000 (3 IOPS/GB, burst 3.000) | 250 MiB/s | Boot, dev/test |
| **io1** | Provisioned IOPS | ✅ | 4 GiB–16 TiB | 64.000 (Nitro) / 32.000 | 1.000 MiB/s | Database quan trọng |
| **io2 Block Express** | Provisioned IOPS | ✅ | 4 GiB–64 TiB | **256.000**, sub-ms | 4.000 MiB/s | DB rất lớn, mission-critical |
| **st1** | HDD | ❌ | 125 GiB–16 TiB | 500 | 500 MiB/s | Big Data, DW, log |
| **sc1** | HDD | ❌ | 125 GiB–16 TiB | 250 | 250 MiB/s | Archive, rẻ nhất |

### Mẹo chọn nhanh
- "Cân bằng giá/hiệu năng" → **gp3** · "IOPS độc lập với dung lượng" → **gp3**.
- "Database, IOPS ổn định, > 16.000 IOPS" → **io1/io2**.
- "> 64.000 IOPS / sub-millisecond" → **io2 Block Express**.
- "Throughput cao, tuần tự, big data/log, giá thấp" → **st1**.
- "Ít truy cập, rẻ nhất" → **sc1**.
- "Multi-Attach" → **io1/io2**.
- HDD **không** làm boot volume.

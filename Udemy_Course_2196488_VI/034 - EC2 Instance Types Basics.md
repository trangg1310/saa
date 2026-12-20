# Bài 034 – Các loại EC2 Instance (cơ bản)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Có nhiều loại EC2 instance cho các trường hợp sử dụng khác nhau, với kiểu tối ưu khác nhau. Trên trang web AWS (trang *EC2 Instance Types*) hiện có **7 nhóm** instance: General Purpose, Compute Optimized, Memory Optimized… và mỗi nhóm có nhiều **family**. Trang này là tài liệu tham khảo về loại instance, chi phí và đặc tính. Ở đây chỉ trình bày tổng quan.

### Quy ước đặt tên – ví dụ `m5.2xlarge`
- **m** – **instance class** (ở đây là general purpose).
- **5** – **thế hệ (generation)**. AWS cải tiến phần cứng theo thời gian và ra thế hệ mới: m5 → m6…
- **2xlarge** – **kích thước** trong class: small, large, 2xlarge, 4xlarge… Kích thước càng lớn → càng nhiều **RAM** và **CPU**.

### Các nhóm cần biết cho kỳ thi

**1. General Purpose (đa dụng)**
- Phù hợp nhiều loại workload: **web server**, **code repository**…
- **Cân bằng** giữa compute, memory, networking.
- Trong khóa học dùng **t2.micro** (free tier) thuộc nhóm này.

**2. Compute Optimized (tối ưu tính toán)**
- Cho tác vụ cần **CPU hiệu năng cao**:
  - Xử lý dữ liệu theo lô (**batch processing**),
  - **Media transcoding**,
  - **Web server hiệu năng cao**,
  - **HPC** (High Performance Computing),
  - **Machine learning**, các mô hình khoa học,
  - **Game server** chuyên dụng.
- Tên bắt đầu bằng **C**: C5, C6…

**3. Memory Optimized (tối ưu bộ nhớ)**
- Hiệu năng nhanh cho workload **xử lý tập dữ liệu lớn trong bộ nhớ (RAM)**:
  - CSDL quan hệ/phi quan hệ hiệu năng cao (in-memory),
  - **Cache phân tán quy mô web** (vd. **ElastiCache**),
  - CSDL in-memory cho **BI (Business Intelligence)**,
  - Ứng dụng xử lý **thời gian thực dữ liệu lớn phi cấu trúc**.
- Tên: **R** (R = RAM), ngoài ra **X1**, **High Memory**, **z1**.

**4. Storage Optimized (tối ưu lưu trữ)**
- Cho tác vụ truy cập **nhiều dữ liệu trên ổ cục bộ (local storage)**:
  - Hệ thống **OLTP** tần suất cao,
  - CSDL quan hệ và NoSQL,
  - Cache cho CSDL in-memory (vd. **Redis**),
  - **Data warehousing**,
  - **Hệ thống file phân tán**.
- Tên: **I**, **D**, **H1** (không cần nhớ).

### So sánh vài instance
| Instance | vCPU | Memory |
|---|---|---|
| t2.micro | 1 | 1 GB |
| r5.16xlarge | 64* | 512 GB → nhấn mạnh memory |
| c5d.4xlarge | 16 | 32 GB → ít RAM, nhiều CPU |

(*Giảng viên nói 16 vCPU; thực tế r5.16xlarge có 64 vCPU – xem bảng AWS.) Ngoài ra còn khác nhau về hiệu năng mạng, băng thông EBS…

Website giảng viên thích để so sánh: **ec2instances.info** – liệt kê mọi instance, giá On-Demand / Reserved trên Linux, memory, vCPU, có tìm kiếm và sắp xếp. Khi dùng AWS thực tế bạn sẽ hay dùng trang này.

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng nhớ nhanh
| Nhóm | Ký hiệu | Use case tiêu biểu (từ khóa đề thi) |
|---|---|---|
| General Purpose | **T, M** (A, Mac) | Web server, code repo, workload cân bằng |
| Compute Optimized | **C** | Batch, transcoding, HPC, ML, **gaming server**, web hiệu năng cao |
| Memory Optimized | **R, X, z, High Memory** | In-memory DB, cache, **BI**, xử lý realtime dữ liệu lớn |
| Storage Optimized | **I, D, H** | **OLTP** tần suất cao, NoSQL, data warehouse, distributed file system |
| (Accelerated Computing) | P, G, Inf, Trn… | GPU, ML training/inference (biết thêm) |

### Mẹo thi SAA
- Đề hay mô tả workload rồi hỏi loại instance → bắt **từ khóa**: "in-memory / large dataset in RAM" → **Memory**; "high CPU / HPC / transcoding" → **Compute**; "high sequential/random I/O local storage, OLTP" → **Storage**.
- Đọc tên: `<class><generation>[thuộc tính].<size>` (vd. `c5d` – chữ **d** = có instance store NVMe; `g` = Graviton; `n` = mạng cao).

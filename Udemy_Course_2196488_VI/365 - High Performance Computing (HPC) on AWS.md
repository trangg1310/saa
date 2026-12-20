# Bài 365 – High Performance Computing (HPC) trên AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Một khái niệm ngày càng phổ biến và đề sẽ hỏi: **High Performance Computing – HPC**.

### Vì sao cloud hợp với HPC
- Tạo **số lượng tài nguyên rất lớn trong chớp mắt**.
- **Rút ngắn thời gian ra kết quả** bằng cách thêm tài nguyên.
- **Chỉ trả cho phần đã dùng**; xong thì **hủy toàn bộ hạ tầng**, không tốn đồng nào.

**Ứng dụng:** **genomics**, **hóa học tính toán**, **mô hình rủi ro tài chính**, **dự báo thời tiết**, **machine learning / deep learning**, **xe tự lái**…

### 1. Quản lý & chuyển dữ liệu
- **Direct Connect**: chuyển **GB/s** dữ liệu lên cloud qua mạng **riêng, an toàn**.
- **Snowball, Snowmobile**: chuyển **PB** dữ liệu theo **đường vật lý** – chuyển lớn hoặc một lần.
- **DataSync**: cài **agent**, chuyển lượng lớn dữ liệu giữa on-prem (**NFS, SMB**) và **S3, EFS, FSx for Windows**.

### 2. Compute & Networking
- **EC2**: **CPU-optimized** hoặc **GPU-optimized** tùy loại tính toán.
- **Spot instance / Spot Fleet** để **tiết kiệm rất lớn**; **Auto Scaling** tự scale fleet.
- EC2 cần nói chuyện với nhau, tính toán phân tán → **placement group kiểu cluster** cho **hiệu năng mạng tốt nhất**: mạng **latency thấp**, ví dụ **10 Gbps**; mọi thứ **cùng rack, cùng AZ**.

### EC2 Enhanced Networking (SR-IOV)
Cho **bandwidth cao hơn**, **PPS (packet per second) cao hơn**, **latency thấp hơn**. Hai cách:
- **Cách 1 – Elastic Network Adapter (ENA)** – mới và phổ biến nhất: tốc độ mạng **tới 100 Gbps**. Phải biết khi đi thi: **ENA = EC2 Enhanced Networking**.
- **Cách 2 – Intel 82599 VF**: tới **10 Gbps** – **LEGACY**, ghi vào phòng khi gặp trong đề.

### Elastic Fabric Adapter (EFA)
- **ENA cải tiến**, **dành riêng cho HPC**, **chỉ cho Linux**.
- Tuyệt vời cho **giao tiếp giữa các node** / **workload liên kết chặt (tightly coupled)** – tính toán phân tán.
- Dùng chuẩn **MPI – Message Passing Interface**, **bỏ qua (bypass) hệ điều hành Linux** bên dưới → **latency thấp hơn nữa**, truyền **tin cậy hơn**.
- Đề thường bắt **phân biệt ENA, EFA, ENI** – phải hiểu rất rõ.

### 3. Lưu trữ
**Gắn với instance:**
- **EBS**: tới **256.000 IOPS** với **io2 Block Express**.
- **Instance store**: tới **hàng triệu IOPS**; gắn với phần cứng → **latency thấp**, nhưng **mất khi mất instance**.

**Lưu trữ mạng:**
- **S3**: lưu **blob lớn** – không phải file system.
- **EFS**: IOPS scale theo **tổng dung lượng** file system, hoặc dùng **provisioned IOPS** (provisioned throughput) để cao hơn.
- **FSx for Lustre** – file system **dành cho HPC** (Lustre = **Linux + cluster**): tối ưu HPC, **hàng triệu IOPS**, backend là **S3**.

### 4. Tự động hóa & điều phối
- **AWS Batch**: hỗ trợ **multi-node parallel job** – chạy job **trải trên nhiều EC2**. Lên lịch job dễ, tự launch EC2 tương ứng, do Batch quản lý → lựa chọn **rất phổ biến** cho HPC.
- **AWS ParallelCluster**: công cụ **quản lý cluster mã nguồn mở** để triển khai HPC trên AWS. Cấu hình bằng **file text**, rồi deploy → tự động tạo **VPC, subnet, loại cluster, loại instance**. Đề có thể hỏi: dùng **ParallelCluster cùng EFA** – có tham số trong file cấu hình để **bật EFA** trên cluster → cải thiện hiệu năng mạng → cluster HPC hiệu năng cao hơn.

HPC **không phải một dịch vụ**, mà là **tổ hợp dịch vụ và tùy chọn**.

---

## 2. Phân tích & tóm tắt kiến thức

### Bản đồ HPC

| Hạng mục | Dịch vụ |
|---|---|
| **Chuyển dữ liệu** | Direct Connect, Snowball, DataSync |
| **Compute** | EC2 CPU/GPU-optimized, **Spot/Spot Fleet**, Auto Scaling, **Cluster placement group** |
| **Mạng** | **ENA** (tới 100 Gbps), **EFA** (MPI, bypass OS) |
| **Lưu trữ** | EBS io2 Block Express, **Instance store**, S3, EFS, **FSx for Lustre** |
| **Điều phối** | **AWS Batch** (multi-node parallel), **ParallelCluster** (+EFA) |

### ENI vs ENA vs EFA (rất hay hỏi)

| | **ENI** | **ENA** | **EFA** |
|---|---|---|---|
| Là gì | Card mạng ảo (logical) trong VPC | **Enhanced Networking** (SR-IOV) | ENA + **OS-bypass** |
| Tốc độ | – | **Tới 100 Gbps** (một số loại cao hơn) | Như ENA + latency cực thấp |
| HĐH | Mọi | Mọi | **Linux** (cho OS-bypass) |
| Dùng cho | Gắn IP, SG, failover | Băng thông cao, PPS cao | **HPC tightly coupled, MPI**, ML phân tán |

### 💡 Mẹo thi SAA
- **"Workload HPC tightly coupled, MPI, latency thấp nhất giữa node"** → **EFA + cluster placement group**.
- **"Tăng bandwidth/PPS, giảm latency mạng EC2"** → **Enhanced Networking (ENA)**.
- **"File system hàng triệu IOPS cho HPC, liên kết S3"** → **FSx for Lustre**.
- **"Triển khai cluster HPC bằng file cấu hình"** → **ParallelCluster**.

> 📝 Ghi chú: **Snowmobile đã ngừng**; ENA trên một số instance mới đạt **200–400 Gbps** trở lên; **EFA hiện cũng hỗ trợ Windows** (nhưng OS-bypass/MPI vẫn chủ yếu trên Linux). AWS cũng có **AWS Parallel Computing Service (PCS)** – dịch vụ managed chạy Slurm.

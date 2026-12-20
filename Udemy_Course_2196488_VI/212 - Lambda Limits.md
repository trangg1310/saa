# Bài 212 – Giới hạn của AWS Lambda

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bạn cần biết vài **giới hạn của Lambda** trước khi đi thi, vì đề thi thích kiểm tra xem bạn có biết chúng không. Các giới hạn này **tính theo region**.

### Giới hạn khi thực thi (execution)
- **Memory**: từ **128 MB đến 10 GB**, tăng theo bước **64 MB**. Tăng memory thì có thêm **vCPU**.
- **Thời gian chạy tối đa**: **900 giây = 15 phút**. Mọi thứ dài hơn không phải use case tốt cho Lambda.
- **Biến môi trường**: tối đa **4 KB** – rất ít chỗ.
- **Không gian tạm**: nếu cần kéo file lớn khi tạo function, có dung lượng trong thư mục **/tmp**, tới **10 GB**.
- **Concurrency**: tới **1.000 lần thực thi đồng thời**; có thể **xin tăng**. Nên dùng **reserved concurrency** từ sớm.

### Giới hạn khi triển khai (deployment)
- Kích thước tối đa gói **zip nén**: **50 MB**; **giải nén**: **250 MB**. Lớn hơn (ví dụ file lớn) thì dùng **/tmp**.
- Biến môi trường: **4 KB**.

Biết các giới hạn này, khi đề hỏi kiểu: "cần **30 GB RAM**", "cần **30 phút** thực thi", hay "cần một file lớn **3 GB**"… bạn sẽ biết **Lambda không phải cách đúng** để chạy workload đó.

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng giới hạn Lambda (học thuộc)

| Nhóm | Giới hạn | Giá trị |
|---|---|---|
| Execution | **Memory** | **128 MB → 10.240 MB** (bước 1 MB hiện nay; trước đây 64 MB) |
| Execution | **Timeout** | **900 s (15 phút)** |
| Execution | **Biến môi trường** | **4 KB** |
| Execution | **/tmp (ephemeral storage)** | **512 MB (mặc định) → 10 GB** |
| Execution | **Concurrency** | **1.000** / region (xin tăng được) |
| Deployment | **Zip nén** (upload trực tiếp) | **50 MB** |
| Deployment | **Giải nén** (code + layers) | **250 MB** |
| Deployment | **Container image** | **10 GB** |

> 📝 Ghi chú: Account mới có thể có **concurrency mặc định thấp hơn 1.000** cho tới khi dùng nhiều hơn; có thể xin tăng qua Service Quotas.

### Khi nào **không** dùng Lambda

| Yêu cầu trong đề | Vì sao không | Chọn gì thay |
|---|---|---|
| Chạy **> 15 phút** | Vượt timeout | **ECS Fargate**, AWS Batch, EC2 |
| Cần **> 10 GB RAM** | Vượt memory | EC2, ECS |
| File tạm **> 10 GB** | Vượt /tmp | EFS mount vào Lambda, hoặc EC2 |
| Gói code **rất lớn** | Vượt 250 MB | **Container image** (10 GB) hoặc ECS |

### 💡 Mẹo thi SAA
- Hai con số hay hỏi nhất: **15 phút** và **10 GB RAM**.
- Biến môi trường chỉ **4 KB** → secret lớn để ở **Secrets Manager / SSM Parameter Store**.

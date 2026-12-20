# Bài 378 – AWS Batch

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**AWS Batch** – dịch vụ được đặt tên theo đúng việc nó làm: dịch vụ **xử lý batch fully managed** ở **mọi quy mô**. Chạy hiệu quả **hàng trăm nghìn job batch** trên AWS rất dễ.

### Batch job là gì
- Job **có điểm bắt đầu và kết thúc**, ngược với job **liên tục / streaming** không bao giờ kết thúc.
- Ví dụ: bắt đầu **1:00 sáng**, kết thúc **3:00 sáng** – có thời điểm diễn ra.

### Cách hoạt động
- Batch **tự động launch EC2** hoặc **Spot instance** cho phù hợp với tải.
- **Cấp đúng lượng compute và memory** để xử lý **batch queue**; bạn chỉ cần **submit hoặc lên lịch** job vào queue, Batch lo phần còn lại.
- Định nghĩa job bằng **Docker image**, chạy trên **ECS, EKS, hoặc Fargate**.
- Tự scale đúng số EC2/Spot → **tối ưu chi phí**, ít bận tâm hạ tầng, chỉ tập trung vào job.

### Ví dụ
Xử lý **ảnh người dùng upload lên S3** theo kiểu batch:
- Ảnh vào **S3** → kích hoạt **Batch job**.
- Batch có **ECS cluster** gồm **EC2 hoặc Spot instance**, đảm bảo đúng số instance theo tải trong batch queue.
- Instance chạy **Docker image** làm việc (ví dụ áp filter cho ảnh) → đưa object đã xử lý vào **bucket S3 khác**.

### Batch vs Lambda
**Lambda:**
- **Giới hạn thời gian 15 phút**;
- Chỉ **một số ngôn ngữ** lập trình;
- **Dung lượng đĩa tạm hạn chế**;
- **Serverless**.

**Batch:**
- **Không giới hạn thời gian** vì chạy trên EC2;
- **Bất kỳ runtime** nào, miễn đóng gói thành **Docker image**;
- Lưu trữ dựa trên storage của EC2: **EBS** hoặc **instance store** – nhiều hơn Lambda rất nhiều;
- **Không phải serverless**, là dịch vụ **managed** dựa trên EC2 thật, nhưng **AWS quản lý** EC2 nên không lo auto scaling.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
S3 upload ─► (EventBridge/Lambda) ─► Submit job ─► Batch Job Queue
                                                     │
                               Compute Environment (EC2 / Spot / Fargate, tự scale)
                                                     │ chạy Docker image
                                                     ▼
                                              S3 bucket đầu ra
```

### Lambda vs Batch (hay hỏi)

| | **Lambda** | **AWS Batch** |
|---|---|---|
| Thời gian chạy | **≤ 15 phút** | **Không giới hạn** |
| Runtime | Runtime hỗ trợ (hoặc container image) | **Bất kỳ** (Docker) |
| Đĩa | `/tmp` hạn chế | **EBS / instance store** |
| Mô hình | **Serverless** | **Managed** trên EC2/Spot/Fargate |
| Tiết kiệm | Trả theo ms | **Spot instance** |

### 💡 Mẹo thi SAA
- **"Job xử lý chạy hàng giờ, dùng Docker, tiết kiệm bằng Spot"** → **AWS Batch**.
- **"Tác vụ ngắn < 15 phút, theo sự kiện"** → **Lambda**.
- **"Job HPC chạy trên nhiều node"** → **Batch multi-node parallel jobs**.

> 📝 Ghi chú: Lambda hiện hỗ trợ **container image** (tới 10 GB) và `/tmp` tới **10 GB**, nhưng giới hạn **15 phút** vẫn giữ nguyên.

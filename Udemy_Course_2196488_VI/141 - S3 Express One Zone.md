# Bài 141 – S3 Express One Zone

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Thêm một storage class nữa, được tách thành bài riêng vì khá khác: **S3 Express One Zone** – **hiệu năng cao**, nhưng **chỉ trong một AZ**.

- Object **không** lưu trên bucket S3 thông thường, mà trong **directory bucket** – một **loại bucket S3 đặc biệt**.
- Bucket này **không phân tán qua nhiều AZ**, mà nằm ở **một AZ duy nhất**, và **bạn chọn AZ nào**.
- Vì là loại bucket khác nên có storage class khác.

**Hiệu năng:**
- Xử lý **hàng trăm nghìn request/giây** với **độ trễ một chữ số mili-giây (single-digit ms)**.
- Khoảng **nhanh hơn 10 lần** S3 Standard, **rẻ hơn khoảng 50%** (chi phí request).
- Durability tốt, nhưng **availability thấp hơn** vì chỉ có một AZ (thay vì 3 AZ có replication). Có sự cố ở AZ đó → **bị ảnh hưởng trực tiếp**.

**Ý tưởng:** **đặt storage và compute cùng một AZ (co-locate)** → **giảm độ trễ**, có thể **giảm chi phí mạng**.

**Use cases:** ứng dụng **nhạy độ trễ**, **xử lý dữ liệu lớn**, **huấn luyện AI/ML**, **mô hình tài chính**, **xử lý media**, **HPC**. Tích hợp tốt với **SageMaker Model Training, Athena, EMR, Glue**…

---

## 2. Tóm tắt kiến thức

| Đặc điểm | S3 Express One Zone |
|---|---|
| Loại bucket | **Directory bucket** |
| Vị trí | **1 AZ** do bạn chọn |
| Hiệu năng | Hàng trăm nghìn req/s, **single-digit ms** |
| So với Standard | **~10× nhanh hơn**, **~50% rẻ hơn** (request) |
| Availability | Thấp hơn (1 AZ) |
| Lợi ích | Co-locate với compute → giảm latency & phí mạng |
| Use case | AI/ML training, HPC, financial modeling, media, analytics (SageMaker, Athena, EMR, Glue) |

### Mẹo thi SAA
- "Latency cực thấp cho dữ liệu S3, compute ở cùng AZ, ML training/HPC" → **S3 Express One Zone**.

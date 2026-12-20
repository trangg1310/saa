# Bài 173 – Thực hành AWS Snow Family

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Đi qua quy trình **đặt hàng** thiết bị Snow (không đặt thật) để xem các tùy chọn.

1. **Job name**: vd. `my-import-job`.
2. **Job type**:
   - **Import into Amazon S3**: AWS gửi Snowball cho bạn, bạn nạp dữ liệu rồi gửi trả AWS (use case rất tốt).
   - **Export from Amazon S3**: dữ liệu từ S3 được nạp vào Snowball rồi gửi tới bạn.
   - **Local compute and storage only**: chỉ **edge computing**.
   → Chọn **Import into Amazon S3**.
3. **Snow devices**: **Snowball Edge Storage Optimized (210 TB)** hoặc **Compute Optimized**. Danh sách thiết bị có thể thay đổi theo thời gian (nhiều thiết bị trước đây đã bị ngừng), nhưng với đề thi thế này là đủ.
4. **Pricing option**: **On-demand** (tính theo ngày).
5. **Storage type**: **S3** data transfer → chọn **bucket đích** để nạp dữ liệu vào.
6. **Features and options**: không chọn.
7. **Security**: cách **mã hóa** dữ liệu; **service access** – chọn **service role** có quyền với S3 (tạo service-linked role) để thiết bị Snow được ghi vào bucket.
8. **Shipping address**: địa chỉ nhận thiết bị; **tốc độ giao hàng** **1 ngày** hoặc **2 ngày**.
9. **Notifications**: theo dõi trạng thái job.
10. **Job summary** → hoàn tất.

Sau đó bạn nhận **Snowball Edge**, nạp dữ liệu, rồi gửi trả AWS bằng **nhãn vận chuyển đi kèm**.

---

## 2. Tóm tắt

| Bước | Lựa chọn |
|---|---|
| Job type | **Import into S3** / Export from S3 / Local compute & storage |
| Device | Storage Optimized (210 TB) / Compute Optimized |
| Pricing | On-demand |
| Destination | S3 bucket |
| Security | KMS encryption + **service role** |
| Shipping | 1-day / 2-day |

💡 Quy trình: **Order → nhận thiết bị → copy dữ liệu → gửi trả → AWS import vào S3**.

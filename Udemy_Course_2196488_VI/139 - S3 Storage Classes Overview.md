# Bài 139 – Tổng quan S3 Storage Classes

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Các storage class của S3 (**phải biết cho kỳ thi**):
- **S3 Standard – General Purpose**
- **S3 Standard – Infrequent Access (IA)**
- **S3 One Zone – Infrequent Access**
- **S3 Glacier Instant Retrieval**
- **S3 Glacier Flexible Retrieval**
- **S3 Glacier Deep Archive**
- **S3 Intelligent-Tiering**

Khi tạo object, có thể **chọn class**, **đổi class thủ công**, hoặc dùng **S3 Lifecycle configurations** để **tự động chuyển** object giữa các class.

### Durability và Availability
- **Durability (độ bền)**: khả năng object **bị mất**. S3 có durability rất cao – **11 số 9 (99,999999999%)**. Trung bình lưu **10 triệu object** thì **10.000 năm mới mất 1 object**. **Giống nhau cho mọi storage class**.
- **Availability (độ sẵn sàng)**: dịch vụ sẵn sàng tới đâu – **tùy storage class**. Vd. S3 Standard **99,99%** → khoảng **53 phút/năm** không khả dụng (sẽ gặp lỗi khi làm việc với dịch vụ) → cần tính tới khi phát triển ứng dụng.

### S3 Standard – General Purpose
- Availability **99,99%**.
- Dùng cho **dữ liệu truy cập thường xuyên**; **mặc định**.
- **Độ trễ thấp, thông lượng cao**.
- Chịu được **2 sự cố cơ sở hạ tầng đồng thời** phía AWS.
- Use cases: **phân tích big data**, **ứng dụng mobile & gaming**, **phân phối nội dung**.

### S3 Infrequent Access
Dữ liệu **ít truy cập** nhưng cần **truy cập nhanh khi cần**. **Rẻ hơn** S3 Standard, nhưng **có phí truy xuất (retrieval)**.
- **S3 Standard-IA**: availability **99,9%**. Use cases: **Disaster Recovery, backups**.
- **S3 One Zone-IA**: durability cao **trong một AZ duy nhất** – **mất dữ liệu nếu AZ bị phá hủy**. Availability **99,5%**. Use cases: lưu **bản sao phụ của backup** dữ liệu on-premises, hoặc **dữ liệu có thể tạo lại**.

### Glacier Storage Classes
Lưu trữ object **chi phí thấp** cho **archive và backup**. Giá = **phí lưu trữ + phí truy xuất**.
- **Glacier Instant Retrieval**: truy xuất **mili-giây** – vd. dữ liệu truy cập **mỗi quý một lần**. **Thời gian lưu tối thiểu 90 ngày**. Backup nhưng cần truy cập trong mili-giây.
- **Glacier Flexible Retrieval** (trước đây gọi là **Amazon S3 Glacier**):
  - **Expedited**: **1–5 phút**.
  - **Standard**: **3–5 giờ**.
  - **Bulk**: **5–12 giờ**, **miễn phí**.
  - Lưu tối thiểu **90 ngày**.
  - "Instant" = lấy ngay; "Flexible" = chấp nhận chờ tới ~12 giờ.
- **Glacier Deep Archive**: cho **lưu trữ dài hạn**:
  - **Standard**: **12 giờ**.
  - **Bulk**: **48 giờ**.
  - **Chi phí thấp nhất**; lưu tối thiểu **180 ngày**.

### S3 Intelligent-Tiering
- **Tự động chuyển object** giữa các access tier **theo mẫu sử dụng**.
- Có **phí giám sát hằng tháng nhỏ** và **phí auto-tiering**.
- **Không có phí truy xuất (retrieval)**.
- Các tier:
  - **Frequent Access** (tự động): tier mặc định.
  - **Infrequent Access** (tự động): object **không truy cập 30 ngày**.
  - **Archive Instant Access** (tự động): **không truy cập 90 ngày**.
  - **Archive Access** (tùy chọn): cấu hình **90 → 700+ ngày**.
  - **Deep Archive Access** (tùy chọn): cấu hình **180 → 700+ ngày**.
- → "Ngồi thư giãn" để S3 tự di chuyển object.

Bảng so sánh: durability **11 số 9 ở mọi class**; availability giảm khi số AZ giảm; có thời gian lưu tối thiểu… Không cần nhớ hết số, nhưng hiểu tên class thì sẽ hiểu được bảng.

---

## 2. Bảng tổng hợp (rất quan trọng)

| Class | Availability | AZ | Lưu tối thiểu | Truy xuất | Phí retrieval | Use case |
|---|---|---|---|---|---|---|
| **Standard** | 99,99% | ≥3 | — | ms | Không | Dữ liệu dùng thường xuyên |
| **Intelligent-Tiering** | 99,9% | ≥3 | — | ms (tier archive: chờ) | **Không** (có phí monitoring) | **Không rõ mẫu truy cập** |
| **Standard-IA** | 99,9% | ≥3 | 30 ngày | ms | Có | DR, backup |
| **One Zone-IA** | 99,5% | **1** | 30 ngày | ms | Có | Backup phụ, dữ liệu **tạo lại được** |
| **Glacier Instant** | 99,9% | ≥3 | **90 ngày** | **ms** | Có | Archive truy cập ~1 lần/quý |
| **Glacier Flexible** | 99,99% | ≥3 | **90 ngày** | Expedited 1–5 phút · Standard 3–5h · Bulk 5–12h (free) | Có | Archive |
| **Glacier Deep Archive** | 99,99% | ≥3 | **180 ngày** | Standard 12h · Bulk 48h | Có | Lưu trữ dài hạn, **rẻ nhất** |

**Durability: 99,999999999% (11 số 9) cho mọi class.**

### Mẹo thi SAA
- "Không biết mẫu truy cập" → **Intelligent-Tiering**.
- "Dữ liệu có thể tạo lại, rẻ, ít truy cập" → **One Zone-IA**.
- "Archive, cần lấy trong ms" → **Glacier Instant Retrieval**.
- "Archive, chờ vài giờ được" → **Glacier Flexible**; "rẻ nhất, chờ 12–48h" → **Deep Archive**.
- "Lưu 7–10 năm vì compliance" → **Glacier Deep Archive**.

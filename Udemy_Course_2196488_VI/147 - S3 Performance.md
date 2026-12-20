# Bài 147 – Hiệu năng S3 (S3 Performance)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Hiệu năng cơ bản (Baseline)
- S3 **tự động mở rộng** tới số lượng request rất lớn, **độ trễ 100–200 ms** để nhận byte đầu tiên.
- Số request mỗi giây:
  - **3.500 PUT/COPY/POST/DELETE** mỗi giây **mỗi prefix**.
  - **5.500 GET/HEAD** mỗi giây **mỗi prefix**.
- **Không giới hạn số prefix** trong bucket → hiệu năng rất cao.

**Prefix là gì?** Là phần **giữa tên bucket và tên file**:
- `bucket/folder1/sub1/file` → prefix `/folder1/sub1/`
- `bucket/folder1/sub2/file` → prefix `/folder1/sub2/`
- `bucket/1/file` → prefix `/1/`
- `bucket/2/file` → prefix `/2/`

Mỗi prefix có riêng 3.500 PUT và 5.500 GET/giây. Nếu **phân bố đọc đều qua 4 prefix** trên → đạt **22.000 request GET/HEAD mỗi giây**.

### Tối ưu upload – Multi-Part Upload
- **Khuyến nghị** cho file **> 100 MB**, **bắt buộc** cho file **> 5 GB**.
- **Song song hóa upload** → tăng tốc truyền, tận dụng tối đa băng thông.
- Chia file lớn thành **các phần nhỏ**, upload **song song** lên S3; khi đủ phần, S3 **ghép lại** thành file lớn.

### S3 Transfer Acceleration
- Dùng cho **upload và download**.
- Tăng tốc truyền bằng cách gửi file tới **AWS edge location**, rồi edge location **chuyển tiếp** dữ liệu tới bucket ở Region đích. Hiện có **200+ edge locations** (nhiều hơn số Region).
- **Tương thích với multi-part upload**.
- Ví dụ: file ở **Mỹ**, upload lên bucket ở **Úc** → upload tới **edge location ở Mỹ** (rất nhanh, qua internet công cộng một đoạn ngắn) → từ edge location tới bucket ở Úc qua **mạng private AWS nhanh**.
- → **Giảm tối đa đoạn đi qua internet công cộng**, **tăng tối đa đoạn đi qua mạng AWS**.

### Tối ưu download – S3 Byte-Range Fetches
- **Song song hóa GET** bằng cách lấy **các dải byte cụ thể** của file.
- **Chịu lỗi tốt hơn**: dải byte nào lỗi thì chỉ cần **thử lại dải nhỏ** đó.
- **Use case 1 – tăng tốc download**: file lớn → request phần đầu, phần giữa, phần cuối theo byte range, **song song**.
- **Use case 2 – chỉ lấy một phần file**: vd. biết **50 byte đầu** là **header** chứa thông tin file → chỉ request byte range đó → lấy thông tin rất nhanh.

---

## 2. Tóm tắt kiến thức

| Chỉ số | Giá trị |
|---|---|
| Latency byte đầu | 100–200 ms |
| PUT/COPY/POST/DELETE | **3.500 req/s/prefix** |
| GET/HEAD | **5.500 req/s/prefix** |
| Số prefix | Không giới hạn |

| Kỹ thuật | Dùng khi | Hướng |
|---|---|---|
| **Multi-Part Upload** | > 100 MB (khuyến nghị), **> 5 GB (bắt buộc)** | Upload |
| **Transfer Acceleration** | Upload/download **xa Region** (qua edge location) | Cả hai |
| **Byte-Range Fetches** | Download song song / chỉ đọc một phần | Download |

### Mẹo thi SAA
- "Tăng throughput đọc" → **phân bố object qua nhiều prefix**.
- "Upload từ xa (khác châu lục) chậm" → **Transfer Acceleration**.
- "Chỉ đọc header của file lớn" → **Byte-Range Fetch**.
- Lưu ý: dùng **SSE-KMS** có thể bị giới hạn bởi **KMS quota** (bài 150).

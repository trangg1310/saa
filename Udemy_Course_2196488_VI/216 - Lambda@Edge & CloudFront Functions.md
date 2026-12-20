# Bài 216 – Lambda@Edge & CloudFront Functions

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **tùy biến tại Edge (Customization At The Edge)**. Ta triển khai function và ứng dụng ở một region cụ thể, nhưng khi dùng **CloudFront**, các **Edge location** phân phối nội dung. Đôi khi ứng dụng hiện đại cần **chạy một ít logic tại Edge** trước khi tới ứng dụng.

Đó là **Edge Functions** – đoạn code bạn viết và **gắn vào CloudFront distribution**, để chạy **gần người dùng** nhằm **giảm độ trễ**. CloudFront có hai loại: **CloudFront Functions** và **Lambda@Edge**. Cần hiểu khi nào cần chúng và khác nhau thế nào.

Với Edge Functions: **không quản lý server**, **triển khai toàn cầu**, dùng để **tùy biến nội dung CDN** từ CloudFront, **chỉ trả theo mức dùng**, **hoàn toàn serverless**.

### Use case
- **Bảo mật và quyền riêng tư** website;
- **Ứng dụng web động tại Edge**;
- **SEO** (tối ưu công cụ tìm kiếm);
- **Định tuyến thông minh** giữa các origin và data center;
- **Chặn bot** tại Edge;
- **Biến đổi ảnh thời gian thực** tại Edge;
- **A/B testing**;
- **Xác thực & phân quyền** người dùng;
- **Ưu tiên người dùng**, **theo dõi & phân tích** người dùng…

### Luồng request trong CloudFront
1. Client gửi request tới CloudFront → **Viewer Request**;
2. CloudFront gửi request tới origin → **Origin Request**;
3. Origin trả lời CloudFront → **Origin Response**;
4. CloudFront gửi response cho client → **Viewer Response**.

### CloudFront Functions
- Function **nhẹ**, viết bằng **JavaScript**, sửa **viewer request và viewer response**.
- Dùng cho tùy biến CDN **quy mô cao, nhạy độ trễ**: thời gian khởi động **dưới 1 mili-giây**, quy mô **hàng triệu request/giây**.
- Chỉ sửa **viewer request** (sau khi CloudFront nhận request từ viewer) và **viewer response** (trước khi CloudFront trả response cho viewer).
- Là **tính năng gốc của CloudFront**, toàn bộ code quản lý ngay trong CloudFront.

### Lambda@Edge
- Function viết bằng **Node.js hoặc Python**, scale tới **hàng nghìn request/giây**.
- Sửa được **tất cả**: **viewer request**, **origin request** (trước khi CloudFront gửi tới origin), **origin response** (sau khi CloudFront nhận từ origin), **viewer response**.
- Viết function ở **một region là us-east-1** – cùng region nơi quản lý CloudFront distribution – rồi CloudFront **nhân bản** function tới mọi location.

### So sánh
- **Runtime**: JavaScript (CloudFront Functions) vs Node.js & Python (Lambda@Edge).
- **Quy mô**: **hàng triệu** req/s vs **hàng nghìn** req/s.
- **Điểm kích hoạt**: CloudFront Functions **chỉ phía viewer**; Lambda@Edge cả **viewer và origin**.
- **Thời gian chạy tối đa**: **< 1 ms** (CloudFront Functions – rất nhanh, rất đơn giản) vs **5–10 giây** (Lambda@Edge – làm được nhiều logic).

### Use case của từng loại
**CloudFront Functions:**
- **Chuẩn hóa cache key**: biến đổi thuộc tính request để tạo cache key tối ưu;
- **Thao tác header**: chèn/sửa/xóa HTTP header của request/response;
- **URL rewrite hoặc redirect**;
- **Phân quyền request**: tạo và xác thực **JWT token** để cho phép/từ chối request.
Tất cả chạy **dưới 1 ms**.

**Lambda@Edge:**
- Thời gian chạy dài hơn, tới **10 giây**;
- **CPU và memory điều chỉnh được** → load nhiều thư viện, code có thể phụ thuộc **thư viện bên thứ ba**, ví dụ **AWS SDK** để truy cập dịch vụ AWS khác;
- **Truy cập mạng** tới dịch vụ bên ngoài để xử lý dữ liệu → tích hợp lớn;
- **Truy cập file system** hoặc **body của HTTP request** → tùy biến sâu hơn.

---

## 2. Phân tích & tóm tắt kiến thức

### Bốn điểm can thiệp
```text
Client ──(1) Viewer Request──► CloudFront ──(2) Origin Request──► Origin
Client ◄─(4) Viewer Response── CloudFront ◄─(3) Origin Response── Origin

CloudFront Functions: chỉ (1) và (4)
Lambda@Edge:          (1) (2) (3) (4)
```

### Bảng so sánh (học thuộc)

| | **CloudFront Functions** | **Lambda@Edge** |
|---|---|---|
| Runtime | **JavaScript** | **Node.js, Python** |
| Quy mô | **Hàng triệu** req/s | **Hàng nghìn** req/s |
| Trigger | **Viewer** request/response | **Viewer + Origin** request/response |
| Thời gian chạy tối đa | **< 1 ms** | **5 s** (viewer) – **30 s** (origin) |
| Memory | 2 MB | 128 MB – 10 GB |
| Network / file system / request body | ❌ | ✅ |
| Truy cập AWS SDK, thư viện ngoài | ❌ | ✅ |
| Nơi viết code | Trong CloudFront | **us-east-1**, nhân bản toàn cầu |
| Giá | Rẻ hơn (~1/6) | Đắt hơn |

> 📝 Ghi chú: Bài giảng nói Lambda@Edge chạy 5–10 giây; tài liệu AWS hiện ghi **5 s cho viewer trigger** và **30 s cho origin trigger**.

### Chọn loại nào

| Nhu cầu | Chọn |
|---|---|
| Chuẩn hóa cache key, sửa header, rewrite/redirect URL, kiểm tra JWT | **CloudFront Functions** |
| Gọi dịch vụ ngoài / AWS SDK, xử lý body, cần nhiều CPU/RAM, logic dài | **Lambda@Edge** |
| Sửa **origin request/response** | **Lambda@Edge** |

### 💡 Mẹo thi SAA
- **"Logic đơn giản, cực nhanh, cực nhiều request, ở viewer"** → **CloudFront Functions**.
- **"Cần gọi dịch vụ khác / thư viện / sửa ở phía origin"** → **Lambda@Edge**.
- Lambda@Edge phải tạo ở **us-east-1**.

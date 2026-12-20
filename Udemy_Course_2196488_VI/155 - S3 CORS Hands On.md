# Bài 155 – Thực hành S3 CORS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Chuẩn bị index.html
Mở `index.html`: một đoạn đã bị comment để demo CORS. Tới **dòng 13**, xóa các ký tự comment trước `<div>`, và sau `</script>` xóa `-->` → bật đoạn CORS.

Giờ trang sẽ hiển thị "Hello world, I love coffee" + ảnh, rồi một **script fetch** thêm một trang HTML phụ (`extra-page.html`) và hiển thị bên dưới – trang phụ ghi "**This extra page has been successfully loaded**".

### Cùng origin – chạy bình thường
Upload `extra-page.html` và `index.html` vào bucket gốc. Mở **website endpoint** → thấy "I love coffee, Hello world!", ảnh coffee, và "This extra page has been successfully loaded" → fetch **cùng origin** thành công (cả hai file cùng bucket).

### Tạo bucket thứ hai (origin khác)
- Tạo bucket `demo-other-origin-stephane` ở **Region khác** (vd. **Canada**) để chứng minh là server khác.
- **Bỏ chặn mọi public access**.
- **Properties → Static website hosting → Enable**, index document `index.html` (dù không có file này).
- **Permissions → Bucket policy**: copy policy public từ trước, **đổi ARN** trong Resource sang bucket mới → Save (sửa lỗi ký tự nếu có).
- Upload `extra-page.html` vào bucket này → mở Object URL → hiển thị được, file public.

### Gây lỗi CORS
- **Xóa** `extra-page.html` khỏi bucket gốc. Refresh trang → **404 Not Found** cho extra page.
- Lấy **website URL** của bucket thứ hai + `/extra-page.html` → sửa `index.html` để **fetch URL đầy đủ** này → sẽ kích hoạt **cross-origin request**.
- Upload lại `index.html` vào bucket gốc (ghi đè).
- Mở trang, bật **Developer Tools** (More tools → Developer tools), refresh → trang không hiển thị lỗi, nhưng **Console** có dòng nhỏ: "**Cross-Origin Request Blocked**… CORS header **`Access-Control-Allow-Origin` missing**" → bucket thứ hai **chưa cấu hình CORS** nên trình duyệt chặn.

### Sửa bằng CORS
Bucket thứ hai → **Permissions** → kéo xuống **Cross-origin resource sharing (CORS)** → **Edit** → dán cấu hình JSON:
```json
[
  {
    "AllowedHeaders": ["Authorization"],
    "AllowedMethods": ["GET"],
    "AllowedOrigins": ["http://<website-endpoint-của-bucket-gốc>"],
    "ExposeHeaders": [],
    "MaxAgeSeconds": 3000
  }
]
```
- **AllowedOrigins**: URL website của **bucket đầu tiên**, dạng `http://...`, **không có `/` ở cuối** → Save.

### Kết quả
Refresh trang → "**This extra page has been successfully loaded**". Tab **Network** → request tới extra page → **Response headers** có:
- `Access-Control-Allow-Methods: GET`
- `Access-Control-Allow-Origin: <origin của bucket đầu>`
→ Các header này cho phép cross-origin request.

Có thể hơi nâng cao, nhưng đề thi chỉ hỏi CORS ở mức tổng quan; demo giúp trả lời dễ dàng.

---

## 2. Tóm tắt

| Bước | Kết quả |
|---|---|
| extra-page cùng bucket | ✅ Same origin |
| extra-page ở bucket khác, chưa CORS | ❌ "Cross-Origin Request Blocked" |
| Thêm CORS (AllowedOrigins = bucket gốc) trên **bucket khác** | ✅ Có `Access-Control-Allow-Origin` |

### Lưu ý
- CORS đặt ở **bucket bị gọi tới**.
- AllowedOrigins **không có dấu `/` cuối**.
- Kiểm tra lỗi CORS trong **Console** và header trong **Network** của DevTools.

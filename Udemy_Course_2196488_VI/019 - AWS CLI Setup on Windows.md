# Bài 019 – Cài đặt AWS CLI trên Windows

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Chúng ta sẽ cài AWS CLI trên Windows. Tìm Google "aws cli install windows", chọn hướng dẫn cài **AWS CLI version 2** trên Windows – đây là bản mới nhất. So với version 1 không khác nhiều: hiệu năng và khả năng được cải thiện, nhưng **API hoàn toàn giống nhau**, và có trình cài đặt tốt hơn.

Kéo xuống phần **Install on Windows**: cài đơn giản bằng **MSI installer**. Bấm link tải MSI, chạy file cài:
- Next → chấp nhận điều khoản → Next → Install → đợi.
- Cho phép quyền khi Windows hỏi.
- Finish.

Mở **Command Prompt** và gõ:

```
aws --version
```

Nếu nhận kết quả dạng `aws-cli/2.x.x Python/... Windows/...` – phiên bản bắt đầu bằng **2** – nghĩa là AWS CLI đã cài đúng trên Windows.

Lưu ý: muốn **nâng cấp** AWS CLI, chỉ cần **tải lại MSI installer và chạy lại**, nó sẽ tự nâng cấp.

---

## 2. Tóm tắt

| Bước | Thao tác |
|---|---|
| 1 | Tải **AWS CLI v2 MSI installer** từ trang chính thức AWS |
| 2 | Chạy MSI: Next → Accept → Install → Finish |
| 3 | Mở Command Prompt / PowerShell, chạy `aws --version` |
| 4 | Thấy `aws-cli/2...` → thành công |
| Nâng cấp | Tải & chạy lại MSI |

**Lưu ý:**
- Nếu lệnh `aws` không nhận, hãy **mở lại terminal** (để cập nhật biến PATH).
- Bài này mang tính cài đặt, **không có trong đề thi**.

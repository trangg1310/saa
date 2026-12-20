# Bài 020 – Cài đặt AWS CLI trên macOS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cài AWS CLI trên Mac: tìm Google và chọn hướng dẫn **Installing the AWS CLI version 2 on macOS**, rồi làm theo.

Kéo xuống phần hướng dẫn: tải file **.pkg** – đây là trình cài đặt có giao diện đồ họa.
- Mở file pkg → Continue, Continue, Continue → Agree.
- Chọn **Install for all users on this computer** → Continue → Install.
- Đợi ghi file xong → cài đặt thành công → có thể chuyển installer vào Thùng rác.

Kiểm tra: mở **Terminal** (giảng viên dùng **iTerm**, một terminal miễn phí trên Mac) và gõ:

```
aws --version
```

Nếu nhận được kết quả như `aws-cli/2.0.10 ...` nghĩa là đã cài đúng. Nếu gặp lỗi, hãy xem hướng dẫn chính thức – sẽ có câu trả lời.

---

## 2. Tóm tắt

| Bước | Thao tác |
|---|---|
| 1 | Tải **AWS CLI v2 .pkg** cho macOS |
| 2 | Chạy installer, chọn cài cho tất cả user |
| 3 | Mở Terminal / iTerm, chạy `aws --version` |
| 4 | Thấy `aws-cli/2...` → thành công |

**Lưu ý:** cách khác là dùng Homebrew (`brew install awscli`). Bài cài đặt, **không có trong đề thi**.

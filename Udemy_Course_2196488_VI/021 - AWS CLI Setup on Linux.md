# Bài 021 – Cài đặt AWS CLI trên Linux

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cài AWS CLI trên Linux: tìm Google, chọn **Installing the AWS CLI version 2 on Linux** (bản mới nhất), kéo xuống phần cài đặt. Chỉ cần chạy **ba lệnh**:

1. **Tải file zip** – copy lệnh, dán vào terminal, nó sẽ tải bộ cài về.
2. **Giải nén** – copy lệnh unzip và chạy.
3. **Chạy installer với quyền root** – dùng `sudo ./aws/install`, nhập mật khẩu, quá trình cài tiến hành.

Sau đó có thể chạy `/usr/local/bin/aws --version`, hoặc đơn giản `aws --version` nếu `/usr/local/bin` nằm trong PATH. Kết quả hiển thị `aws-cli/2.x.x` (phiên bản tùy thời điểm bạn cài), kèm Python, Linux và Botocore → đã sẵn sàng.

Khi lệnh này chạy được, bạn có thể chạy mọi lệnh AWS CLI và tiếp tục các bài sau. Nếu gặp lỗi, đọc hướng dẫn chính thức.

---

## 2. Tóm tắt – các lệnh (bản x86_64)

```bash
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
aws --version
```

- Máy ARM (aarch64) dùng file `awscli-exe-linux-aarch64.zip`.
- Nâng cấp: chạy lại với `sudo ./aws/install --update`.
- Bài cài đặt, **không có trong đề thi**.

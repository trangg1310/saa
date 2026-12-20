# Bài 018 – AWS Access Keys, CLI và SDK

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Đến giờ ta đã truy cập AWS qua **Management Console** (giao diện web). Thực ra có **ba cách** truy cập AWS:

1. **AWS Management Console** – bảo vệ bằng **username + password** (+ có thể MFA).
2. **AWS CLI (Command Line Interface)** – cài trên máy tính, bảo vệ bằng **access keys**. Access keys là thông tin xác thực ta sẽ tải về, cho phép truy cập AWS từ terminal.
3. **AWS SDK (Software Development Kit)** – dùng khi muốn gọi API AWS **từ trong code ứng dụng**. Cũng được bảo vệ bằng **chính access keys đó**.

**Tạo access keys thế nào?** Qua Management Console. **Mỗi user tự chịu trách nhiệm** cho access keys của mình. Access keys là **bí mật như mật khẩu** – đừng chia sẻ cho đồng nghiệp, vì họ có thể tự tạo access keys của họ.

- **Access Key ID** ≈ **username**.
- **Secret Access Key** ≈ **password**.
- Không chia sẻ với bất kỳ ai.

Trong Console có nút tạo access key, và bạn được tải về **ngay lúc đó**. Ví dụ một access key ID và secret access key giả – khi nạp vào CLI, chúng cho phép truy cập AWS API. Một lần nữa: để tránh sự cố bảo mật khi học hay đi làm, **đừng chia sẻ access keys**, chúng là riêng tư.

**CLI là gì?** Nếu bạn mới với cloud, lập trình hay IT, có thể chưa biết CLI. CLI là giao diện dòng lệnh; **AWS CLI** là công cụ cho phép tương tác với các dịch vụ AWS bằng lệnh trong shell. Ví dụ khi thấy lệnh như `aws s3 cp ...` và nó trả kết quả – đó là CLI; gọi là AWS CLI vì mọi lệnh bắt đầu bằng `aws`.

- CLI cho **truy cập trực tiếp vào public API** của các dịch vụ AWS.
- Có thể viết **script** để quản lý tài nguyên và **tự động hóa** công việc.
- CLI là **mã nguồn mở**, có trên GitHub.
- Là **lựa chọn thay thế** cho Management Console – có người chỉ dùng CLI.

**SDK là gì?** Là một bộ **thư viện theo từng ngôn ngữ lập trình**, cho phép truy cập và quản lý dịch vụ AWS **bằng lập trình**. Khác với CLI, SDK không dùng trong terminal mà được **nhúng vào ứng dụng** bạn viết.

- Hỗ trợ nhiều ngôn ngữ: JavaScript, Python, PHP, .NET, Ruby, Java, Go, Node.js, C++…
- **Mobile SDK**: Android, iOS.
- **IoT Device SDK**: cho thiết bị Internet of Things (cảm biến nhiệt, khóa thông minh…).

Ví dụ: chính **AWS CLI** được xây dựng trên **AWS SDK cho Python, tên là Boto** (boto3/botocore).

Bài tiếp theo sẽ thực hành cài CLI và dùng access keys.

---

## 2. Phân tích & tóm tắt kiến thức

### So sánh 3 cách truy cập AWS

| Cách truy cập | Dùng ở đâu | Xác thực bằng |
|---|---|---|
| **Management Console** | Trình duyệt web | Username + Password (+ MFA) |
| **AWS CLI** | Terminal / script | **Access Keys** |
| **AWS SDK** | Trong code ứng dụng | **Access Keys** (hoặc IAM Role) |

### Access Keys
- **Access Key ID** ~ username, **Secret Access Key** ~ password.
- Secret chỉ hiển thị/tải về **một lần** khi tạo.
- **Không bao giờ** chia sẻ, commit lên Git, hay nhúng cứng trong code.

### Mẹo thi & thực tế
- Ứng dụng chạy **trên EC2/Lambda** cần gọi AWS → **dùng IAM Role**, **không** lưu access keys trên máy (bài 025).
- Lộ access keys → **vô hiệu hóa/xóa key ngay**, tạo key mới (rotate).
- Đề thi có thể hỏi "công cụ nào cho phép gọi AWS từ code ứng dụng?" → **SDK**; "tự động hóa bằng script trong terminal?" → **CLI**.

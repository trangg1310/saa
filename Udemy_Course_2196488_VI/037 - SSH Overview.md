# Bài 037 – Tổng quan SSH

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Ta đến một phần khó hơn khi làm việc trên cloud: **làm sao kết nối vào máy chủ** để bảo trì hoặc thao tác. Với máy chủ Linux, ta dùng **SSH (Secure Shell)**.

Tùy hệ điều hành máy bạn, có cách khác nhau:

| Hệ điều hành | SSH | PuTTY | EC2 Instance Connect |
|---|---|---|---|
| Mac | ✅ | | ✅ |
| Linux | ✅ | | ✅ |
| Windows < 10 | | ✅ | ✅ |
| Windows ≥ 10 | ✅ | ✅ | ✅ |

- **SSH** là tiện ích dòng lệnh dùng được trên Mac, Linux, và Windows 10 trở lên.
- **PuTTY** cho Windows (mọi phiên bản), làm đúng việc của SSH. Khi giảng viên nói "SSH vào", người dùng Windows có thể dùng PuTTY.
- **EC2 Instance Connect**: kết nối **qua trình duyệt web** – không cần terminal hay PuTTY. Dùng được cho **mọi hệ điều hành**. Hiện chỉ hỗ trợ sẵn với **Amazon Linux 2** – lý do khóa học dùng Amazon Linux 2.

**Nên xem bài nào?**
- Mac/Linux → bài *SSH on Mac/Linux* (038).
- Windows → bài *PuTTY* (039), hoặc nếu Windows 10 → bài *SSH on Windows 10* (040).

Trong các bài sau, giảng viên sẽ dùng **EC2 Instance Connect** vì rất đơn giản, không cần cài gì, không cần biết dòng lệnh.

Theo kinh nghiệm dạy hàng trăm nghìn học viên, **SSH là phần gây nhiều rắc rối nhất** khóa học. Nếu gặp lỗi: xem lại bài (có thể sót bước – security group, câu lệnh, lỗi chính tả…), đọc **hướng dẫn troubleshooting** sau các bài này, và thử **EC2 Instance Connect** – nhiều khi nó giải quyết được hết.

Chỉ cần **một cách hoạt động** là đủ. Nếu không cách nào chạy cũng không sao – khóa học chỉ ở mức giới thiệu và **không dùng SSH nhiều**.

---

## 2. Tóm tắt

- **SSH** = điều khiển máy từ xa qua dòng lệnh, port **22**.
- Cần: **public IP** của instance, **key pair** (.pem/.ppk), security group mở **port 22**.
- Ba cách: **SSH CLI** (Mac/Linux/Win10+), **PuTTY** (Windows), **EC2 Instance Connect** (trình duyệt).
- Phương án hiện đại khác (sẽ học): **SSM Session Manager** – không cần mở port 22, không cần key.

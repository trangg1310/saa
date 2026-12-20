# Bài 013 – Đăng nhập đồng thời nhiều phiên trên AWS Console

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ mình sẽ chỉ cho bạn một tính năng hay gọi là **multi-session support** (hỗ trợ nhiều phiên). Bấm để bật nó lên. Ý tưởng là trong cùng một trình duyệt, bạn có thể đang dùng một role hoặc một tài khoản cụ thể, rồi **thêm phiên (add session)** và đăng nhập vào bất kỳ định danh nào khác ngay trên cùng trình duyệt đó.

Mình bấm **Add session**, rồi đăng nhập lại bằng bất kỳ Account ID nào hoặc root. Sau khi đăng nhập, bạn thấy ở cửa sổ này là một Account ID, còn ở cửa sổ kia là một Account ID khác.

Điều thú vị là, ví dụ ở cửa sổ này mình vào **EC2 console** → **Volumes** → tạo một **EBS volume** 1 GB cho nhanh. Volume đã được tạo. (Bạn chưa cần biết EBS là gì, chỉ là minh họa.) Giờ ở cửa sổ kia, mình vào EC2 → EBS: **không thấy volume nào**, vì cửa sổ đó đang dùng tài khoản khác.

Nghĩa là có thể dùng **hai tài khoản trong cùng một trình duyệt**. Trước đây điều này không làm được, nên rất hữu ích nếu bạn dùng AWS ở quy mô lớn. Bạn không cần tạo EBS volume, mình chỉ muốn cho thấy có thể dùng hai tài khoản khác nhau trên hai cửa sổ khác nhau. Với một người đã dùng AWS hơn 10 năm như mình, đây là một "cuộc cách mạng nhỏ".

---

## 2. Phân tích & tóm tắt kiến thức

- **Multi-session support**: cho phép đăng nhập **tối đa nhiều phiên (hiện tại tới 5)** với các tài khoản / role / IAM user khác nhau trong **cùng một trình duyệt**, không cần cửa sổ ẩn danh.
- Mỗi phiên tách biệt hoàn toàn: tài nguyên tạo ở tài khoản này **không hiện** ở tài khoản kia.
- Thay thế cho mẹo dùng cửa sổ private ở bài 012.

### Ứng dụng thực tế
- Làm việc với nhiều tài khoản: dev / staging / prod, hoặc tài khoản trong **AWS Organizations**.
- Vừa giữ phiên root vừa dùng phiên IAM user để kiểm tra quyền.

### Lưu ý thi
- Đây là tính năng tiện ích của Console, **gần như không xuất hiện trong đề thi SAA**. Chỉ cần biết để thao tác thuận tiện.
- ⚠️ Nếu có làm thử EBS volume như demo, nhớ **xóa** để tránh phát sinh phí.

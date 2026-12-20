# Bài 025 – IAM Roles cho các dịch vụ AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ ta nói về thành phần cuối cùng của IAM: **IAM Roles**.

Một số dịch vụ AWS mà ta khởi chạy trong khóa học sẽ cần **thực hiện hành động thay mặt ta**, trên tài khoản của ta. Để làm được, giống như user, chúng cần có **quyền**. Vì vậy ta cần gán quyền cho dịch vụ AWS, và cách làm là tạo một **IAM Role**.

IAM Role giống như một user, nhưng **không dành cho người thật** mà dành cho **các dịch vụ AWS** sử dụng.

Nghe hơi khó hiểu, nên lấy ví dụ: trong khóa học ta sẽ tạo một **EC2 Instance** – giống như một **máy chủ ảo** (học ở section sau). EC2 Instance này có thể muốn thực hiện hành động trên AWS, nên ta phải cấp quyền cho nó. Ta tạo một IAM Role, và EC2 Instance + IAM Role kết hợp thành **một thực thể**. Khi EC2 Instance cố truy cập thông tin trên AWS, nó sẽ **dùng IAM Role**, và nếu quyền gán cho Role là đúng, lời gọi sẽ được cho phép.

Một số role phổ biến:
- **EC2 Instance Roles** (như ví dụ trên).
- **Lambda Function Roles**.
- **Roles cho CloudFormation**.

Đây là cái nhìn tổng quan. Bài sau ta sẽ tạo một role, nhưng chưa dùng ngay cho tới section tiếp theo.

---

## 2. Phân tích & tóm tắt kiến thức

### IAM User vs IAM Role

| | IAM User | IAM Role |
|---|---|---|
| Dành cho | Người thật (hoặc ứng dụng ngoài AWS) | **Dịch vụ AWS** (EC2, Lambda…), hoặc user/tài khoản khác "assume" |
| Thông tin xác thực | Password / Access keys **dài hạn** | **Tạm thời** (temporary credentials qua STS), tự xoay vòng |
| Gắn policy | Có | Có |
| Trust policy | Không | **Có** – quy định *ai* được phép assume role |

### Cách hoạt động (EC2)
1. Tạo role, **trust policy** cho phép `ec2.amazonaws.com` assume.
2. Gắn **permission policy** (vd. đọc S3).
3. Gắn role vào EC2 (qua **instance profile**).
4. Ứng dụng trên EC2 tự lấy credentials tạm thời → gọi AWS API.

### Mẹo thi SAA (rất quan trọng)
- Ứng dụng trên **EC2 cần truy cập S3/DynamoDB…** → đáp án đúng: **dùng IAM Role**. Đáp án **sai**: lưu access keys trên EC2 / trong code / trong user data.
- Lambda cần quyền ghi CloudWatch Logs, đọc DynamoDB… → **Lambda execution role**.
- Role còn dùng cho **truy cập chéo tài khoản (cross-account)** và **federation** – sẽ gặp lại ở phần nâng cao.

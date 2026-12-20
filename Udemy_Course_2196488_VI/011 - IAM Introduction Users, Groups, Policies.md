# Bài 011 – Giới thiệu IAM: Users, Groups, Policies

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Chào mừng các bạn đến với phần tìm hiểu sâu đầu tiên về một dịch vụ AWS. Dịch vụ đầu tiên là **IAM**. IAM là viết tắt của **Identity and Access Management** (Quản lý định danh và quyền truy cập). Đây là một **dịch vụ toàn cầu (global service)**, vì trong IAM chúng ta sẽ tạo người dùng (user) và gán họ vào các nhóm (group).

Thực ra chúng ta đã dùng IAM mà không biết: khi tạo tài khoản AWS, chúng ta đã tạo ra một **root account** (tài khoản gốc), được tạo mặc định. Đây là **root user** của tài khoản. Việc duy nhất bạn nên dùng nó là để thiết lập tài khoản ban đầu, như chúng ta sẽ làm ngay bây giờ. Sau đó bạn **không nên dùng tài khoản đó nữa**, và cũng **không được chia sẻ nó**.

Thay vào đó, bạn nên tạo các **user**. Bạn tạo user trong IAM, và **mỗi user đại diện cho một người** trong tổ chức của bạn. Các user có thể được gom lại thành nhóm nếu hợp lý.

Lấy ví dụ: tổ chức có 6 người – Alice, Bob, Charles, David, Edward và Fred.

- Alice, Bob và Charles làm việc cùng nhau, đều là lập trình viên → tạo nhóm **Developers** gồm Alice, Bob, Charles.
- David và Edward cũng làm việc cùng nhau → tạo nhóm **Operations**.

Vậy là có hai nhóm trong IAM. Lưu ý quan trọng: **group chỉ chứa user, không chứa group khác**. Điều này rất quan trọng cần nắm.

Một số user không bắt buộc phải thuộc nhóm nào. Ví dụ Fred đứng một mình, không thuộc nhóm nào. Đây **không phải best practice**, nhưng AWS vẫn cho phép.

Ngoài ra, **một user có thể thuộc nhiều nhóm**. Ví dụ, nếu Charles và David cùng làm việc trong nhóm kiểm toán (audit), bạn có thể tạo nhóm thứ ba **Audit Team** gồm Charles và David. Khi đó Charles và David mỗi người thuộc hai nhóm khác nhau. Đó là các cấu hình có thể có trong IAM.

Vậy tại sao lại tạo user và group? Vì chúng ta muốn cho phép họ sử dụng tài khoản AWS, và để làm được điều đó, phải **cấp quyền (permissions)** cho họ. User hoặc group có thể được gán một tài liệu JSON gọi là **policy** – cụ thể là **IAM policy**.

Bạn không cần là lập trình viên – đây không phải lập trình. Nó chỉ mô tả, gần như bằng tiếng Anh thông thường, những gì một user (hoặc một group và tất cả user trong group đó) được phép làm. Trong ví dụ, policy cho phép dùng dịch vụ **EC2** với hành động *Describe*, dùng **Elastic Load Balancing** với *Describe*, và dùng **CloudWatch**. Các dịch vụ này sẽ được học sau, nhưng qua tài liệu JSON như vậy, ta cho phép user sử dụng một số dịch vụ trong AWS. Policy giúp ta **định nghĩa quyền của user**.

Trong AWS, bạn không cho phép mọi người làm mọi thứ – điều đó sẽ rất tai hại, vì một user mới có thể khởi chạy rất nhiều dịch vụ, gây tốn rất nhiều tiền hoặc gây rủi ro bảo mật. Vì vậy AWS áp dụng nguyên tắc **least privilege principle** (nguyên tắc đặc quyền tối thiểu): **không cấp nhiều quyền hơn mức user cần**. Nếu user chỉ cần truy cập 3 dịch vụ, chỉ tạo quyền cho đúng 3 dịch vụ đó.

Vậy là chúng ta đã có cái nhìn tổng quan về IAM. Bài tiếp theo sẽ thực hành tạo user và group.

---

## 2. Phân tích & tóm tắt kiến thức

### Khái niệm chính

| Khái niệm | Ý nghĩa |
|---|---|
| **IAM** | Identity and Access Management – quản lý *ai* (định danh) được làm *gì* (quyền) trong tài khoản AWS |
| **Global service** | IAM không gắn với Region nào; user/group/policy tạo ra dùng được ở mọi Region |
| **Root user** | Tài khoản tạo mặc định khi đăng ký AWS, có toàn quyền. Chỉ dùng để thiết lập ban đầu |
| **User** | Đại diện cho **một người** (hoặc một ứng dụng) trong tổ chức |
| **Group** | Tập hợp các user. **Chỉ chứa user**, không lồng group |
| **Policy** | Tài liệu JSON mô tả quyền (Allow/Deny hành động nào, trên dịch vụ/tài nguyên nào) |
| **Least privilege** | Chỉ cấp đúng quyền tối thiểu cần thiết |

### Các quy tắc cần nhớ về User & Group

- ✅ Một user có thể thuộc **0, 1 hoặc nhiều** group.
- ❌ Group **không thể** chứa group khác (không có nested group).
- ⚠️ User không thuộc group nào là được phép, nhưng không phải best practice (nên quản lý quyền qua group).
- Policy có thể gắn vào **user** hoặc **group**; user trong group sẽ thừa hưởng quyền của group.

### Ví dụ policy được nhắc tới (minh họa)

```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow", "Action": "ec2:Describe*", "Resource": "*" },
    { "Effect": "Allow", "Action": "elasticloadbalancing:Describe*", "Resource": "*" },
    {
      "Effect": "Allow",
      "Action": [
        "cloudwatch:ListMetrics",
        "cloudwatch:GetMetricStatistics",
        "cloudwatch:Describe*"
      ],
      "Resource": "*"
    }
  ]
}
```

→ Policy này chỉ cho **xem (read-only)** thông tin EC2, ELB và CloudWatch, không cho tạo/xóa gì.

### Mẹo thi SAA

- Câu hỏi về **root account**: đáp án đúng gần như luôn là *không dùng root cho công việc hằng ngày, không chia sẻ, tạo IAM user riêng* (và bật MFA – học ở bài sau).
- Câu hỏi "cấp quyền thế nào cho đúng?" → nghĩ ngay tới **least privilege**.
- Nhớ: **IAM là global**, không cần chọn Region.
- "Group chứa group" là đáp án **sai**.

### Liên hệ thực tế

Trong công ty, nên tạo group theo vai trò (Dev, Ops, Audit…) rồi gắn policy vào group, thay vì gắn trực tiếp vào từng user – khi có người mới chỉ cần thêm vào group, khi nghỉ việc chỉ cần xóa user, quản lý gọn và ít sai sót.

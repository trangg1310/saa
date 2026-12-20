# Bài 014 – IAM Policies

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ chúng ta sẽ tìm hiểu kỹ về **IAM policies**.

**Cơ chế thừa kế policy:**
- Giả sử có group **Developers** gồm Alice, Bob, Charles, và ta gắn một policy ở cấp group. Khi đó policy được áp dụng cho **mọi thành viên** của group – cả Alice, Bob, Charles đều được cấp quyền và **thừa hưởng** policy này.
- Nếu có group thứ hai là **Operations** với policy khác, David và Edward sẽ có policy khác group Developers.
- Fred là user có thể không thuộc group nào. Ta có thể tạo **inline policy** – policy chỉ gắn vào **một user duy nhất**. User đó có thể thuộc hoặc không thuộc group; bạn có thể tạo inline policy cho bất kỳ user nào.
- Cuối cùng, nếu Charles và David cùng thuộc **Audit Team** và ta gắn policy cho Audit Team, thì Charles và David cũng thừa hưởng policy từ Audit Team. Khi đó Charles có policy từ Developers + Audit Team, còn David có policy từ Audit Team + Operations. Phần thực hành sẽ làm rõ hơn.

**Cấu trúc policy:** bạn chỉ cần hiểu ở mức tổng quan cách nó hoạt động và tên các thành phần. Bạn sẽ gặp cấu trúc này rất nhiều trong AWS, nên hãy làm quen – đây là tài liệu JSON. Một IAM policy gồm:

- **Version**: phiên bản ngôn ngữ policy, thường là `"2012-10-17"`.
- **Id**: định danh của policy (**tùy chọn**).
- **Statement**: một hoặc nhiều statement. Mỗi statement có các phần rất quan trọng:
  - **Sid**: Statement ID, định danh của statement (**tùy chọn**), ví dụ `"1"`.
  - **Effect**: statement này **Allow** (cho phép) hay **Deny** (từ chối) truy cập vào các API.
  - **Principal**: tài khoản / user / role mà policy áp dụng lên. Trong ví dụ là root account của tài khoản AWS.
  - **Action**: danh sách các lời gọi API sẽ được cho phép hoặc từ chối tùy theo Effect.
  - **Resource**: danh sách tài nguyên mà Action được áp dụng. Ví dụ là một bucket, nhưng có thể là nhiều thứ khác.
  - **Condition**: điều kiện khi nào statement được áp dụng (**tùy chọn**, không có trong ví dụ).

Khi đi thi, bạn cần thật sự hiểu **Effect, Principal, Action và Resource**. Đừng lo, bạn sẽ gặp chúng xuyên suốt khóa học và sẽ tự tin với chúng khi kết thúc.

---

## 2. Phân tích & tóm tắt kiến thức

### Các cách gắn policy

| Cách gắn | Đặc điểm |
|---|---|
| Gắn vào **Group** | Mọi user trong group thừa hưởng – cách khuyến nghị |
| Gắn trực tiếp vào **User** (managed policy) | Dùng lại được nhiều nơi |
| **Inline policy** | Nhúng trực tiếp, chỉ thuộc về **1 user** (hoặc 1 group/role), xóa đối tượng thì policy cũng mất |

→ Quyền cuối cùng của user = **hợp** tất cả policy từ mọi group + policy gắn trực tiếp + inline.

### Cấu trúc policy (ví dụ minh họa)

```json
{
  "Version": "2012-10-17",
  "Id": "S3-Account-Permissions",
  "Statement": [
    {
      "Sid": "1",
      "Effect": "Allow",
      "Principal": { "AWS": ["arn:aws:iam::123456789012:root"] },
      "Action": ["s3:GetObject", "s3:PutObject"],
      "Resource": ["arn:aws:s3:::mybucket/*"]
    }
  ]
}
```

| Thành phần | Bắt buộc? | Ý nghĩa |
|---|---|---|
| Version | Nên có | Luôn `2012-10-17` |
| Id | Không | Tên policy |
| Statement | **Có** | Danh sách quy tắc |
| Sid | Không | Tên statement |
| **Effect** | **Có** | `Allow` / `Deny` |
| **Principal** | Tùy loại policy | Ai được áp dụng (dùng trong resource-based policy như S3 bucket policy) |
| **Action** | **Có** | API nào, ví dụ `s3:GetObject`, hỗ trợ `*` |
| **Resource** | **Có** (với identity policy) | Tài nguyên nào, dạng ARN |
| Condition | Không | Điều kiện, ví dụ theo IP, MFA, tag… |

### Mẹo thi SAA
- Thuộc lòng 4 thành phần: **Effect – Principal – Action – Resource**.
- **Explicit Deny luôn thắng Allow** (sẽ học chi tiết ở bài Policy Evaluation Logic, bài 287).
- Identity-based policy (gắn vào user/group/role) **không có Principal**; resource-based policy (S3 bucket policy…) **có Principal**.
- Câu hỏi đọc JSON policy rất hay gặp: xác định Effect + Action + Resource để biết ai làm được gì.

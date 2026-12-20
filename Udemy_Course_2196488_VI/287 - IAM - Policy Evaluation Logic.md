# Bài 287 – IAM: Permission Boundaries & Logic đánh giá policy

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### IAM Permission Boundaries
- Hỗ trợ cho **user và role**, **không dùng cho group** – nhớ điều này.
- Tính năng nâng cao, định nghĩa **lượng quyền tối đa** mà một IAM entity có thể có.

**Ví dụ:** permission boundary trông như IAM policy: **allow mọi thứ trên S3, CloudWatch, EC2**, gắn cho một user → user chỉ làm được trong S3, CloudWatch, EC2. Rồi gắn thêm IAM policy: **allow `iam:CreateUser`** trên `*`. Kết quả quyền là gì? **Không có gì** – vì policy nằm **ngoài** boundary → user **không** tạo được user khác.

**Demo:** tạo user **John** (programmatic access), không quyền. Gắn **AdministratorAccess** → có vẻ John làm được mọi thứ. Rồi đặt **permission boundary** = **AmazonS3FullAccess**. Dù có AdministratorAccess, khi đăng nhập John **chỉ dùng được S3** – boundary hạn chế hơn.

### Kết hợp với SCP
**Quyền hiệu lực** nằm ở **giao** của:
- **Identity-based policy** (gắn cho user/group);
- **Permission boundary** (chỉ user/role);
- **Organizations SCP** (áp mọi IAM entity trong account).

**Use case của permission boundary:**
- **Ủy quyền cho người không phải admin** trong phạm vi boundary, ví dụ tạo IAM user mới;
- Cho developer **tự gán và quản lý quyền** mà **không leo thang đặc quyền** (tự biến mình thành admin);
- **Giới hạn một user cụ thể** thay vì áp SCP cho cả account.

### Logic đánh giá policy của IAM
Sơ đồ (không cần thuộc lòng nhưng phải hiểu) – ở mỗi bước có đánh giá:
1. **Explicit Deny**: có deny tường minh ở bất kỳ policy nào → **Deny** ngay.
2. **Organizations SCP**: có allow? Có → tiếp; không → **deny ngầm định**.
3. **Resource-based policy** (S3, SQS…): có allow?
4. **Identity-based policy**: có allow? Không → deny ngầm định.
5. **IAM permission boundaries**.
6. **Session policies** (liên quan STS).

Chỉ khi **mọi bước đều cho phép** (hoặc không deny cụ thể) thì quyết định cuối là **Allow**.

### Ví dụ
Policy:
- `sqs:*` → **Deny** trên `*`;
- `sqs:DeleteQueue` → **Allow** trên `*`.

1. **Thực hiện được `sqs:CreateQueue`?** **Không** – có Deny `sqs:*`, CreateQueue thuộc nhóm đó.
2. **Thực hiện được `sqs:DeleteQueue`?** Có deny ở trên và allow ở dưới, mâu thuẫn. Nhưng **explicit deny luôn thắng** → **Không**, dù đã allow tường minh.
3. **Thực hiện được `ec2:DescribeInstances`?** Không có gì về EC2: **không explicit deny nhưng cũng không explicit allow** → **Không** (deny ngầm định).

---

## 2. Phân tích & tóm tắt kiến thức

### Quyền hiệu lực
```text
Effective permissions = Identity-based policy ∩ Permission boundary ∩ SCP
                        (+ resource-based policy, session policy nếu có)
```

### Thứ tự đánh giá
```text
Explicit DENY ở bất kỳ đâu? ──yes──► DENY
          │ no
SCP allow? ──no──► DENY (implicit)
          │ yes
Resource-based policy allow? ──yes──► (cùng account) ALLOW*
          │ no
Identity-based policy allow? ──no──► DENY (implicit)
          │ yes
Permission boundary allow? ──no──► DENY
          │ yes
Session policy allow? ──no──► DENY
          │ yes
          ▼
        ALLOW
```
> *Trong cùng account, resource-based policy cho phép đủ để allow (trừ khi bị chặn bởi deny/SCP/boundary với một số loại principal).

### Ví dụ SQS

| Action | Kết quả | Lý do |
|---|---|---|
| `sqs:CreateQueue` | ❌ | Deny `sqs:*` |
| `sqs:DeleteQueue` | ❌ | **Explicit deny thắng allow** |
| `ec2:DescribeInstances` | ❌ | **Implicit deny** (không có allow) |

### Permission boundary

| Thuộc tính | Giá trị |
|---|---|
| Áp cho | **User, Role** (❌ Group) |
| Vai trò | **Trần quyền** (không cấp quyền) |
| Use case | Ủy quyền an toàn, chống **privilege escalation** |

### 💡 Mẹo thi SAA
- **Explicit Deny luôn thắng**.
- Không có allow → **implicit deny**.
- **"Cho developer tự tạo role nhưng không vượt quá quyền X"** → **Permission Boundary**.
- **Permission boundary không áp cho group**.

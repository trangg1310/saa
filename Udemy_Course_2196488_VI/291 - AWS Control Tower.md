# Bài 291 – AWS Control Tower

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **AWS Control Tower** – cách rất dễ để **thiết lập và quản trị** môi trường AWS **nhiều account**, **an toàn và tuân thủ**, dựa trên **best practice**.

Để tạo account, Control Tower dùng **AWS Organizations**, account được **tạo tự động**; slide sau sẽ thấy cách làm chúng an toàn và tuân thủ.

### Lợi ích
- **Tự động thiết lập môi trường** trong vài click, có sẵn mọi cấu hình mong muốn.
- **Tự động quản lý policy liên tục** bằng **guardrails**.
- **Phát hiện vi phạm policy** và **tự động khắc phục**.
- **Giám sát mức tuân thủ** của mọi account qua **dashboard tương tác**.
→ Là một dịch vụ khác nữa **nằm trên Organizations**.

### Guardrails
Thiết lập nhiều account, muốn **giới hạn tất cả cùng lúc** một số việc, hoặc **giám sát tuân thủ** một số việc → guardrails cho **quản trị liên tục** mọi account trong môi trường Control Tower. Hai loại:

**1. Preventive guardrail (phòng ngừa):** **ngăn** account làm gì đó → mang tính hạn chế. Dùng **SCP** của Organizations áp lên mọi account. Ví dụ: **giới hạn region** trên mọi account – chỉ hoạt động ở **us-east-1** và **eu-west-2** → phía sau Control Tower bảo Organizations dùng SCP.

**2. Detective guardrail (phát hiện):** chỉ **phát hiện không tuân thủ** → dùng **AWS Config**. Ví dụ: **nhận diện tài nguyên chưa gắn tag**. Control Tower thiết lập detective guardrail → triển khai **Config** lên mọi member account, chạy rule, giám sát tài nguyên chưa có tag. Có gì không tuân thủ → kích hoạt **SNS topic** → thông báo admin, hoặc SNS gọi **Lambda** để **tự động khắc phục** – thêm tag cho tài nguyên.

---

## 2. Phân tích & tóm tắt kiến thức

### Control Tower trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Mục đích | Dựng & quản trị **multi-account landing zone** theo best practice |
| Nền tảng | **AWS Organizations** (+ IAM Identity Center, Config, CloudTrail…) |
| Tính năng | Tạo account tự động, **guardrails**, phát hiện & khắc phục vi phạm, **dashboard compliance** |

### Hai loại guardrail

| | **Preventive** | **Detective** |
|---|---|---|
| Mục đích | **Ngăn** hành động | **Phát hiện** không tuân thủ |
| Dịch vụ phía sau | **SCP** (Organizations) | **AWS Config** |
| Ví dụ | Chỉ cho phép us-east-1, eu-west-2 | Phát hiện tài nguyên **chưa có tag** → SNS → Lambda tự gắn tag |

> 📝 Ghi chú: AWS hiện gọi guardrails là **"controls"** và có thêm loại **proactive control** (dùng CloudFormation Hooks để chặn tài nguyên không tuân thủ **trước khi** được tạo).

### Quan hệ các dịch vụ
```text
Control Tower
 ├─ dùng Organizations  → tạo account, OU
 ├─ Preventive guardrails → SCP
 └─ Detective guardrails  → AWS Config (+ SNS/Lambda remediation)
```

### 💡 Mẹo thi SAA
- **"Thiết lập nhanh môi trường multi-account an toàn theo best practice"** → **Control Tower**.
- **Preventive = SCP**, **Detective = Config** – câu hỏi hay xuất hiện.

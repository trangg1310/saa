# Bài 374 – Các tính năng khác của Systems Manager

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Vài tính năng khác của Systems Manager có thể xuất hiện **một câu** trong đề. Không hiểu hết thì nhớ ý chính.

### Run Command
- Thực thi một **document** (script) hoặc **một lệnh**.
- Chạy trên **nhiều instance** bằng **resource group**: EC2 hoặc server on-prem **đã đăng ký với SSM** (có agent).
- **Không cần SSH** – cùng cơ chế với Session Manager, chạy qua agent.
- **Output** gửi tới **S3** hoặc **CloudWatch Logs**.
- **Trạng thái** (in-progress, success, failed…) gửi tới **SNS**.
- Tích hợp **IAM** cho bảo mật và **CloudTrail** để biết **ai chạy lệnh gì**.
- Tự động hóa: **EventBridge** gọi trực tiếp Run Command.

### Patch Manager
- **Tự động hóa việc vá** các managed instance: cập nhật **hệ điều hành**, **ứng dụng**, **bảo mật**.
- Hỗ trợ EC2 và on-prem; **Linux, macOS, Windows**.
- Vá **on-demand** (ngay) hoặc **theo lịch** bằng **Maintenance Window**.
- **Quét** instance và tạo **báo cáo tuân thủ bản vá (patch compliance report)** – tìm instance nào thiếu bản vá.
- Gọi từ console, SDK, hoặc maintenance window → chạy run command **`AWS-RunPatchBaseline`** → vá EC2 → xem báo cáo trong Patch Manager.

### Maintenance Windows
- Định nghĩa **lịch** thực hiện hành động trên instance: vá OS, cập nhật driver, cài phần mềm…
- Một maintenance window gồm:
  - **Schedule** – khi nào chạy;
  - **Duration** – bao lâu;
  - **Tập instance đã đăng ký** – áp dụng cho instance nào;
  - **Tập task đã đăng ký** – chạy task gì.
- Ví dụ: chạy mỗi 24 giờ để vá EC2; có thể sáng tạo hơn.

### Automation
- **Đơn giản hóa tác vụ bảo trì và triển khai** thường gặp trên EC2 và tài nguyên AWS khác: **khởi động lại nhiều instance**, **tạo AMI**, **tạo EBS snapshot**…
- **Automation Runbook** = **SSM document** định nghĩa hành động trên EC2 hoặc tài nguyên AWS – ví dụ restart tất cả, hoặc **snapshot mọi RDS database**.
- Kích hoạt bằng: **console, SDK, CLI**, **EventBridge**, **Maintenance Window**, hoặc **AWS Config**.
- Tích hợp **Config**: tài nguyên **non-compliant** → **remediation tự động** chạy SSM Automation để khắc phục.

---

## 2. Phân tích & tóm tắt kiến thức

### Bản đồ Systems Manager

| Tính năng | Dùng để |
|---|---|
| **Session Manager** | Shell an toàn, không SSH |
| **Run Command** | Chạy lệnh/script trên **nhiều instance**, không SSH |
| **Patch Manager** | **Vá** OS/ứng dụng, báo cáo compliance |
| **Maintenance Windows** | **Lịch** chạy task (vá, cài đặt…) |
| **Automation** | **Runbook** bảo trì (restart, AMI, snapshot), remediation cho Config |
| **Parameter Store** | Lưu cấu hình/secret (bài 299) |
| **Fleet Manager** | Xem các managed node |

### Luồng Run Command
```text
User / EventBridge ──► Run Command (document) ──► SSM Agent trên EC2 / on-prem (resource group)
                                         ├─ output ──► S3 / CloudWatch Logs
                                         └─ status ──► SNS
                         (IAM kiểm soát quyền, CloudTrail ghi audit)
```

### Luồng remediation với Config
```text
AWS Config rule → resource NON_COMPLIANT → Remediation action = SSM Automation runbook → sửa tài nguyên
```

### 💡 Mẹo thi SAA
- **"Chạy script trên hàng trăm EC2 không SSH"** → **Run Command**.
- **"Vá OS tự động theo lịch, báo cáo tuân thủ"** → **Patch Manager + Maintenance Window**.
- **"Tự động khắc phục tài nguyên vi phạm Config"** → **Config remediation + SSM Automation**.

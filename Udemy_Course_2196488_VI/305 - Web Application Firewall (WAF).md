# Bài 305 – AWS WAF (Web Application Firewall)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **AWS WAF** – **tường lửa ứng dụng web**, bảo vệ ứng dụng web khỏi các **lỗ hổng web phổ biến** ở **Layer 7**. Nhắc lại: **Layer 7 là HTTP**, còn **Layer 4 là TCP/UDP**.

### Triển khai ở đâu (rất quan trọng)
- **Application Load Balancer**;
- **API Gateway**;
- **CloudFront**;
- **AppSync GraphQL API**;
- **Cognito User Pool**.

Nhớ kỹ các target này vì đề sẽ cố lừa, ví dụ bảo triển khai WAF trên **NLB** – **không thể**.

### Web ACL và rule
Triển khai WAF rồi định nghĩa **Web ACL (web access control list)** và **rule**:
- Lọc theo **IP**: định nghĩa **IP set**, mỗi IP set tới **10.000 IP**; cần nhiều hơn thì dùng **nhiều rule**.
- Lọc theo **HTTP header, body**, **URI string** để chống tấn công phổ biến như **SQL injection** và **cross-site scripting (XSS)**.
- **Size constraint**: request tối đa, ví dụ **2 MB**.
- **Geo match**: cho phép/chặn **quốc gia** cụ thể.
- **Rate-based rule**: đếm số request **theo IP** để chống **DDoS**, ví dụ chặn một IP gửi quá **10 request/giây**.

Web ACL là **theo region**, **trừ CloudFront** (định nghĩa **global**). **Rule group** là **tập rule tái sử dụng** thêm vào nhiều Web ACL – để tổ chức.

### Use case: IP cố định + WAF với ALB
Muốn **IP cố định** cho ứng dụng trong khi dùng WAF với load balancer.
- WAF **không hỗ trợ NLB** (NLB ở Layer 4, WAF ở Layer 7) → để có WAF phải dùng **ALB**.
- Nhưng ALB **không có IP cố định**.
- Giải pháp: dùng **Global Accelerator** để có **IP cố định**, và **bật WAF trên ALB**.

Kiến trúc: một region có ALB và EC2; đặt **Global Accelerator** phía trước ALB để có IP cố định; gắn **WAF Web ACL** ở **cùng region** với ALB.

---

## 2. Phân tích & tóm tắt kiến thức

### WAF trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Tầng | **Layer 7 (HTTP)** |
| Gắn vào | ✅ **ALB, API Gateway, CloudFront, AppSync, Cognito User Pool** (+ App Runner, Amplify) · ❌ **NLB, EC2** |
| Web ACL | **Regional** (trừ **CloudFront = global**) |
| Rule | **IP set (≤10.000 IP/set)**, header/body/URI, **SQLi, XSS**, size constraint, **geo match**, **rate-based** |
| Rule group | Tập rule tái sử dụng |

### Kiến trúc IP cố định + WAF
```text
Users ─► Global Accelerator (2 static anycast IP) ─► ALB (+ WAF Web ACL, cùng region) ─► EC2
```

### 💡 Mẹo thi SAA
- **"Chặn SQL injection / XSS"** → **WAF**.
- **"Chặn IP gửi quá nhiều request"** → **WAF rate-based rule**.
- **"Chặn theo quốc gia"** → **WAF geo match** (hoặc CloudFront geo restriction).
- **"WAF + IP cố định"** → **Global Accelerator + ALB + WAF** (WAF không gắn NLB).

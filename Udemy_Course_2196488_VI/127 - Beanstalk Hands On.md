# Bài 127 – Thực hành Elastic Beanstalk

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo application
Vào **Elastic Beanstalk console** → tạo application đầu tiên.
- **Environment tier**: **Web server environment** (chạy website) hoặc **Worker environment** (xử lý tác vụ từ hàng đợi) → chọn **Web server**.
- **Application name**: `MyApplication`.
- **Environment name**: `MyApplication-dev` (môi trường development). **Domain name** được tạo tự động – dùng để truy cập web server.
- **Platform**: managed platform → **Node.js**, giữ mặc định (có thể khác với giảng viên, dùng bản mới nhất là được).
- **Application code**: **Sample application** (chưa có code riêng; sample khớp với platform đã chọn).
- **Presets**: cấu hình Beanstalk khá phức tạp nên có giá trị khuyến nghị:
  - **Single instance** (**free tier eligible**),
  - **High availability** (có load balancer…),
  - **Custom configuration**.
  - → Chọn **Single instance** → Next.

### Service access
- **Service role**: chưa có → **Create role**: trusted entity **AWS service**, use case **Elastic Beanstalk – Environment** → permission policies có sẵn → tên **aws-elasticbeanstalk-service-role** → Create. Refresh, chọn.
- **EC2 instance profile**: tương tự → Create role cho **Elastic Beanstalk – Compute** → các policy được gắn sẵn → Create. Refresh, chọn.
- EC2 key pair: tùy chọn, để trống.
- Bỏ qua cấu hình networking (bước 3–5) → **Skip to review** (dùng mặc định của single instance).
- Kiểm tra **Service access** đã có service role và EC2 instance profile → **Submit**.

### Phía sau: CloudFormation
Tab **Events** hiển thị các sự kiện – đến từ dịch vụ **CloudFormation**.
- Mở **CloudFormation console**: thấy **stack Elastic Beanstalk**. Tab **Events**: các tài nguyên đang **CREATE_IN_PROGRESS** → **CREATE_COMPLETE**.
- Tab **Resources**: đã tạo **Auto Scaling Group**, **launch configuration**, **Elastic IP**…
- **Template → View in Application Composer**: xem trực quan những gì được tạo – launch configuration, security groups, Elastic IP, wait condition, condition handle… → rất tiện để hình dung Beanstalk tạo gì phía sau.

Quay lại Beanstalk → Events: security group được tạo, Elastic IP được tạo, đợi EC2 khởi chạy…

### Kiểm tra trong EC2
- **Instances**: một instance **t3.micro** đang chạy, có **public IP**.
- **Elastic IPs**: Elastic IP được tạo và **gắn với EC2**.
- **Auto Scaling Groups**: một ASG được tạo, tab Instance management quản lý **một EC2 duy nhất** → vì thế gọi là single instance.

Khi xong: "**Successfully launched**", health **OK**, có **domain name**. Mở domain → "**Congratulations! You are now running Elastic Beanstalk on this EC2 instance**". Chỉ từ sample code, Beanstalk tạo toàn bộ hạ tầng để chạy web server.

### Các tùy chọn
- **Upload and deploy**: upload version mới → tự deploy lên EC2.
- **Health**: tình trạng health check các instance.
- **Logs**: xem log ứng dụng.
- **Monitoring**: các metric của ứng dụng.
- **Alarms**, **Managed updates** (Beanstalk tự cập nhật platform).
- **Configuration**: xem và sửa toàn bộ cấu hình environment.
- Trong `MyApplication` có environment `MyApplication-dev`; có thể tạo thêm `MyApplication-prod`… → tư duy theo **environment**.

### Beanstalk vs CloudFormation
- **Beanstalk**: xoay quanh **code** và **environment** cho code.
- **CloudFormation**: triển khai **stack bất kỳ** với **mọi loại hạ tầng**.

### Dọn dẹp
Nếu học khóa Developer (có thêm bài Beanstalk) thì **giữ lại**. Nếu không, đã đủ cho kỳ thi SAA → **Actions → Delete application**.

---

## 2. Tóm tắt

| Bước | Lựa chọn |
|---|---|
| Tier | **Web server** |
| Platform | Node.js (mặc định) |
| Code | Sample application |
| Preset | **Single instance** (free tier) |
| IAM | **Service role** + **EC2 instance profile** |

### Beanstalk tạo phía sau (qua CloudFormation)
ASG (1 instance) · Launch configuration/template · **Elastic IP** · Security group · EC2 t3.micro

### Ghi nhớ
- Beanstalk dùng **CloudFormation** để dựng hạ tầng.
- Single instance = **EC2 + Elastic IP + ASG (1 instance)**; HA = **ELB + ASG Multi-AZ**.
- Xóa application → Beanstalk xóa toàn bộ tài nguyên đã tạo.

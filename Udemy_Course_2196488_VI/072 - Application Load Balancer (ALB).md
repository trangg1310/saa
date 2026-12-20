# Bài 072 – Application Load Balancer (ALB)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Application Load Balancer (ALB)** là load balancer **chỉ ở Layer 7** – tức **HTTP**.

- Cho phép định tuyến tới **nhiều ứng dụng HTTP trên nhiều máy**. Các máy được gom vào **target group** (sẽ rõ hơn khi thực hành).
- Cân bằng tải tới **nhiều ứng dụng trên cùng một EC2 instance** – dùng **container** và **ECS**.
- Hỗ trợ **HTTP/2** và **WebSocket**.
- Hỗ trợ **redirect** – ví dụ tự động chuyển **HTTP sang HTTPS** ngay tại load balancer.

### Routing tới các target group
- **Theo path của URL**: `example.com/users` và `example.com/posts` là hai path khác nhau → chuyển tới hai target group khác nhau.
- **Theo hostname**: `one.example.com` và `other.example.com` → target group khác nhau.
- **Theo query string và header**: ví dụ `example.com/users?id=123&order=false` → target group khác.

ALB rất phù hợp với **microservices** và **ứng dụng dựa trên container**. Khi học Docker và **Amazon ECS**, ALB sẽ là load balancer chủ đạo vì có tính năng **port mapping** – chuyển hướng tới **port động** trên ECS instance.

So sánh: muốn nhiều ứng dụng sau **Classic Load Balancer** thì phải có **mỗi ứng dụng một CLB**; còn với ALB, **một ALB đứng trước nhiều ứng dụng**.

### Ví dụ (HTTP-based traffic)
ALB **external**, public. Phía sau:
- **Target group 1** – các EC2 cho **ứng dụng User**, route **`/user`**.
- **Target group 2** – các EC2 cho **ứng dụng Search**, route **`/search`**, có health check riêng.

Hai microservice độc lập làm việc khác nhau, nhưng **cùng sau một ALB** – ALB biết định tuyến thông minh dựa trên route trong URL.

### Target group có thể là gì?
- **EC2 instances** (có thể quản lý bởi **Auto Scaling Group**) – HTTP.
- **ECS tasks** (quản lý bởi ECS) – HTTP.
- **Lambda functions** – ít người biết: ALB có thể đứng trước Lambda; HTTP request được chuyển thành **JSON event**. Lambda là nền tảng của **serverless** trên AWS.
- **IP addresses** – phải là **private IP**.

ALB có thể định tuyến tới **nhiều target group**; **health check thực hiện ở cấp target group**.

### Ví dụ: Query string/parameter routing
ALB với 2 target group: **target group 1** gồm EC2 trên AWS, **target group 2** gồm **server on-premises** (trong data center của mình – đăng ký bằng **private IP**).
- URL có `?Platform=Mobile` → rule chuyển tới **target group 1**.
- URL có `?Platform=Desktop` → chuyển tới **target group 2**.
(Chỉ là ví dụ minh họa.)

### Điều cần biết
- ALB có **hostname cố định** (giống CLB): `XXX.region.elb.amazonaws.com`.
- **Application server không thấy IP của client trực tiếp**. IP thật của client được chèn vào header **`X-Forwarded-For`**; port trong **`X-Forwarded-Port`**; giao thức trong **`X-Forwarded-Proto`**.
- Client IP `12.34.56.78` nói chuyện với load balancer, LB thực hiện **connection termination**. Khi LB nói chuyện với EC2, nó dùng **IP của LB (private IP)**. Để EC2 biết IP client, phải đọc các header bổ sung này.

---

## 2. Phân tích & tóm tắt kiến thức

### ALB – điểm chính
| Đặc điểm | Chi tiết |
|---|---|
| Tầng | **Layer 7 (HTTP/HTTPS/HTTP2/WebSocket)** |
| Routing | **Path** (`/users`), **Host** (`one.example.com`), **Query string**, **Header**, (source IP, method) |
| Redirect | HTTP → HTTPS |
| Target | **EC2, ECS tasks, Lambda, Private IP** |
| Health check | Theo **target group** |
| Đặc biệt | **Dynamic port mapping** với ECS |
| Endpoint | **Hostname cố định** (không có IP tĩnh) |
| IP client | Header **X-Forwarded-For** (+ Port, Proto) |

### Mẹo thi SAA
- "Microservices, routing theo URL path/hostname" → **ALB**.
- "Ứng dụng cần biết IP client sau ALB" → đọc **X-Forwarded-For**.
- "LB trước Lambda" → **ALB**.
- "Server on-premises sau LB" → target type **IP** (private).
- "Cần IP tĩnh" → **không phải ALB** → dùng **NLB** (bài 075).

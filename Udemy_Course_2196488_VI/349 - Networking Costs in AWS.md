# Bài 349 – Chi phí mạng trên AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **chi phí mạng trên AWS tính theo GB**. Đây là phiên bản **đơn giản hóa** để giải thích vài khái niệm quan trọng. Chi phí mạng có thể rất phức tạp, nhưng tổng quan này đủ giúp bạn đi thi.

### Chi phí giữa các EC2
Có một region với hai AZ. EC2 ở AZ thứ nhất:
- **Mọi traffic đi vào EC2 đều miễn phí.**
- EC2 thứ hai **cùng AZ**: AZ là tập các data center gần nhau về địa lý → traffic giữa hai EC2 **miễn phí**, **nếu dùng private IP** (đi qua mạng nội bộ mà chúng kết nối).
- EC2 ở **AZ khác** trong cùng region:
  - Dùng **public IP hoặc Elastic IP** → **$0,02/GB** – vì traffic phải **rời mạng AWS rồi quay vào**.
  - Dùng **private IP** → **rẻ một nửa ($0,01/GB)** – vì dùng mạng nội bộ AWS nối các AZ.
  - → Muốn instance giao tiếp **nhanh hơn và rẻ hơn**: dùng **private IP** càng nhiều càng tốt.
- EC2 ở **region khác** → **$0,02/GB** – traffic **liên region** có thể khá đắt.

### Bài học rút ra
1. Dùng **private IP thay vì public IP** để tiết kiệm và có hiệu năng mạng tốt hơn. Đừng dùng public IP để hai instance trong cùng region (khác AZ) giao tiếp.
2. Có **cluster tính toán** cần giao tiếp nhiều giữa các EC2 → đặt **cùng AZ** để tiết kiệm tối đa. Nhưng cái giá là **không còn high availability**: AZ sập thì không có failover. Phải **cân bằng giữa HA và chi phí** theo câu hỏi trong đề.

**Ví dụ điển hình:** RDS database, muốn tạo **read replica** để chạy analytics, rẻ nhất? → tạo read replica **cùng AZ**: **không tốn phí mạng** khi replicate. Tạo ở **AZ khác** → **$0,01/GB** data transfer giữa hai database.

### Egress vs Ingress
- **Egress** = traffic **outbound** – từ AWS ra ngoài.
- **Ingress** = traffic **inbound** – từ ngoài vào AWS – **thường miễn phí**.
- Gửi dữ liệu vào AWS thường miễn phí, **lấy dữ liệu ra thì phải trả tiền** → mục tiêu: **giữ traffic trong AWS** càng nhiều càng tốt.

**Ví dụ:** database trên AWS, ứng dụng chạy ở **data center công ty**. Ứng dụng query lấy **100 MB** từ database, tổng hợp, tính toán, rồi trả kết quả **chỉ 50 KB** cho người dùng → **egress rất cao**, chi phí rất cao vì đã kéo 100 MB ra khỏi AWS.
- Lựa chọn thông minh: **đưa ứng dụng lên EC2 trên AWS**. Nếu giữ dữ liệu **cùng AZ** → query **miễn phí** (100 MB không bị tính), chỉ **50 KB kết quả** gửi ra → rẻ hơn nhiều, **egress được tối thiểu hóa**.
- Dùng **Direct Connect**: chọn **Direct Connect location đặt cùng (co-located) AWS region** để có **phí egress thấp hơn**.

### Giá truyền dữ liệu S3 (ví dụ ở Mỹ)
- Dữ liệu **vào S3** → **miễn phí** (ingress).
- **Tải từ S3 về máy qua Internet** → **$0,09/GB** egress.
- **S3 Transfer Acceleration** (nhanh hơn **50–500%**) → **thêm $0,04–0,08/GB** trên giá data transfer.
- **S3 → CloudFront** → **miễn phí**.
- **CloudFront → Internet** → **$0,085/GB** – rẻ hơn S3 một chút; thêm **caching** → latency thấp hơn; và **request tới CloudFront rẻ hơn ~7 lần** request tới S3 → dùng CloudFront trước S3 tiết kiệm nhiều tiền nếu phù hợp use case.
- **Cross-Region Replication** S3 → **$0,02/GB**.

Con số thay đổi theo thời gian và region, nhưng cần nhớ: **một số dịch vụ có phí cộng thêm**, và các chi phí liên hệ với nhau thế nào.

### NAT Gateway vs Gateway VPC Endpoint
VPC có hai private subnet với EC2 cần truy cập **S3**:
- **Qua Internet**: public subnet có **NAT Gateway**, route tới **IGW** → EC2 → NAT GW → IGW → Internet → S3. Chi phí: **$0,045/giờ** NAT GW + **$0,045/GB** dữ liệu xử lý qua NAT GW + **$0,09/GB** data transfer ra S3 **khác region** (hoặc **$0 nếu cùng region**).
- **Qua VPC Endpoint (Gateway)**: route table khác, route thẳng tới endpoint → dữ liệu đi thẳng từ private subnet → endpoint → S3. **Gateway Endpoint không tốn phí**; trả **$0,01/GB** data transfer vào/ra S3 cùng region.
- → **VPC Endpoint rẻ hơn đáng kể** so với NAT Gateway – đề có thể hỏi.

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng chi phí data transfer (đơn giản hóa)

| Đường đi | Chi phí |
|---|---|
| Internet → EC2 (ingress) | **Miễn phí** |
| EC2 ↔ EC2 **cùng AZ**, private IP | **Miễn phí** |
| EC2 ↔ EC2 **khác AZ**, **private IP** | **$0,01/GB** |
| EC2 ↔ EC2 khác AZ, **public/Elastic IP** | **$0,02/GB** |
| **Khác region** | **$0,02/GB** |
| S3 → Internet | **$0,09/GB** |
| S3 Transfer Acceleration | **+$0,04–0,08/GB** |
| **S3 → CloudFront** | **Miễn phí** |
| CloudFront → Internet | **$0,085/GB** (request rẻ hơn ~7×) |
| S3 Cross-Region Replication | **$0,02/GB** |

### NAT Gateway vs Gateway Endpoint tới S3

| | **NAT Gateway** | **Gateway Endpoint** |
|---|---|---|
| Phí giờ | $0,045/giờ | **$0** |
| Phí xử lý | **$0,045/GB** | **$0** |
| Data transfer cùng region | $0 | $0,01/GB (theo bài giảng) |

### Nguyên tắc tối ưu
```text
1. Private IP > public IP
2. Cùng AZ khi cần giảm chi phí tối đa (đánh đổi HA)
3. Giữ xử lý trong AWS, chỉ đưa kết quả nhỏ ra ngoài (giảm egress)
4. CloudFront trước S3 cho nội dung phục vụ người dùng
5. Gateway Endpoint thay NAT Gateway để truy cập S3/DynamoDB
6. Direct Connect location gần (co-located) region
```

### 💡 Mẹo thi SAA
- **"Read replica cho analytics, rẻ nhất"** → **cùng AZ** (không phí replicate).
- **"Giảm chi phí EC2 private đẩy dữ liệu vào S3 qua NAT"** → **Gateway VPC Endpoint**.
- **"Giảm chi phí tải nội dung S3 cho người dùng toàn cầu"** → **CloudFront**.

> 📝 Ghi chú: Các con số chỉ mang tính minh họa (bài giảng dùng giá us-east-1 tại thời điểm quay). Lưu ý thêm: từ **2/2024**, mọi **public IPv4** (kể cả Elastic IP đang dùng) đều tính phí theo giờ.

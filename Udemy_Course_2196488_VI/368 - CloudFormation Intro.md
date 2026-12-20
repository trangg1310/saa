# Bài 368 – Giới thiệu AWS CloudFormation

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Chào mừng tới phần **triển khai và quản lý hạ tầng ở quy mô lớn**. Công nghệ đầu tiên là **CloudFormation**.

CloudFormation rất quan trọng trên AWS vì nó là cách **khai báo (declarative)** để mô tả hạ tầng AWS – cho **hầu hết mọi loại tài nguyên**.

**Ví dụ:** trong CloudFormation bạn nói: tôi muốn một **security group**, hai **EC2** dùng SG đó, một **S3 bucket**, và một **load balancer** đứng trước các máy. CloudFormation **tự động tạo** tất cả, **đúng thứ tự**, với **đúng cấu hình** bạn chỉ định.

### Lợi ích
**Infrastructure as Code:**
- **Không bao giờ tạo tài nguyên thủ công** như ta đã làm trong khóa học → **kiểm soát** tốt.
- Mọi thay đổi trên hạ tầng AWS phải qua **code review** – cách vận hành cloud rất tốt.

**Chi phí:**
- Mỗi tài nguyên trong **stack** được gắn **tag giống nhau** với các tài nguyên khác của stack → dễ theo dõi chi phí.
- **Ước tính chi phí** tài nguyên từ template.
- **Chiến lược tiết kiệm**: ví dụ ở một môi trường, tự động **xóa template lúc 17:00** (xóa mọi tài nguyên liên quan) và **tạo lại lúc 8:00–9:00** an toàn → không có tài nguyên từ 17:00 tới 8:00. Dễ dàng tạo và xóa tài nguyên – một trong những nguyên tắc lớn nhất của cloud.

**Năng suất:**
- **Hủy và tạo lại** hạ tầng tức thì.
- **Tự sinh sơ đồ** cho template.
- **Lập trình khai báo**: không cần biết phải tạo DynamoDB trước hay EC2 trước – CloudFormation đủ thông minh để tự tìm ra.

**Không phát minh lại bánh xe:**
- Tận dụng **template có sẵn trên web** và tài liệu.
- Hỗ trợ **gần như mọi tài nguyên AWS** – mọi thứ trong khóa học đều được hỗ trợ. Nếu không, dùng **custom resource**.

CloudFormation thực sự là **nền tảng IaC trên AWS**.

### Trực quan hóa
Dùng **Infrastructure Composer** để xem template – ví dụ stack WordPress: thấy mọi tài nguyên (ALB listener, SG của database, SQL database, launch configuration, load balancer…) và **quan hệ giữa chúng** – rất tiện để hiểu sơ đồ kiến trúc.

### Góc nhìn đề thi
Dùng CloudFormation khi cần **infrastructure as code**, khi cần **lặp lại một kiến trúc** ở **môi trường khác, region khác, thậm chí account khác**.

---

## 2. Phân tích & tóm tắt kiến thức

### Khái niệm

| Khái niệm | Ý nghĩa |
|---|---|
| **Template** | File YAML/JSON mô tả tài nguyên |
| **Stack** | Tập tài nguyên tạo từ một template, quản lý như một đơn vị |
| **Change set** | Xem trước thay đổi khi update stack |
| **Parameters / Outputs** | Đầu vào / đầu ra của template |
| **StackSets** | Triển khai stack **nhiều account, nhiều region** |
| **Custom resource** | Tài nguyên chưa hỗ trợ → Lambda tùy biến |

### Ví dụ template tối giản
```yaml
Resources:
  MyInstance:
    Type: AWS::EC2::Instance
    Properties:
      AvailabilityZone: us-east-1a
      ImageId: ami-0a3c3a20c09d6f377
      InstanceType: t2.micro
```

### 💡 Mẹo thi SAA
- **"Lặp lại hạ tầng ở nhiều region/account, có kiểm soát phiên bản"** → **CloudFormation** (đa account/region: **StackSets**).
- **"Xóa môi trường dev mỗi tối, tạo lại mỗi sáng"** → xóa/tạo stack CloudFormation.

> 📝 Ghi chú: **Application Composer** đã đổi tên thành **AWS Infrastructure Composer** (2024).

# Bài 369 – CloudFormation: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo stack đầu tiên
Chuyển sang region **US East (N. Virginia) – us-east-1**, vì template chỉ chạy ở region này (giải thích ngay sau). **Create stack → Prepare template**: chọn template có sẵn, dùng sample template, hoặc build bằng **Application Composer**. Ta chọn **Upload a template file**.

File `0-just-EC2.yaml` trong code khóa học rất đơn giản: một khối **Resources** tạo **MyInstance**, type **EC2 instance**, với vài thuộc tính:
- **AvailabilityZone**: `us-east-1a` → vì vậy phải ở us-east-1;
- **ImageId**: một AMI ID – và **AMI ID gắn với region** → lý do thứ hai;
- **InstanceType**: `t2.micro`.

Upload xong, có thể **View in Application Composer** (tab mới): thấy template **dạng trực quan** – canvas có một component EC2 instance "MyInstance"; tab Template cho xem code, chuyển qua lại **YAML/JSON**.

Quay lại stack → Next → tên **DemoCloudFormation**; **Parameters**: chưa định nghĩa nên bỏ qua → **Tags**: thêm tag `Name = CFDemo` để xem tag hoạt động thế nào → không đụng permissions và các tùy chọn khác → **Submit**.

Template sinh **events**, rất nhanh; tạo ra một **resource**: EC2 instance. Code tạo ra tài nguyên – nên gọi là **Infrastructure as Code**. Trong EC2 console: instance đang chạy, đúng **t2.micro**, đúng **AMI ID** trong template. **Tags**: CloudFormation tự gắn **tên stack**, **logical ID**, **stack ID**, và tag ta chỉ định `CFDemo` → instance được đặt tên đúng.

### Update stack
**Update → Replace existing template** → file `1-ec2-with-sg-eip.yaml`, đầy đủ hơn:
- **Parameters**: mô tả security group;
- **EC2 instance**: giờ có **hai security group**;
- **Elastic IP** gắn vào instance;
- **SSH security group** (mở port 22);
- **Server security group**: port 80 từ mọi nơi, port 22 từ một IP cụ thể.

Áp dụng: được hỏi **parameter** "security group description" → nhập `demo description`. Next → vì là update nên có **change set** – xem trước những gì sẽ thay đổi:
- **Add**: Elastic IP, SSH SG, server SG – mới.
- **Modify** MyInstance, cột **Replacement = True** → instance **bị thay thế**: cái cũ bị xóa, cái mới được tạo. Cần biết nếu có dữ liệu trên EC2.

Submit. CloudFormation rất thông minh: từ code, nhờ change set, biết **tạo gì trước**:
1. Tạo **server SG** và **SSH SG** trước;
2. Rồi mới update EC2: *"requested update requires the creation of a new physical resource"* → EC2 console có **hai instance**: cũ và mới (pending → running);
3. Tạo **MyEIP** và **gắn vào instance mới** (Elastic IPs: đã tạo, có tag, đã gắn – thấy ở Networking của instance);
4. **Cleanup in progress**: **terminate instance cũ**.

Tab **Resources** liệt kê mọi thứ CloudFormation tạo. **View in Application Composer**: kiến trúc mới – EC2 nối Elastic IP và hai security group.

### Xóa
Có thể xóa thủ công EIP, EC2… nhưng **không khuyến khích** – **đừng đụng tay vào gì** khi dùng CloudFormation. Hãy **update template**, hoặc muốn xóa hết thì **Delete stack** → CloudFormation xóa mọi tài nguyên **đúng thứ tự**.

CloudFormation mạnh vì **khai báo**: bạn nói muốn gì, nó tự tìm cách làm; mọi code kiểm soát hạ tầng. Biết viết và dùng nó là kỹ năng rất tốt trên AWS.

---

## 2. Phân tích & tóm tắt kiến thức

### Template v2 (rút gọn)
```yaml
Parameters:
  SecurityGroupDescription:
    Type: String
    Description: Security Group Description

Resources:
  MyInstance:
    Type: AWS::EC2::Instance
    Properties:
      AvailabilityZone: us-east-1a
      ImageId: ami-xxxxxxxx
      InstanceType: t2.micro
      SecurityGroups:
        - !Ref SSHSecurityGroup
        - !Ref ServerSecurityGroup

  MyEIP:
    Type: AWS::EC2::EIP
    Properties:
      InstanceId: !Ref MyInstance

  SSHSecurityGroup:
    Type: AWS::EC2::SecurityGroup
    Properties:
      GroupDescription: Enable SSH access via port 22
      SecurityGroupIngress:
        - { IpProtocol: tcp, FromPort: 22, ToPort: 22, CidrIp: 0.0.0.0/0 }

  ServerSecurityGroup:
    Type: AWS::EC2::SecurityGroup
    Properties:
      GroupDescription: !Ref SecurityGroupDescription
      SecurityGroupIngress:
        - { IpProtocol: tcp, FromPort: 80, ToPort: 80, CidrIp: 0.0.0.0/0 }
        - { IpProtocol: tcp, FromPort: 22, ToPort: 22, CidrIp: 192.168.1.1/32 }
```

### Thứ tự CloudFormation thực hiện khi update
```text
1. Tạo SSHSecurityGroup, ServerSecurityGroup   (không phụ thuộc gì)
2. Thay thế MyInstance (tạo mới)               (phụ thuộc 2 SG qua !Ref)
3. Tạo MyEIP gắn vào instance mới              (phụ thuộc MyInstance)
4. Cleanup: terminate instance cũ
```
→ Thứ tự được suy ra từ **`!Ref` (dependency)**.

### Bài học
| Bài học | Chi tiết |
|---|---|
| AMI ID, AZ | **Theo region** → template hard-code chỉ chạy ở một region (dùng Mappings/SSM parameter để linh hoạt) |
| **Change set** | Xem trước Add/Modify/Remove và **Replacement** |
| Replacement = True | Tài nguyên bị **tạo lại** → mất dữ liệu cục bộ |
| Không sửa tay | Gây **drift**; dùng update template |
| Delete stack | Xóa toàn bộ **đúng thứ tự** |

> 📝 Ghi chú: Application Composer nay là **Infrastructure Composer**.

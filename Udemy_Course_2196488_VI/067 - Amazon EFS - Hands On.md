# Bài 067 – Thực hành Amazon EFS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo file system
Vào EFS → **Create file system**. Có thể đặt tên (tùy chọn) và chọn **VPC** (default VPC) rồi Create luôn, nhưng ta bấm **Customize** để xem các tùy chọn.

**Bước 1 – File system settings**
- **File system type**:
  - **Regional**: file system trong Region, **trải qua nhiều AZ** → sẵn sàng và bền vững dữ liệu rất cao.
  - **One Zone**: giảm chi phí, phải chọn một AZ cụ thể → tốt cho **dev**, không tốt cho **production** (AZ sập thì không truy cập được dữ liệu).
  - → Production dùng **Regional**; bài này dùng Regional.
- **Automatic backups**: nên **bật**.
- **Lifecycle management** (chuyển dữ liệu giữa các tier để tiết kiệm):
  - File **không truy cập 30 ngày** → chuyển sang **Infrequent Access** (rẻ hơn, trừ khi truy cập file).
  - File **không truy cập 90 ngày** → chuyển sang **Archive** (rẻ hơn nữa).
  - **Khi được truy cập lần đầu** → chuyển **về Standard** (vì có thể sẽ được dùng nhiều lại).
- **Encryption**: để **bật**.

**Performance settings – Throughput mode** (3 lựa chọn; mục *Enhanced* chỉ là nhóm gom Elastic và Provisioned):
- **Bursting**: throughput tăng theo dung lượng đang dùng, có thể vượt một chút (vì thế gọi là burst). 1 GB thì throughput theo 1 GB; 1 TB thì throughput cao hơn.
- **Elastic** (**khuyến nghị**): bất kể dung lượng, cung cấp đủ I/O cần, **tự động mở rộng**, **chỉ trả theo mức dùng**. Tốt nhất cho workload có **I/O không đoán trước** (vd. từ 0 lên 100 MB/s trong chớp mắt). Không cần nghĩ tới cấu hình.
- **Provisioned**: khi **biết trước throughput** cần – vd. chắc chắn cần **100 MB/s**, có giới hạn burst 300 MB/s. Vì cấp phát trước nên **trả tiền trước**.

**Additional settings – Performance mode:**
- Với **Elastic**, chỉ có **General Purpose**.
- Với **Bursting** hoặc **Provisioned**, chọn giữa:
  - **General Purpose**: hiệu năng cao, cho ứng dụng **nhạy độ trễ** (latency rất thấp).
  - **Max I/O**: cho workload **song song cao**, chấp nhận **độ trễ cao hơn** để có **nhiều I/O hơn** – hợp Big Data.
- AWS hiện khuyến nghị: **Enhanced + Elastic + General Purpose**.

Nhớ cho kỳ thi: 3 throughput mode **Bursting, Elastic, Provisioned**.

**Bước 2 – Network access**
- Chọn **default VPC**.
- **Mount targets**: vì là Regional nên có **3 AZ**, mỗi AZ gán một **subnet** (mặc định), IP tự động.
- Cần gán **security group** riêng cho EFS: vào EC2 → Security Groups → **Create security group** tên `sg-efs-demo`, mô tả "EFS Demo SG", **chưa có inbound rule nào** → Create. Quay lại EFS, refresh, bỏ security group mặc định, chọn **EFS demo**.

**Bước 3 – File system policy**: tùy chọn, nâng cao, bỏ qua.

**Bước 4 – Review and create** → **Create**. Khi **Available**: dung lượng đang dùng khoảng **6 KB**. EFS **chỉ trả tiền cho dung lượng dùng** → chi phí hiện là 0.

### Mount EFS vào 2 EC2 ở 2 AZ khác nhau

**Instance A:**
- Launch instance tên `Instance A`, **Amazon Linux 2**, **t2.micro**, **không dùng key pair** (sẽ dùng EC2 Instance Connect).
- Network: security group mới cho phép SSH từ mọi nơi; storage 8 GB gp2.
- **Configure storage → File systems → Edit**: báo phải **chọn subnet** trước → quay lên **Network settings → Edit** → subnet **eu-west-1a**.
- Quay lại File systems → có thể thêm **EFS** hoặc **FSx** → **Add shared file system** → chọn EFS vừa tạo, mount point **`/mnt/efs/fs1`**.
- Console sẽ **tự động tạo và gắn security group**, và **tự động mount** bằng cách thêm **user data script** cần thiết. Trước đây phải tự chạy lệnh hoặc tự viết user data → giờ EC2 console làm hộ, rất tiện.
- Launch.

**Instance B:** tương tự, tên `Instance B`, không key pair, subnet **eu-west-1b**, chọn security group **launch-wizard-2** vừa tạo, thêm cùng EFS file system, cùng mount point → Launch.

### Xem security group được tạo tự động
EFS console → tab **Network**: mỗi AZ giờ có nhiều security group – **EFS demo** và **efs-sg-1**, **efs-sg-2** do EC2 console tự tạo và gắn vào EFS.

Xem **efs-sg-2** → inbound rule cho phép giao thức **NFS port 2049**, **source là security group gắn với Instance B**. Vì efs-sg-2 gắn vào EFS, Instance B được phép truy cập EFS. AWS đã thiết lập tất cả.

### Kiểm tra dữ liệu dùng chung
Kết nối cả hai instance bằng **EC2 Instance Connect** (hai tab).

Trên **Instance A** (eu-west-1a):
```bash
ls /mnt/efs/fs1/
sudo su
echo "hello world" > /mnt/efs/fs1/hello.txt
cat /mnt/efs/fs1/hello.txt   # hello world
```

Trên **Instance B** (eu-west-1b):
```bash
ls /mnt/efs/fs1/             # thấy hello.txt
cat /mnt/efs/fs1/hello.txt   # hello world
```

→ EFS đúng là được mount như **ổ đĩa mạng** trên cả hai EC2 ở **hai AZ khác nhau**, và chúng **chia sẻ cùng một EFS**.

### Dọn dẹp
- **Terminate** hai EC2 instance.
- EFS → **Delete** (nhập file system ID).
- Xóa các **security group** thừa đã tạo trong demo.

---

## 2. Tóm tắt kiến thức

| Hạng mục | Lựa chọn trong bài |
|---|---|
| File system type | **Regional** (prod) / One Zone (dev) |
| Backup | Bật |
| Lifecycle | 30 ngày → IA, 90 ngày → Archive, truy cập lần đầu → Standard |
| Throughput | **Elastic** (khuyến nghị) |
| Performance | General Purpose |
| Mount targets | 1 subnet/AZ, kèm security group |
| Mount point | `/mnt/efs/fs1` |
| Port | **NFS 2049** |

### Điểm then chốt
- Security group của EFS phải cho phép **inbound NFS 2049** từ security group của EC2.
- EC2 console hỗ trợ **tự động mount EFS** (tự tạo SG + user data).
- Dữ liệu ghi từ instance ở AZ A **thấy ngay** ở instance AZ B.

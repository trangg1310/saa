# Bài 066 – Amazon EFS (Elastic File System)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Amazon EFS (Elastic File System)** là một **NFS (Network File System) được quản lý (managed)**. Vì là network file system, nó **mount được lên nhiều EC2 instance**, và các instance có thể ở **nhiều AZ khác nhau** – đó là sức mạnh của EFS.

- **Sẵn sàng cao (highly available)**, **rất dễ mở rộng (scalable)**, nhưng **đắt** – khoảng **gấp 3 lần EBS gp2**.
- **Trả theo mức dùng (pay per use)** – **không cần cấp phát dung lượng trước**.

**Sơ đồ:** EFS file system được bao quanh bởi một **security group**. Nhiều EC2 instance ở **us-east-1a**, **us-east-1b**, **us-east-1c** đều có thể **kết nối cùng lúc** vào cùng một network file system qua EFS.

**Use cases:** quản lý nội dung (content management), web serving, chia sẻ dữ liệu, **WordPress**.

### Đặc điểm
- Dùng giao thức **NFS** (NFSv4.1) bên trong.
- Kiểm soát truy cập bằng **security group**.
- ⚠️ **Chỉ tương thích với AMI Linux**, **không dùng cho Windows**.
- Bật **mã hóa at rest** bằng **KMS**.
- Là file system chuẩn trên Linux, dùng **POSIX**, có **file API chuẩn**.
- **Không cần lên kế hoạch dung lượng trước** – file system **tự động mở rộng**, trả tiền theo **mỗi GB dữ liệu sử dụng**.

### Quy mô
- **Hàng nghìn NFS client đồng thời**, throughput **10+ GB/s**.
- Tự động tăng tới quy mô **petabyte**.

### Performance Mode (chọn khi tạo)
- **General Purpose** (mặc định): cho use case **nhạy cảm độ trễ** – web server, CMS…
- **Max I/O**: độ trễ cao hơn, **throughput cao hơn**, **xử lý song song cao** → Big Data, xử lý media.

### Throughput Mode
- **Bursting**: throughput tăng theo dung lượng lưu trữ – ví dụ 1 TB = **50 MiB/s + burst tới 100 MiB/s** (không cần nhớ số).
- **Provisioned**: đặt throughput **bất kể dung lượng** – vd. **1 GiB/s cho 1 TB** lưu trữ → **tách rời** throughput khỏi dung lượng.
- **Elastic**: **tự động tăng/giảm throughput** theo workload – vd. tới **3 GiB/s đọc** và **1 GiB/s ghi** → phù hợp **workload không đoán trước được**.

### Storage Classes
**Storage tiers** – tính năng **lifecycle management** chuyển file sang tier khác sau một số ngày:
- **Standard**: file **truy cập thường xuyên**.
- **Infrequent Access (EFS-IA)**: **tốn phí khi truy xuất** file, nhưng **giá lưu trữ thấp hơn**.
- **Archive**: dữ liệu **hiếm khi truy cập** (vài lần/năm) → **rẻ hơn nhiều** để lưu trữ.
- **Lifecycle policies**: định nghĩa sau bao nhiêu ngày file chuyển sang tier nào. Ví dụ: file trong EFS Standard **không được truy cập 60 ngày** → chuyển sang **EFS-IA**.

**Availability & durability:**
- **Standard (Regional / Multi-AZ)**: EFS trải qua nhiều AZ → phù hợp **production**, chống chịu thảm họa.
- **One Zone**: chỉ **một AZ** → rẻ hơn, phù hợp **development**, vẫn có backup mặc định, tương thích với IA → **EFS One Zone-IA**.

Dùng đúng storage class có thể **tiết kiệm tới 90%** chi phí.

---

## 2. Phân tích & tóm tắt kiến thức

| Đặc điểm | EFS |
|---|---|
| Loại | **File storage (NFS v4.1)**, managed |
| Chia sẻ | **Nhiều EC2, nhiều AZ** cùng lúc |
| OS | **Chỉ Linux** (POSIX) |
| Dung lượng | **Tự động mở rộng**, pay-per-use, tới PB |
| Giá | ~**3× gp2** |
| Bảo mật | Security group (port **2049**), KMS encryption at rest |

### Các tùy chọn cấu hình
| Nhóm | Lựa chọn | Khi nào |
|---|---|---|
| **Performance mode** | General Purpose | Latency thấp: web, CMS (mặc định) |
| | Max I/O | Throughput/parallel cao: big data, media |
| **Throughput mode** | Bursting | Throughput theo dung lượng |
| | Provisioned | Throughput cố định, không phụ thuộc dung lượng |
| | **Elastic** | Workload **không dự đoán được** (khuyến nghị) |
| **Storage tier** | Standard / IA / Archive | Theo tần suất truy cập + lifecycle policy |
| **Availability** | Regional (Multi-AZ) / One Zone | Prod / Dev |

### Mẹo thi SAA
- "File system dùng chung cho nhiều EC2 **ở nhiều AZ**, Linux" → **EFS**.
- "Windows file share" → **không phải EFS** → **FSx for Windows** (bài 175).
- "Giảm chi phí file ít truy cập" → **EFS-IA + lifecycle policy**.
- "Rẻ nhất, dev, chấp nhận 1 AZ" → **EFS One Zone-IA**.

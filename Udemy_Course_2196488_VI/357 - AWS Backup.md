# Bài 357 – AWS Backup

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**AWS Backup** là dịch vụ **fully managed**, cho phép **quản lý tập trung và tự động hóa backup** trên các dịch vụ AWS – danh sách ngày càng dài. Mục tiêu: **một nơi tập trung**, **không viết script tùy biến**, **không quy trình thủ công**, có cái nhìn tập trung về chiến lược backup.

### Dịch vụ hỗ trợ
**EC2, EBS, S3, RDS** (mọi engine), **Aurora, DynamoDB, DocumentDB, Neptune, EFS, FSx** (kể cả Lustre và Windows File Server), **Storage Gateway** (Volume Gateway)… và còn nhiều nữa theo thời gian.

### Tính năng
- **Cross-region backup**: đẩy backup sang region khác cho chiến lược DR – tất cả ở một nơi.
- **Cross-account backup**: khi dùng nhiều account.
- **Point-in-time recovery (PITR)** cho dịch vụ hỗ trợ như Aurora.
- Backup **on-demand** và **theo lịch**.
- **Backup policy dựa trên tag**: ví dụ chỉ backup tài nguyên gắn tag `production`.
- **Backup Plan** (chính sách backup) định nghĩa:
  - **Tần suất**: mỗi 12 giờ, hàng tuần, hàng tháng, hoặc **cron expression**;
  - **Backup window**;
  - **Chuyển sang Cold Storage**: không bao giờ, hoặc sau vài ngày/tuần/tháng/năm;
  - **Retention period**: mãi mãi, hoặc số ngày/tuần/tháng/năm.

### Cách hoạt động
Tạo **backup plan** → **gán tài nguyên AWS** quan trọng → dữ liệu **tự động backup** vào **S3** trong một **bucket nội bộ riêng của AWS Backup**.

### Backup Vault Lock
- Áp dụng chính sách **WORM – Write Once Read Many**: mọi backup trong **Backup Vault** **không thể bị xóa**.
- Chứng minh được nhờ **Vault Lock Policy** rằng backup không xóa được.
- Thêm một lớp bảo vệ chống **xóa nhầm hoặc xóa ác ý**, và chống cập nhật **rút ngắn hoặc thay đổi thời gian retention**.
- **Ngay cả root user cũng không xóa được** backup khi bật.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
Backup Plan (tần suất, window, cold storage, retention)
      │  gán tài nguyên (theo ID hoặc TAG)
      ▼
EC2 / EBS / S3 / RDS / Aurora / DynamoDB / EFS / FSx / Storage Gateway ...
      │  tự động
      ▼
Backup Vault (S3 nội bộ) ──copy──► Vault ở region khác / account khác
      └─ Vault Lock (WORM, root cũng không xóa được)
```

### AWS Backup trong một bảng

| Tính năng | Giá trị |
|---|---|
| Quản lý | **Tập trung**, managed, không script |
| Lịch | On-demand, schedule, cron |
| Chọn tài nguyên | **Theo tag** hoặc ID |
| Lifecycle | Chuyển **cold storage**, **retention** |
| DR | **Cross-region**, **cross-account** (với Organizations) |
| Khôi phục | **PITR** cho dịch vụ hỗ trợ |
| Bất biến | **Vault Lock (WORM)** |

### 💡 Mẹo thi SAA
- **"Quản lý backup tập trung cho nhiều dịch vụ/nhiều account"** → **AWS Backup**.
- **"Backup không thể bị xóa kể cả bởi root, tuân thủ"** → **AWS Backup Vault Lock**.
- **"Tự động backup mọi tài nguyên có tag Environment=prod"** → **Backup Plan theo tag**.

# Bài 358 – AWS Backup: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Mở dịch vụ **AWS Backup** → **Create Backup plan**. Có ba lựa chọn: **bắt đầu từ template**, **build a new plan**, hoặc **định nghĩa bằng JSON**. Đơn giản nhất là template: ví dụ **Daily-35day-Retention**, **Daily-Monthly-1yr-Retention**… Chọn **Daily-Monthly-1yr-Retention**, đặt tên **TestPlan**.

### Backup rules
Một plan có thể có **nhiều backup rule** – ở đây có hai: **daily** và **monthly**.

**Daily backup:**
- **Rule name**;
- **Backup vault** – nơi lưu backup: dùng vault mặc định của AWS hoặc **tạo vault mới**;
- **Backup frequency**, **backup window**: bắt đầu **5:00 AM UTC**, **start within 8 giờ**, hoặc tùy chỉnh;
- **Chuyển sang cold storage**: never, hoặc sau vài ngày/tuần/tháng/năm;
- **Retention period**: rule này giữ **5 tuần**;
- **Copy to destination**: ví dụ **region khác** cho mục đích DR.

**Monthly backup:** vào vault mặc định, **ngày 1 mỗi tháng**, **chuyển cold storage sau 1 tháng**, **giữ 1 năm**.

→ **Create plan**.

### Gán tài nguyên
**Assign resources**, tên **TestAssignments**:
- **IAM role**: dùng **default role** (tự tạo role đủ quyền) hoặc role riêng.
- **Resource selection**:
  1. **Include all resource types**; hoặc
  2. **Include specific resource types** – ví dụ chỉ **DynamoDB**, chọn bảng cụ thể hoặc tất cả bảng.
- Với **all resource types**, thường **kết hợp với tag**: ví dụ **key `environment` = value `production`** thì backup.

→ **Assign resources**.

Minh họa: vào EC2 tạo **EBS volume 1 GB** gắn tag **environment = production** → volume **tự động được backup** bởi plan vì có tag đúng. Có thể có **nhiều assignment** trong plan.

### Theo dõi
- Plan chạy tự động; backup nằm trong **Backup vaults**.
- **Jobs**: **backup jobs**, **restore jobs**, **copy jobs**.
- **Settings**: backup policies, **cross-account monitoring**, **cross-account backup**…

### Dọn dẹp
Xóa **EBS volume** (hoặc đợi một ngày xem backup có chạy không), xóa **assignment** (gõ tên), xóa **backup rule** hoặc xóa luôn **backup plan** (gõ tên → delete).

---

## 2. Phân tích & tóm tắt kiến thức

### Cấu trúc Backup Plan
```text
Backup Plan "TestPlan"
├── Rule "Daily":   cron hàng ngày 05:00 UTC, window 8h, retention 5 tuần, (copy → region khác)
├── Rule "Monthly": ngày 1 hàng tháng, cold storage sau 1 tháng, retention 1 năm
└── Resource assignment "TestAssignments"
     ├── IAM role: AWSBackupDefaultServiceRole
     └── Selection: All resource types + tag environment=production
```

### Lưu ý cold storage
Backup chuyển sang **cold storage** phải được lưu **tối thiểu 90 ngày** → retention phải ≥ thời điểm chuyển + 90 ngày.

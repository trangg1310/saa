# Bài 059 – Thực hành EBS Snapshots

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo snapshot
Ta có volume **gp2 2 GB**. **Actions → Create snapshot** → Description `DemoSnapshot` → **Create snapshot**.

Menu trái → **Snapshots**: thấy snapshot vừa tạo, trạng thái **Completed**, **100% available**, kèm thông tin chi tiết.

### Copy snapshot sang Region khác
Chuột phải → **Copy snapshot** → chọn **bất kỳ Region đích** nào. Rất hữu ích cho **chiến lược Disaster Recovery** – đảm bảo dữ liệu được sao lưu ở Region khác. (Giảng viên không làm.)

### Tạo volume từ snapshot
**Actions → Create volume from snapshot** → **gp2 2 GB**, **AZ đích không cần giữ eu-west-1a**, có thể chọn **eu-west-1b**. Có thể **mã hóa** volume và thêm tag → **Create volume**.

Vào **Volumes**: giờ có **2 volume**, một cái được **khôi phục từ snapshot** ở **eu-west-1b**. Nhờ snapshot, ta có thể "copy" EBS volume **qua các AZ**.

### Recycle Bin
Từ Snapshots → **Recycle Bin**: bảo vệ **EBS Snapshots** và **AMI** khỏi xóa nhầm.
- **Create retention rule**: tên `DemoRetentionRule`, resource type **EBS Snapshots**, **Apply to all resources**, giữ lại **1 ngày**.
- **Rule lock settings**: để **Unlocked** để có thể xóa rule bất cứ lúc nào → **Create retention rule**.

### Storage tier
Quay lại EC2 → Snapshots. Snapshot hiện ở **Standard** storage tier. Có thể **Archive snapshot** để chuyển sang mức giá khác (rẻ hơn), nhưng khi restore phải đợi **24–72 giờ**.

### Xóa và khôi phục
**Delete snapshot** → biến mất khỏi danh sách. Trước đây xóa là mất vĩnh viễn. Nhưng nhờ Recycle Bin: vào **Recycle Bin → Resources**, refresh → snapshot **xuất hiện ở đây** → chọn → **Recover** → snapshot **trở lại** EC2 console.

---

## 2. Tóm tắt

| Thao tác | Đường dẫn |
|---|---|
| Tạo snapshot | Volumes → Actions → **Create snapshot** |
| Copy sang Region khác | Snapshots → Actions → **Copy snapshot** |
| Tạo volume ở AZ khác | Snapshots → Actions → **Create volume from snapshot** (chọn AZ, có thể encrypt) |
| Archive | Snapshots → Actions → **Archive snapshot** (restore 24–72h) |
| Bảo vệ xóa nhầm | **Recycle Bin → Create retention rule** (EBS Snapshots / AMI) |
| Khôi phục | Recycle Bin → Resources → **Recover** |

💡 Lưu ý: khi tạo volume từ snapshot, có thể **bật mã hóa** – đây là cách mã hóa một volume chưa mã hóa (xem bài 065).

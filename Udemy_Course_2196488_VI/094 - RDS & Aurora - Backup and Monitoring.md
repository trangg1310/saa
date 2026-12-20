# Bài 094 – RDS & Aurora: Backup, Restore và Cloning

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### RDS Backups
**1. Automated backups (backup tự động)**
- RDS tự động **backup toàn bộ (full) mỗi ngày** trong **backup window** của database.
- Thêm vào đó, **mỗi 5 phút** **transaction log** được backup → bản backup gần nhất là **5 phút trước**.
- → Có thể **khôi phục về bất kỳ thời điểm nào** cho tới **5 phút trước** (point-in-time).
- **Retention: 1 đến 35 ngày**. Đặt **0** để **tắt** automated backups.

**2. Manual DB Snapshots (snapshot thủ công)**
- Do **người dùng kích hoạt thủ công**.
- **Giữ bao lâu tùy ý** – automated backup thì hết hạn, manual snapshot thì không.

**Mẹo tiết kiệm chi phí (có thể ra thi):** có RDS database chỉ dùng **2 giờ mỗi tháng**. Nếu **stop** database thì **vẫn phải trả tiền storage**. Thay vào đó: dùng xong 2 giờ → **chụp snapshot** → **xóa database gốc**. Snapshot **rẻ hơn nhiều** so với storage của RDS. Khi cần dùng lại → **restore** từ snapshot.

### Aurora Backups
- **Automated backups 1–35 ngày**, **không thể tắt** (RDS thì tắt được).
- **Point-in-time recovery** tới bất kỳ thời điểm nào trong khoảng đó.
- **Manual DB snapshots**: kích hoạt thủ công, giữ bao lâu tùy ý.
→ Rất giống RDS.

### Các lựa chọn Restore
- **Restore automated backup hoặc manual snapshot** của RDS/Aurora → luôn **tạo database MỚI**.
- **Restore MySQL RDS từ S3** (S3 là dịch vụ lưu trữ object trên AWS, học sau):
  1. Tạo **backup database on-premises**.
  2. Đặt lên **Amazon S3**.
  3. **Restore file backup** từ S3 vào **RDS instance mới chạy MySQL**.
- **Restore MySQL Aurora cluster từ S3**:
  1. Backup database on-premises bằng phần mềm **Percona XtraBackup** (hiện chỉ hỗ trợ cái này).
  2. File backup đưa lên **S3**.
  3. Restore vào **Aurora cluster mới chạy MySQL**.
- Khác biệt: vào **RDS MySQL** chỉ cần backup thông thường; vào **Aurora MySQL** phải backup bằng **Percona XtraBackup**.

### Aurora Database Cloning
- Tạo **Aurora DB cluster mới từ cluster có sẵn**.
- Ví dụ: có database **production** trên Aurora, muốn chạy test trên bản sao dữ liệu ở môi trường **staging** → **clone** production → được database mới (vd. **Staging Aurora**).
- **Rất nhanh** – nhanh hơn **snapshot & restore**.
- Dùng giao thức **copy-on-write**:
  - Ban đầu clone **dùng chung data volume** với cluster gốc → nhanh, hiệu quả, không copy dữ liệu.
  - Khi có cập nhật trên production hoặc staging → **cấp phát thêm storage**, dữ liệu được **copy và tách riêng**.
- → **Nhanh, tiết kiệm**, rất hữu ích để có database staging từ production **không ảnh hưởng production**, không cần snapshot & restore.

---

## 2. Tóm tắt kiến thức

| | RDS | Aurora |
|---|---|---|
| Automated backup | Full hằng ngày + transaction log **mỗi 5 phút** | Liên tục |
| Retention | **1–35 ngày**, **tắt được (0)** | **1–35 ngày**, **không tắt được** |
| PITR | Tới 5 phút trước | Bất kỳ thời điểm trong retention |
| Manual snapshot | Giữ vô thời hạn | Giữ vô thời hạn |
| Restore | Luôn tạo **DB mới** | Luôn tạo **DB mới** |
| Từ on-prem qua S3 | Backup MySQL thường | **Percona XtraBackup** |
| Cloning | — | **Copy-on-write**, nhanh hơn snapshot/restore |

### Mẹo thi SAA
- "DB dùng vài giờ/tháng, giảm chi phí" → **snapshot + xóa DB**, restore khi cần (stop vẫn tốn storage).
- "Tạo môi trường staging từ production Aurora nhanh nhất" → **Aurora Cloning**.
- "Migrate MySQL on-prem vào Aurora qua S3" → **Percona XtraBackup**.
- Automated backup **Aurora không tắt được**.

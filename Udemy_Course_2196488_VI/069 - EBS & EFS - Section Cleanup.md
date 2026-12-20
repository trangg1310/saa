# Bài 069 – Dọn dẹp section EBS & EFS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Dọn dẹp toàn bộ section này:

1. **EFS**: chọn file system → **Actions → Delete**, nhập **file system ID** (copy & paste) → xóa.
2. **EC2 instances**: đảm bảo **terminate** mọi instance đang chạy.
3. **Volumes**: mọi volume ở trạng thái **available** đều phải xóa → chuột phải → **Delete volume**.
4. **Snapshots**: bạn đã tạo vài snapshot → **xóa hết** để không trả phí lưu trữ snapshot.
5. **Security groups**: sẽ có rất nhiều security group → có thể xóa phần lớn, **trừ security group `default`** (đừng xóa cái đó). Security group **chỉ xóa được khi đã terminate hết EC2 instance liên quan**, nên có thể chưa xóa được ngay – cứ thử lại cho tới khi được. Ví dụ security group EC2 cho EFS vẫn đang được instance dùng → phải đợi instance tắt hẳn mới xóa được.

Dọn dẹp xong là sẵn sàng cho section tiếp theo.

---

## 2. Checklist dọn dẹp

- [ ] Xóa **EFS file system**
- [ ] **Terminate** mọi EC2 instance
- [ ] Xóa mọi **EBS volume** trạng thái *available*
- [ ] Xóa mọi **EBS snapshot** (kiểm tra cả **Recycle Bin** nếu có retention rule – bài 059)
- [ ] **Deregister AMI** đã tạo (bài 061) + xóa snapshot đi kèm
- [ ] Release **Elastic IP** (nếu còn – bài 048)
- [ ] Xóa **security group** thừa (giữ `default`)
- [ ] (Tùy chọn) Xóa **placement groups**, **ENI** tự tạo (miễn phí)

💡 Những thứ **vẫn tính tiền khi không dùng**: EBS volume, snapshot, AMI (snapshot), Elastic IP, EFS (theo dung lượng). Kiểm tra lại **Billing → Free Tier** (bài 031).

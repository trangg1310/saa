# Bài 351 – Disaster Recovery trên AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Disaster recovery (DR) là kiến thức **rất quan trọng** với Solutions Architect, và đề thi yêu cầu bạn biết. Có một whitepaper về DR – nên đọc, nhưng tôi đã tóm tắt mọi thứ rõ ràng bằng biểu đồ trong bài này.

### Thảm họa là gì
**Bất kỳ sự kiện nào** gây tác động tiêu cực tới **tính liên tục kinh doanh** hoặc **tài chính** của công ty. Disaster recovery là **chuẩn bị và phục hồi** sau thảm họa.

### Các kiểu DR
- **On-premises → on-premises**: data center thứ nhất ở California, thứ hai ở Seattle – DR truyền thống, **rất, rất đắt**.
- **Hybrid recovery**: on-prem là data center chính, gặp thảm họa thì dùng **cloud**.
- **Toàn cloud**: **AWS region A → region B**.

### Hai thuật ngữ then chốt: RPO và RTO
- **RPO – Recovery Point Objective**: về cơ bản là **tần suất backup** – có thể quay lại thời điểm bao xa. Khi thảm họa xảy ra, khoảng thời gian **giữa RPO và thảm họa** là **dữ liệu bị mất**. Ví dụ backup mỗi giờ → quay lại được 1 giờ trước → **mất 1 giờ dữ liệu**. RPO có thể là 1 giờ, có thể 1 phút, tùy yêu cầu. RPO = **bạn chấp nhận mất bao nhiêu dữ liệu**.
- **RTO – Recovery Time Objective**: thời điểm **phục hồi xong**. Khoảng **giữa thảm họa và RTO** là **downtime** của ứng dụng. Có khi 24 giờ downtime chấp nhận được (tôi không nghĩ vậy), có khi chỉ được 1 phút.
- Tối ưu RPO và RTO **định hướng quyết định kiến trúc**; càng nhỏ thường **càng đắt**.

### Bốn chiến lược DR
1. **Backup and Restore**;
2. **Pilot Light**;
3. **Warm Standby**;
4. **Hot Site / Multi-Site**.

Xếp theo thứ tự: chi phí tăng dần, **RTO giảm dần** (ít downtime hơn).

### 1. Backup and Restore – RPO cao
- Data center công ty và AWS Cloud có bucket S3. Backup dữ liệu theo thời gian: dùng **Storage Gateway**, **lifecycle policy** đưa dữ liệu vào **Glacier** để tối ưu chi phí; hoặc mỗi tuần gửi lượng lớn dữ liệu vào Glacier bằng **Snowball** → **RPO ~1 tuần** (data center cháy thì mất 1 tuần dữ liệu).
- Trên AWS: **EBS, Redshift, RDS** – lên lịch **snapshot** định kỳ → RPO **24 giờ hoặc 1 giờ** tùy tần suất.
- Khi thảm họa xảy ra: dùng **AMI** tạo lại EC2, **restore từ snapshot** tạo lại RDS, EBS, Redshift… → mất nhiều thời gian → **RTO cao**.
- Lý do dùng: **rẻ** – không quản lý hạ tầng trung gian, chỉ tạo lại khi cần; **chi phí duy nhất là lưu backup**. Dễ, không đắt, **RPO cao, RTO cao**.

### 2. Pilot Light
- **Một phiên bản nhỏ** của ứng dụng **luôn chạy** trên cloud – thường là **phần lõi quan trọng (critical core)** – gọi là "pilot light" (ngọn lửa mồi).
- Giống Backup and Restore nhưng **nhanh hơn** vì hệ thống quan trọng **đã chạy sẵn**; khi phục hồi chỉ cần thêm các hệ thống kém quan trọng hơn.
- Ví dụ: data center có server và database. **Replication dữ liệu liên tục** từ database quan trọng vào **RDS luôn chạy**. EC2 chưa quan trọng → **không chạy**. Khi thảm họa: **Route 53** failover từ server on-prem, **tạo EC2** trên cloud; RDS đã sẵn sàng.
- **RPO thấp hơn, RTO thấp hơn**, vẫn kiểm soát chi phí (chỉ RDS chạy). Phổ biến. Nhớ: **chỉ cho hệ thống lõi**.

### 3. Warm Standby
- **Toàn bộ hệ thống chạy**, nhưng **kích thước tối thiểu**. Sẵn sàng, khi thảm họa thì **scale lên tải production**.
- Ví dụ: data center có reverse proxy, app server, primary database; Route 53 trỏ DNS về data center. Trên cloud: replication tới **RDS secondary đang chạy**, **EC2 Auto Scaling group** chạy **capacity tối thiểu** (đang nói chuyện với database của data center), và **ELB** sẵn sàng.
- Thảm họa: **Route 53 failover sang ELB**, đổi nơi ứng dụng lấy dữ liệu sang RDS trên cloud, **Auto Scaling** scale nhanh.
- Đắt hơn (ELB, EC2 ASG luôn chạy) nhưng **giảm RPO và RTO**.

### 4. Multi-Site / Hot Site
- **RTO rất thấp** – phút hoặc giây – nhưng **rất đắt**.
- **Hai môi trường production đầy đủ** chạy trên AWS và on-prem, có data replication.
- Route 53 định tuyến request tới **cả** data center và AWS – kiểu **active-active**.
- Failover sẵn sàng; chạy hạ tầng multi-DC.
- **Toàn cloud**: kiến trúc tương tự nhưng **multi-region** – ví dụ **Aurora Global Database**: primary ở một region, replicate sang region khác; cả hai region đều phục vụ; failover thì region kia sẵn sàng ở quy mô production.

Đề sẽ cho tình huống và hỏi khuyến nghị chiến lược nào.

### Mẹo DR thực tế
**Backup:**
- **EBS Snapshot**, **RDS automated snapshot/backup**…
- Đẩy snapshot định kỳ lên **S3, S3 IA, Glacier**; **lifecycle policy**; **Cross-Region Replication** để backup ở region khác.
- Đưa dữ liệu on-prem lên cloud: **Snowball** hoặc **Storage Gateway**.

**High availability:**
- **Route 53** chuyển DNS từ region này sang region khác – rất hữu ích, dễ làm.
- **Multi-AZ**: **RDS Multi-AZ**, **ElastiCache Multi-AZ**, **EFS**, **S3** – HA mặc định nếu bật.
- Mạng: có **Direct Connect** mà kết nối hỏng → **Site-to-Site VPN** làm phương án phục hồi.

**Replication:**
- **RDS Replication (Cross Region)**, **Aurora + Global Database**;
- Phần mềm replication database từ on-prem lên RDS;
- **Storage Gateway**.

**Tự động hóa:**
- **CloudFormation**, **Elastic Beanstalk** tạo lại toàn bộ môi trường mới trên cloud rất nhanh;
- **CloudWatch** alarm → **recover hoặc reboot** EC2;
- **Lambda** cho tự động hóa tùy biến – tự động hóa toàn bộ hạ tầng AWS.
- Tự động hóa được toàn bộ DR → sẵn sàng thành công.

**Chaos testing:**
- Làm sao biết phục hồi được? **Tạo ra thảm họa.** Ví dụ nổi tiếng: **Netflix** chạy mọi thứ trên AWS, tạo **Simian Army**, **terminate ngẫu nhiên EC2** – **ngay trên production**, không phải môi trường test – để chắc hạ tầng **chịu được mọi loại lỗi**. Đó là **Chaos Monkey**.

---

## 2. Phân tích & tóm tắt kiến thức

### RPO vs RTO
```text
        ◄──── Data loss ────►◄──── Downtime ────►
────────┼────────────────────┼───────────────────┼────────► thời gian
       RPO               DISASTER               RTO
 (backup gần nhất)                      (phục hồi xong)
```

| | **RPO** | **RTO** |
|---|---|---|
| Đo | **Dữ liệu mất** (bao xa về quá khứ) | **Thời gian ngừng hoạt động** |
| Giảm bằng | Backup/replication **thường xuyên hơn** | Hạ tầng **chạy sẵn**, tự động hóa |

### So sánh 4 chiến lược (học thuộc)

| Chiến lược | Trên AWS chạy gì | RPO / RTO | Chi phí |
|---|---|---|---|
| **Backup & Restore** | **Chỉ backup** (S3/Glacier/snapshot) | **Giờ–ngày** / **giờ** | 💲 |
| **Pilot Light** | **Lõi dữ liệu** (DB replicate) chạy; app **tắt** | Phút / **chục phút** | 💲💲 |
| **Warm Standby** | **Toàn bộ stack, size nhỏ** (ELB + ASG min + DB) | Giây–phút / **phút** | 💲💲💲 |
| **Multi-Site / Hot Site** | **Full production**, **active-active** | ~0 / **giây** | 💲💲💲💲 |

### Phân biệt Pilot Light vs Warm Standby
```text
Pilot Light : DB chạy ✅  | App server ❌ (tạo khi DR)  | ELB ❌
Warm Standby: DB chạy ✅  | App server ✅ (min size)    | ELB ✅ → chỉ cần scale up
```

### Công cụ theo mục tiêu

| Mục tiêu | Dịch vụ |
|---|---|
| Backup | EBS/RDS snapshot, **AWS Backup**, S3 CRR, Glacier, Snowball, Storage Gateway |
| HA | Route 53 failover, Multi-AZ, DX + **VPN backup** |
| Replication | RDS cross-region read replica, **Aurora Global Database**, DMS, **DRS** |
| Tự động | CloudFormation, Beanstalk, CloudWatch alarm recover, Lambda |
| Kiểm thử | **Chaos engineering** (AWS **Fault Injection Service**) |

### 💡 Mẹo thi SAA
- **"Chi phí thấp nhất, chấp nhận RTO/RPO vài giờ"** → **Backup & Restore**.
- **"Chỉ database lõi chạy liên tục, server dựng lại khi cần"** → **Pilot Light**.
- **"Bản thu nhỏ của toàn bộ môi trường đang chạy, scale up khi DR"** → **Warm Standby**.
- **"RTO gần 0, active-active"** → **Multi-Site**.
- **"RPO < 1 giây, RTO < 1 phút cho database multi-region"** → **Aurora Global Database**.

> 📝 Ghi chú: AWS có dịch vụ managed cho chaos engineering là **AWS Fault Injection Service (FIS)**.

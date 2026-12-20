# Bài 232 – Tóm tắt Amazon Aurora

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tóm tắt **Amazon Aurora**. Aurora có **API tương thích** với hai engine: **PostgreSQL** và **MySQL**.

Aurora rất đặc biệt vì **storage và compute tách rời**.

### Storage
- Dữ liệu được lưu **6 bản sao trên 3 AZ** theo mặc định, **không đổi được** → Aurora **high availability**.
- Nếu storage có vấn đề, có **tự chữa lành (self-healing)** phía sau.
- Muốn tăng storage? Không vấn đề – có **auto scaling** sẵn.

### Compute
- Các DB instance được **gom thành cluster**, có thể trải **nhiều AZ**.
- Nếu có **read replica**, có thể **auto scale** chúng khi tải tăng.
- Vì là cluster nhiều instance, cần **endpoint** để biết ghi và đọc ở đâu: **writer endpoint** và **reader endpoint**.

Có **cùng tính năng bảo mật, giám sát, bảo trì** như RDS vì về cơ bản dùng engine tương tự. Cần biết các lựa chọn **backup & restore** của Aurora – không tóm tắt ở đây, xem lại bài cũ nếu cần.

### Tính năng bổ sung
- **Aurora Serverless**: cho workload **khó đoán và gián đoạn (intermittent)**, **không cần lên kế hoạch capacity**.
- **Aurora Global Database**: tới **16 DB read instance** ở mỗi region phụ; **nhân bản storage giữa các region thường dưới 1 giây** – điều cần để ý trong đề. Khi region chính gặp sự cố, có thể **promote region phụ** thành primary mới.
- **Aurora Machine Learning**: chạy ML trên Aurora qua **SageMaker** và **Comprehend**.
- **Aurora Database Cloning**: tạo **database test/staging** từ production – tạo **cluster Aurora mới** từ cluster hiện có, **nhanh hơn nhiều** so với snapshot rồi restore.

**Use case:** giống RDS, nhưng **ít bảo trì hơn**, **linh hoạt hơn**, **hiệu năng cao hơn**, **nhiều tính năng hơn** – khiến Aurora là lựa chọn tuyệt vời.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc Aurora
```text
           Writer endpoint                Reader endpoint (load balance)
                 │                               │
          [Primary instance]      [Replica] [Replica] ... (≤ 15, auto scaling)
                 └───────────────┬───────────────┘
         Shared storage volume: 6 bản sao / 3 AZ, self-healing, auto-grow
```

### Tính năng đặc trưng

| Tính năng | Dùng khi | Con số |
|---|---|---|
| **Aurora Serverless** | Tải **khó đoán, gián đoạn** | Không cần capacity planning |
| **Global Database** | **DR đa region**, đọc độ trễ thấp toàn cầu | Replication **< 1 s**; tới **16 reader/region phụ**; promote region phụ |
| **Aurora ML** | Dự đoán bằng ML qua SQL | SageMaker, Comprehend |
| **Database Cloning** | Tạo **staging/test** từ prod | Nhanh hơn snapshot + restore (copy-on-write) |

### RDS vs Aurora

| | **RDS** | **Aurora** |
|---|---|---|
| Engine | 6 engine | **MySQL, PostgreSQL** |
| Storage | EBS gắn instance | **Cluster volume chung, 6 bản/3 AZ** |
| Read replica | Tối đa 15 | Tối đa **15**, replica lag thấp, auto scaling |
| Failover | ~1–2 phút (Multi-AZ) | **Nhanh hơn** (~30 s) |
| Serverless / Global / Cloning | ❌ | ✅ |

### 💡 Mẹo thi SAA
- **"Replication cross-region < 1 giây, DR với RPO/RTO rất thấp cho SQL"** → **Aurora Global Database**.
- **"Tạo môi trường test từ prod nhanh"** → **Aurora Cloning**.
- **"Workload SQL thỉnh thoảng mới chạy, khó đoán"** → **Aurora Serverless**.

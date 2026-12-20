# Bài 359 – Application Discovery Service & Application Migration Service (MGN)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Có hai trường hợp khi lên cloud:
- **Bắt đầu mới** và dùng cloud trực tiếp → không cần migration.
- Có **server và data center on-prem** muốn chuyển lên cloud → cần **lập kế hoạch migration**.

### AWS Application Discovery Service
Lập kế hoạch migration bằng **Application Discovery Service**: **quét server**, thu thập **dữ liệu sử dụng server** và **dependency mapping** – quan trọng để hiểu **migrate thế nào** và **migrate cái gì trước**.

Hai cách discovery:
- **Agentless Discovery** (dùng **Connector**): thông tin về **máy ảo**, **cấu hình**, **lịch sử hiệu năng** như **CPU, memory, disk**.
- **Agent-based Discovery** (**Application Discovery Agent**): nhiều cập nhật và thông tin hơn **từ bên trong VM**: cấu hình hệ thống, hiệu năng, **tiến trình đang chạy**, chi tiết **mọi kết nối mạng giữa các hệ thống** → tốt cho **dependency mapping**.

Toàn bộ kết quả xem được trong **AWS Migration Hub**. Application Discovery Service giúp vẽ ra **cần chuyển gì** và **chúng kết nối với nhau thế nào**.

### AWS Application Migration Service (MGN)
Rồi cần thực sự chuyển. Cách **đơn giản nhất** từ on-prem lên AWS là **AWS Application Migration Service – MGN**. Trước đây là **CloudEndure Migration**, giờ đã được thay thế.
- MGN làm **rehosting**, còn gọi là **lift-and-shift**: chuyển server **vật lý, ảo, hoặc trên cloud khác** để **chạy native trên AWS**.

**Cách hoạt động:**
- Data center có OS, ứng dụng, database chạy trên đĩa.
- Chạy MGN; **replication agent** cài ở data center thực hiện **replication liên tục** các đĩa vào **EC2 và EBS chi phí thấp** (staging).
- Ngày sẵn sàng **cutover**: chuyển từ **staging sang production**, với **EC2 lớn hơn** đúng kích thước mong muốn và **EBS** đúng hiệu năng cần.
- Replicate dữ liệu, rồi tới lúc thì **cutover** – cách **đơn giản nhất** từ trước tới nay.

Hỗ trợ **nhiều nền tảng, hệ điều hành, database**; **downtime tối thiểu**; **giảm chi phí** vì không cần thuê kỹ sư phức tạp – dịch vụ làm tự động.

---

## 2. Phân tích & tóm tắt kiến thức

### Discovery: agentless vs agent

| | **Agentless (Connector)** | **Agent-based** |
|---|---|---|
| Cài | Appliance trên VMware vCenter | Agent trong từng server |
| Dữ liệu | Cấu hình VM, **CPU/RAM/disk** history | + **Tiến trình**, **kết nối mạng** → **dependency** |
| Xem ở | **Migration Hub** | **Migration Hub** |

### Luồng MGN
```text
Source servers (agent) ══ replication liên tục ══► Staging (EC2 nhỏ + EBS rẻ)
                                                    │ Test launch
                                                    ▼ Cutover
                                          EC2 production (size đúng) + EBS
```

### 💡 Mẹo thi SAA
- **"Thu thập thông tin server on-prem, dependency để lập kế hoạch"** → **Application Discovery Service** (agent nếu cần process/network).
- **"Lift-and-shift server lên AWS, downtime tối thiểu"** → **MGN**.
- **"Theo dõi tiến độ migration"** → **Migration Hub**.

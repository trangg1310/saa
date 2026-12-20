# Bài 197 – Amazon MQ

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về **Amazon MQ**.

Ta đã biết **SQS** và **SNS** – chúng là dịch vụ **cloud-native** vì dùng **giao thức độc quyền** của AWS, có bộ API riêng.

Nhưng nếu bạn đang chạy **ứng dụng truyền thống on-premises**, có thể bạn dùng các **giao thức mở** như **MQTT, AMQP, STOMP, OpenWire, WSS**. Khi **di chuyển (migrate)** ứng dụng lên cloud, có thể bạn **không muốn thiết kế lại** ứng dụng để dùng giao thức/API của SQS và SNS, mà muốn tiếp tục dùng giao thức quen thuộc như MQTT, AMQP…

Khi đó dùng **Amazon MQ**. Rất đơn giản: Amazon MQ là **dịch vụ message broker được quản lý (managed)** cho hai công nghệ **RabbitMQ** và **ActiveMQ**. RabbitMQ và ActiveMQ là các công nghệ (ví dụ chạy on-premises) cung cấp các giao thức mở vừa nêu. Nhờ Amazon MQ, ta có phiên bản managed của các broker này trên cloud.

Từ đó có thể hiểu các hệ quả:
- Amazon MQ **không scale bằng** SQS hay SNS (vốn gần như scale vô hạn).
- Vì Amazon MQ **chạy trên server**, có thể gặp **sự cố server**. Có thể chạy **Multi-AZ với failover** để **high availability**.
- Amazon MQ có cả **tính năng queue** (giống SQS) và **tính năng topic** (giống SNS) trong **một broker duy nhất**.

### High availability hoạt động thế nào
Ví dụ region **us-east-1** với hai AZ **us-east-1a** và **us-east-1b**. Một AZ **active**, AZ kia **standby**. Có một Amazon MQ broker ở mỗi AZ: một active, một standby.

Để failover hoạt động, cần dùng **Amazon EFS** làm **backend storage**. EFS là **network file system** mount được trên nhiều AZ. Khi failover xảy ra, broker standby cũng được mount vào EFS, nên có **cùng dữ liệu** với broker active ban đầu → failover diễn ra đúng. Client nói chuyện với Amazon MQ broker, khi có failover thì dữ liệu vẫn an toàn nhờ EFS.

Đó là tất cả những gì cần nhớ cho kỳ thi.

---

## 2. Phân tích & tóm tắt kiến thức

### SQS/SNS vs Amazon MQ

| | **SQS / SNS** | **Amazon MQ** |
|---|---|---|
| Kiểu | Cloud-native, API độc quyền AWS | Managed **RabbitMQ / ActiveMQ** |
| Giao thức | API AWS (HTTPS) | **MQTT, AMQP, STOMP, OpenWire, WSS** |
| Scale | Gần như **vô hạn**, serverless | **Giới hạn**, chạy trên server (broker instance) |
| HA | Có sẵn | **Multi-AZ active/standby** + **EFS** (ActiveMQ) |
| Queue + Topic | Hai dịch vụ riêng | **Cả hai trong một broker** |
| Use case | Ứng dụng mới trên cloud | **Migrate ứng dụng on-prem** không muốn sửa code |

### Kiến trúc HA
```text
Region us-east-1
 ├── AZ us-east-1a: MQ Broker (ACTIVE)  ─┐
 │                                       ├── Amazon EFS (shared storage)
 └── AZ us-east-1b: MQ Broker (STANDBY) ─┘
Client ──► Active broker  ── failover ──► Standby (cùng dữ liệu nhờ EFS)
```
> 📝 Ghi chú: Mô hình active/standby dùng EFS này là của **Amazon MQ for ActiveMQ**. **Amazon MQ for RabbitMQ** dùng mô hình **cluster 3 node** trải qua nhiều AZ thay vì EFS.

### 💡 Mẹo thi SAA
- Thấy **"migrate ứng dụng on-premises dùng MQTT / AMQP / STOMP / OpenWire"**, **"không muốn sửa code"**, **"RabbitMQ / ActiveMQ"** → **Amazon MQ**.
- Ứng dụng mới, cần scale vô hạn → **SQS / SNS**, không phải Amazon MQ.
- HA của Amazon MQ = **Multi-AZ + EFS** làm storage chung.

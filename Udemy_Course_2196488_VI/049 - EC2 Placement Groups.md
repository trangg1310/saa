# Bài 049 – EC2 Placement Groups

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Placement groups** là tính năng nâng cao hơn, dùng khi muốn **kiểm soát cách EC2 instance được đặt** trong hạ tầng AWS. Ta không tương tác trực tiếp với phần cứng AWS, nhưng cho AWS biết ta muốn các instance được đặt **như thế nào so với nhau**.

Có **3 chiến lược**:
- **Cluster**: instance được gom lại trên phần cứng **độ trễ thấp** trong **một AZ duy nhất** → **hiệu năng cao nhưng rủi ro cao**.
- **Spread**: instance được **trải ra trên các phần cứng khác nhau**, giới hạn **tối đa 7 instance mỗi AZ mỗi placement group** → dùng cho **ứng dụng quan trọng (critical)**.
- **Partition**: loại mới, rất hữu ích. Giống spread nhưng instance được trải qua nhiều **partition**, mỗi partition dựa trên **các bộ rack phần cứng khác nhau** trong AZ. Instance trong cùng partition không tách biệt lỗi với nhau, nhưng **partition này tách biệt lỗi với partition khác**. Có thể mở rộng tới **hàng trăm instance mỗi group** → chạy **Hadoop, Cassandra, Kafka**.

### Cluster Placement Group
- Mọi EC2 instance ở **cùng một AZ** (thậm chí cùng rack).
- Mạng tuyệt vời: khoảng **10 Gbps** băng thông giữa các instance (khi bật **enhanced networking**) → **độ trễ thấp, thông lượng cao**, hiệu năng tốt cho tác vụ tính toán.
- **Nhược điểm**: nếu **AZ (hoặc rack) gặp sự cố, mọi instance cùng hỏng một lúc**. Nhưng thường chấp nhận được với use case này.
- **Use case**: job **Big Data cần hoàn thành rất nhanh**, ứng dụng cần **độ trễ cực thấp và thông lượng mạng cao** giữa các instance.

### Spread Placement Group
- Ngược hoàn toàn: **giảm thiểu rủi ro lỗi**. Mọi instance nằm trên **phần cứng khác nhau**. Ví dụ 3 AZ, 6 EC2, mỗi EC2 trên một phần cứng riêng.
- **Ưu điểm**: có thể **trải qua nhiều AZ**, **giảm rủi ro hỏng đồng thời** – phần cứng 1 hỏng thì phần cứng 2 gần như chắc không hỏng.
- **Nhược điểm**: giới hạn **7 instance mỗi AZ mỗi placement group** → ứng dụng có kích thước vừa phải.
- **Use case**: ứng dụng cần **tối đa tính sẵn sàng cao (HA)**, **ứng dụng quan trọng** mà lỗi của từng instance phải **cô lập** với nhau.

### Partition Placement Group
- Instance trải qua các partition trong **nhiều AZ**; tối đa **7 partition mỗi AZ**. Ví dụ partition 1 và 2 ở us-east-1a, partition 3 ở us-east-1b; mỗi partition có nhiều EC2 (vd. 4 instance mỗi partition).
- **Mỗi partition đại diện cho một rack** trên AWS → nhiều partition nghĩa là instance phân bố trên nhiều rack, an toàn trước sự cố rack.
- Partition có thể trải qua **nhiều AZ trong cùng Region**.
- Có thể có **hàng trăm EC2 instance** – điểm khác so với spread.
- Instance trong một partition **không chung rack vật lý** với instance của partition khác → mỗi partition **cô lập lỗi**. Partition 2 sập thì partition 1 vẫn ổn.
- EC2 instance biết mình ở partition nào qua **metadata service**.
- **Use case**: ứng dụng **partition-aware** (tự phân bố dữ liệu và server theo partition) – Big Data như **HDFS, HBase, Cassandra, Apache Kafka**.

---

## 2. Phân tích & tóm tắt kiến thức

| | **Cluster** | **Spread** | **Partition** |
|---|---|---|---|
| Phạm vi | **1 AZ** | Nhiều AZ | Nhiều AZ (cùng Region) |
| Mục tiêu | **Hiệu năng mạng** (low latency, ~10 Gbps) | **Cô lập lỗi từng instance** | **Cô lập lỗi theo rack/partition** |
| Giới hạn | — | **7 instance / AZ / group** | **7 partition / AZ**, hàng trăm instance |
| Rủi ro | Cao (AZ/rack hỏng → hỏng hết) | Thấp nhất | Thấp (theo partition) |
| Use case | HPC, Big Data job nhanh, độ trễ cực thấp | Ứng dụng critical, HA | **HDFS, HBase, Cassandra, Kafka** |

### Mẹo thi SAA
- "Low latency, high throughput, 10 Gbps giữa instances" → **Cluster**.
- "Critical, tối đa HA, mỗi instance trên phần cứng riêng, số lượng nhỏ" → **Spread**.
- "Hadoop/Cassandra/Kafka, hàng trăm instance, partition-aware" → **Partition**.
- Nhớ con số **7** cho cả Spread (instance/AZ) và Partition (partition/AZ).

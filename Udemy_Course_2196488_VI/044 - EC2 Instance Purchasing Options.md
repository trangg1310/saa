# Bài 044 – Các phương thức mua EC2 Instance

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Đến giờ ta dùng **On-Demand** instance: chạy theo nhu cầu, phù hợp workload **ngắn hạn**, giá **dễ dự đoán**, **tính tiền theo giây**. Nhưng với các loại workload khác, bạn có thể tối ưu chiết khấu bằng cách khai báo với AWS:

- **Reserved Instances (RI)**: kỳ hạn **1 hoặc 3 năm**, cho workload **dài hạn** (vd. chạy database lâu dài). Nếu muốn linh hoạt đổi loại instance theo thời gian → **Convertible Reserved Instances**.
- **Savings Plans**: 1 hoặc 3 năm, hiện đại hơn – thay vì cam kết một loại instance, bạn **cam kết một mức sử dụng tính bằng đô-la**; cho workload dài hạn.
- **Spot Instances**: cho workload **rất ngắn**, **rất rẻ**, nhưng **có thể bị thu hồi bất cứ lúc nào** → kém tin cậy.
- **Dedicated Hosts**: đặt **cả một máy chủ vật lý**, kiểm soát vị trí đặt instance.
- **Dedicated Instances**: **không khách hàng nào khác** dùng chung phần cứng với bạn.
- **Capacity Reservations**: **đặt trước dung lượng** ở một AZ cụ thể trong bất kỳ khoảng thời gian nào.

### On-Demand
- Trả theo mức dùng: **Linux/Windows tính theo giây sau phút đầu tiên**; hệ điều hành khác tính **theo giờ**.
- **Giá cao nhất**, nhưng **không trả trước**, **không cam kết dài hạn**.
- Khuyến nghị cho workload **ngắn hạn, không gián đoạn**, khi **không dự đoán được** hành vi ứng dụng.

### Reserved Instances
(Các con số có thể thay đổi theo thời gian.)
- Giảm tới **72%** so với On-Demand.
- Đặt trước các **thuộc tính cụ thể**: instance type, Region, tenancy, OS.
- **Kỳ hạn**: 1 năm hoặc 3 năm (3 năm giảm nhiều hơn).
- **Thanh toán**: No Upfront, Partial Upfront, All Upfront (All Upfront giảm nhiều nhất).
- **Phạm vi (scope)**: **Regional** hoặc **Zonal** (đặt trước dung lượng ở một AZ cụ thể).
- Dùng cho ứng dụng **sử dụng ổn định (steady-state)**, ví dụ **database**.
- Có thể **mua/bán RI trên Marketplace** nếu không cần nữa.
- **Convertible RI**: cho phép đổi instance type, family, OS, scope, tenancy → linh hoạt hơn nên giảm ít hơn, tới **66%**.

### EC2 Savings Plans
- Giảm theo mức dùng dài hạn, tới **72%** (giống RI).
- Cam kết một **mức chi tiêu**, ví dụ "**$10/giờ trong 1 hoặc 3 năm**".
- Phần dùng **vượt** Savings Plan tính theo **giá On-Demand**.
- **Bị khóa** vào **instance family + Region** (vd. M5 ở us-east-1).
- **Linh hoạt** về: **kích thước** instance (m5.xlarge, m5.2xlarge…), **OS** (Linux/Windows), **tenancy** (Host, Dedicated, Default).

### Spot Instances
- Chiết khấu **mạnh nhất**: tới **90%** so với On-Demand.
- Có thể **mất instance bất cứ lúc nào** nếu giá spot vượt **max price** bạn đặt.
- Instance **tiết kiệm nhất** trên AWS.
- Phù hợp workload **chịu được lỗi (resilient to failure)**: batch jobs, phân tích dữ liệu, xử lý ảnh, workload phân tán, workload có thời gian bắt đầu/kết thúc linh hoạt.
- **Không phù hợp** cho job quan trọng hoặc **database** – đề thi sẽ hỏi điều này.

### Dedicated Hosts
- Một **máy chủ vật lý thật** với toàn bộ dung lượng EC2 dành riêng cho bạn.
- Dùng khi có yêu cầu **tuân thủ (compliance)** hoặc cần dùng **license phần mềm gắn với máy chủ** sẵn có, tính theo **per-socket, per-core, per-VM** (**BYOL – Bring Your Own License**).
- Mua kiểu On-Demand (tính theo giây) hoặc Reserved 1/3 năm.
- **Đắt nhất** trên AWS vì đặt cả máy chủ vật lý.

### Dedicated Instances
- Instance chạy trên **phần cứng dành riêng cho bạn**, nhưng có thể **chia sẻ phần cứng với các instance khác trong cùng tài khoản**, và **không kiểm soát vị trí đặt instance**.
- Khác biệt: Dedicated Instance = instance của bạn trên phần cứng riêng; Dedicated Host = bạn **truy cập chính máy chủ vật lý**, thấy được phần cứng cấp thấp. Đề thi thường không đánh đố giữa hai loại này.

### Capacity Reservations
- Đặt trước **On-Demand instance ở một AZ cụ thể** trong **bất kỳ thời gian nào**, dùng khi cần.
- **Không cam kết thời gian** – tạo hoặc hủy bất cứ lúc nào.
- **Không có chiết khấu** – mục đích duy nhất là giữ chỗ. Muốn giảm giá thì kết hợp với **Regional RI** hoặc **Savings Plans**.
- **Bị tính giá On-Demand dù có chạy instance hay không**.
- Phù hợp workload **ngắn hạn, không gián đoạn, cần ở một AZ cụ thể**.

### Ví von bằng khu nghỉ dưỡng (resort)
| Phương thức | Ví von |
|---|---|
| **On-Demand** | Đến lúc nào tùy thích, trả **giá đầy đủ** |
| **Reserved** | Lên kế hoạch trước, ở lâu 1–3 năm → được giảm giá tốt |
| **Savings Plans** | Cam kết chi một khoản cố định (vd. $300/tháng trong 12 tháng), được đổi loại phòng (king, suite, view biển…) |
| **Spot** | Khách sạn giảm giá giờ chót cho phòng trống, khách đấu giá; nhưng **có thể bị đuổi ra** bất cứ lúc nào nếu ai trả cao hơn |
| **Dedicated Host** | Thuê **nguyên tòa nhà** resort |
| **Capacity Reservation** | Đặt giữ phòng, chưa chắc sẽ ở, nhưng muốn ở là có; **vẫn trả đủ tiền** dù không ở |

### Ví dụ so sánh giá (m4.large, us-east-1, tại một thời điểm)
| Loại | Giá/giờ |
|---|---|
| On-Demand | $0.10 |
| Spot | giảm tới ~61% (trong ví dụ) |
| Reserved 1 năm / 3 năm (No/All upfront) | giảm khoảng 33%–62% |
| EC2 Savings Plan | tương đương RI |
| Reserved Convertible | thấp hơn RI chuẩn một chút |
| Dedicated Host | giá On-Demand |
| Dedicated Host Reservation | giảm tới 70% |
| Capacity Reservations | giá On-Demand |

Đề thi sẽ yêu cầu chọn loại instance phù hợp với workload.

---

## 2. Phân tích & bảng chọn nhanh cho kỳ thi

| Tình huống trong đề | Chọn |
|---|---|
| Ngắn hạn, không gián đoạn, không dự đoán được | **On-Demand** |
| Chạy ổn định lâu dài (database), biết rõ instance type | **Reserved Instance** (Standard) |
| Lâu dài nhưng muốn đổi family/OS | **Convertible RI** |
| Cam kết chi tiêu $/giờ, linh hoạt size/OS | **Savings Plans** |
| Batch, phân tích dữ liệu, chịu được gián đoạn, rẻ nhất | **Spot** |
| License BYOL theo socket/core, compliance, cần thấy phần cứng vật lý | **Dedicated Host** |
| Không muốn chia sẻ phần cứng với khách hàng khác | **Dedicated Instance** |
| Cần chắc chắn có dung lượng ở 1 AZ, không cam kết dài | **Capacity Reservation** |

### Con số cần nhớ
- Spot: tới **90%** · RI/Savings Plans: tới **72%** · Convertible RI: tới **66%**.
- On-Demand Linux/Windows: tính **theo giây (tối thiểu 60 giây)**.
- ⚠️ Spot **không dùng cho database / workload quan trọng**.

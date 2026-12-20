# Bài 062 – EC2 Instance Store

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Ta đã thấy cách gắn ổ đĩa mạng (EBS) vào EC2, nhưng hiệu năng của chúng **có giới hạn** (dù thực ra khá tốt). Đôi khi bạn cần **hiệu năng cao hơn nữa** – đó là **ổ đĩa phần cứng gắn trực tiếp** vào EC2 instance.

EC2 instance là máy ảo nhưng chạy trên **máy chủ phần cứng thật**. Một số máy chủ có ổ đĩa **gắn vật lý trực tiếp**. Một số loại EC2 instance đặc biệt có thể dùng **EC2 Instance Store** – tên gọi của ổ cứng gắn vào máy chủ vật lý đó.

**Ưu điểm:**
- **Hiệu năng I/O tốt hơn**, **throughput** tốt → lựa chọn tuyệt vời khi cần **hiệu năng đĩa cực cao**.

**Nhược điểm:**
- Nếu **stop hoặc terminate** instance có Instance Store → **dữ liệu bị mất**. Vì thế gọi là **lưu trữ tạm thời (ephemeral storage)** – **không dùng** làm nơi lưu trữ bền vững lâu dài.

**Use case:** **buffer**, **cache**, **scratch data**, **nội dung tạm thời** – không dùng lưu lâu dài (lâu dài thì dùng **EBS**).

Ngoài ra, nếu **máy chủ vật lý bên dưới hỏng**, bạn có nguy cơ **mất dữ liệu** vì phần cứng gắn với instance cũng hỏng. Nếu dùng Instance Store, **bạn hoàn toàn chịu trách nhiệm backup và replicate** dữ liệu theo nhu cầu.

**Ví dụ minh họa hiệu năng (không cần nhớ):** instance **i3** có Instance Store, **Random Read IOPS** có thể đạt **3,3 triệu** và **Write IOPS 1,4 triệu** với loại mạnh nhất. So với EBS **gp2** tối đa khoảng **32.000 IOPS** (thực tế gp2 tối đa 16.000) → cao hơn rất nhiều.

**Góc độ thi:** bất cứ khi nào thấy **volume phần cứng gắn trực tiếp, hiệu năng rất cao** cho EC2 → nghĩ ngay tới **EC2 Instance Store**.

---

## 2. Phân tích & tóm tắt kiến thức

| | **EC2 Instance Store** | **EBS** |
|---|---|---|
| Vị trí | Ổ **vật lý** trên host | Ổ **mạng** |
| Hiệu năng | **Rất cao** (hàng triệu IOPS) | Cao (tới 256k IOPS với io2 BE) |
| Bền vững | **Ephemeral** – mất khi stop/terminate/host hỏng | **Bền vững**, độc lập với instance |
| Backup | **Bạn tự chịu trách nhiệm** | Snapshot |
| Kích thước | Cố định theo instance type | Tùy chọn, tăng được |
| Use case | Buffer, cache, scratch, dữ liệu tạm | Root volume, database, dữ liệu lâu dài |

### Mẹo thi SAA
- "Very high IOPS, low latency, dữ liệu tạm / có thể mất" → **Instance Store**.
- "Dữ liệu phải giữ khi stop instance" → **không** dùng Instance Store.
- Lưu ý: **reboot** thì dữ liệu Instance Store **vẫn còn**; **stop/hibernate/terminate** thì **mất**.

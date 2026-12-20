# Bài 079 – ELB: Cross-Zone Load Balancing

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Lấy một ví dụ rất mất cân bằng để minh họa: có **2 AZ**:
- AZ 1: một node load balancer với **2 EC2**.
- AZ 2: một node load balancer với **8 EC2**.

Các node LB là một phần của **cùng một load balancer**. Client truy cập load balancer.

### Có Cross-Zone Load Balancing
Mỗi node load balancer **phân phối đều** tới **mọi instance đã đăng ký ở mọi AZ**.
- Client gửi **50%** traffic tới node AZ 1, **50%** tới node AZ 2.
- Nhưng **mỗi node** chuyển traffic tới **cả 10 EC2**, bất kể AZ nào → vì thế gọi là **cross-zone**.
- Mỗi node gửi **10%** traffic nó nhận tới mỗi instance → mọi EC2 nhận **đều nhau**.

### Không có Cross-Zone Load Balancing
Request chỉ được phân phối **trong các instance của node ELB đó**.
- Client gửi 50% tới AZ 1, 50% tới AZ 2.
- Node AZ 1 chỉ gửi tới 2 EC2 trong AZ của nó → **mỗi EC2 nhận 25%** tổng traffic.
- Node AZ 2 chia cho 8 EC2 → **mỗi EC2 nhận 6,25%**.
- Traffic **gói gọn trong mỗi AZ**. Nếu số EC2 mỗi AZ không đều, một số EC2 sẽ **nhận nhiều traffic hơn** hẳn.

Không có đúng sai tuyệt đối – tùy use case.

### Mặc định theo từng loại LB
- **Application Load Balancer**: cross-zone **bật mặc định**; có thể **tắt ở cấp target group**. **Không tính phí** dữ liệu đi giữa các AZ (thông thường AWS tính phí khi dữ liệu đi từ AZ này sang AZ khác).
- **Network Load Balancer & Gateway Load Balancer**: **tắt mặc định**. Nếu bật → **phải trả phí** dữ liệu inter-AZ.
- **Classic Load Balancer**: **tắt mặc định**; nếu bật thì **không tính phí** inter-AZ.

### Demo
- **NLB** → **Attributes**: cross-zone **Off** → Edit → bật On; có cảnh báo **có thể phát sinh phí regional data**.
- **GWLB**: tương tự NLB – Off mặc định, bật lên sẽ có phí dữ liệu.
- **ALB** → Attributes: cross-zone **On**, và ở cấp load balancer **luôn bật**. Nhưng vào **target group → Attributes → Edit**: cross-zone có thể **Inherit** từ load balancer (bật mặc định), hoặc **Force On / Force Off** cho riêng target group đó.
- **CLB**: không demo vì là thế hệ cũ, sắp bị loại bỏ.

Nhớ xóa các load balancer nếu làm theo.

---

## 2. Tóm tắt kiến thức

### Ví dụ phân phối (AZ1: 2 EC2, AZ2: 8 EC2)
| | Có Cross-Zone | Không Cross-Zone |
|---|---|---|
| Mỗi EC2 ở AZ1 | **10%** | **25%** |
| Mỗi EC2 ở AZ2 | **10%** | **6,25%** |

### Mặc định & chi phí (rất hay ra thi)
| Load Balancer | Mặc định | Phí inter-AZ khi bật | Nơi cấu hình |
|---|---|---|---|
| **ALB** | **Bật** | **Không** | Tắt được ở **target group** |
| **NLB** | **Tắt** | **Có** | Load balancer attributes |
| **GWLB** | **Tắt** | **Có** | Load balancer attributes |
| **CLB** | Tắt | Không | — |

### Mẹo thi
- "Instance phân bố không đều giữa các AZ, muốn tải đều trên mọi instance" → **bật Cross-Zone**.
- "NLB bật cross-zone" → nhớ **phát sinh phí data transfer giữa AZ**.

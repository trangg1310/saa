# Bài 295 – KMS: Thực hành với CLI

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### AWS managed keys
Vào **KMS** → **AWS managed keys**: nếu đã dùng mã hóa KMS trong khóa học, các key xuất hiện ở đây. Ví dụ **`aws/ebs`** – AWS managed key thuộc dịch vụ EBS:
- **Key policy** phức tạp: cho phép các action, với điều kiện **caller account là của tôi** và **`kms:ViaService` là EC2** (dịch vụ bên trên EBS).
- Với key **`aws/sqs`**: điều kiện ViaService là **SQS** → chỉ SQS dùng được key.
- **Cryptographic configuration**: key **symmetric**, origin **KMS**, dùng để **encrypt/decrypt**.

Còn có **customer managed keys** và **custom key store** (dùng **CloudHSM** – ngoài phạm vi đề).

### Tạo customer managed key ($1/tháng – không muốn tốn tiền thì đừng làm)
- **Key type**: **Symmetric** (hoặc Asymmetric cho encrypt/decrypt hoặc sign/verify) → **Encrypt and decrypt**.
- **Advanced**: key origin **KMS** (KMS tạo key); **External** nếu import; **Custom key store** nếu dùng CloudHSM.
- **Regionality**: **Single-Region key** (phổ biến nhất) hoặc **Multi-Region key**.
- **Alias**: `tutorial`.
- **Key administrators**: không chọn → dùng **default key policy**. Muốn cụ thể ai quản trị key thì chọn ở đây.
- **Key users**: không chọn → ai có **IAM permission** phù hợp đều dùng được. Muốn chặt hơn: chỉ user cụ thể (tạo **custom key policy**). Có mục **Other AWS accounts** để cho account khác dùng key – ví dụ **chia sẻ snapshot EBS mã hóa**.
- Review: key policy **default** – chỉ để **bật IAM user permission**.

### Cấu hình key đã tạo
- **Key policy**: xem dạng JSON hoặc **default view** (admin, cho phép xóa key, key users, account khác).
- **Key rotation**: bật **automatic rotation**, chu kỳ từ **90 đến 2.560 ngày** (mặc định 1 năm); xem **ngày rotation tiếp theo**; **rotate on-demand** bằng một nút; mọi lần rotation hiện ở **key rotation history**. (Các tùy chọn này có vì key do KMS tạo.)
- **Alias**: `tutorial` → dùng **alias ARN** cho gọn.
- **Key actions**: **disable** hoặc **schedule key deletion**.

### Mã hóa / giải mã bằng CLI
1. Tạo file **ExampleSecretFile.txt** chứa `SuperSecretPassword`.
2. **`aws kms encrypt`**: `--key-id alias/tutorial` (dùng alias, key ID hay ARN đều được), `--plaintext fileb://ExampleSecretFile.txt`, query **CiphertextBlob**, output text, `--region eu-west-2` → file **ExampleSecretFileEncrypted.base64**.
3. **Base64 decode** (lệnh khác nhau cho Linux/Mac và Windows) → file nhị phân **ExampleSecretFileEncrypted** – mở bằng editor không đọc được. Đây là loại file bí mật có thể chia sẻ.
4. **`aws kms decrypt`**: truyền `--ciphertext-blob fileb://ExampleSecretFileEncrypted`, query **Plaintext**, ghi ra file base64. **KMS tự biết dùng key nào** vì thông tin key nằm trong blob mã hóa.
5. **Base64 decode** → **ExampleSecretFileDecrypted.txt** → thấy lại `SuperSecretPassword`.

Đây là lệnh cấp thấp; **SDK** sẽ trừu tượng hóa phần nào.

---

## 2. Phân tích & tóm tắt kiến thức

### Lệnh CLI
```bash
# Encrypt
aws kms encrypt --key-id alias/tutorial \
  --plaintext fileb://ExampleSecretFile.txt \
  --output text --query CiphertextBlob --region eu-west-2 > ExampleSecretFileEncrypted.base64
base64 --decode ExampleSecretFileEncrypted.base64 > ExampleSecretFileEncrypted

# Decrypt (không cần --key-id cho symmetric: key nằm trong ciphertext)
aws kms decrypt --ciphertext-blob fileb://ExampleSecretFileEncrypted \
  --output text --query Plaintext --region eu-west-2 > ExampleFileDecrypted.base64
base64 --decode ExampleFileDecrypted.base64 > ExampleFileDecrypted.txt
```

### Tùy chọn khi tạo key

| Mục | Lựa chọn |
|---|---|
| Key type | **Symmetric** / Asymmetric |
| Usage | Encrypt/decrypt, Sign/verify, (Generate/verify MAC) |
| Origin | **KMS** / External (import) / Custom key store (CloudHSM) |
| Regionality | **Single-Region** / **Multi-Region** |
| Policy | Default (dựa IAM) / Custom (admins, users, **other accounts**) |
| Rotation | Auto **90–2.560 ngày** + on-demand |

### 💡 Mẹo thi SAA
- AWS managed key có điều kiện **`kms:ViaService`** → chỉ dịch vụ tương ứng dùng được.
- Giới hạn **4 KB** dữ liệu cho `kms:Encrypt` trực tiếp → dữ liệu lớn dùng **envelope encryption** (`GenerateDataKey`).

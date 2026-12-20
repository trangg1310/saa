# Bài 254 – Tổng quan Amazon Polly

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Polly ngược lại với Transcribe**: **chuyển văn bản thành giọng nói (text-to-speech)** bằng deep learning → tạo **ứng dụng biết nói**. Ví dụ nhập "Hello, my name is Stephane and this is a demo of Amazon Polly", Polly sinh ra audio đọc câu đó. (Tôi nghĩ mình nói hay hơn, nhưng đây là demo tốt.)

### Hai tính năng cần biết
**1. Lexicon – Pronunciation lexicons (từ điển phát âm):** tùy biến cách **phát âm từ**.
- Ví dụ từ cách điệu "St3ph4ne" (E thay bằng 3, A thay bằng 4) – Polly có thể đọc "S-T-3-P-H-4-N-E", trong khi phải đọc là "Stephane" → tạo lexicon.
- Hoặc **viết tắt**: thấy "AWS" thì đọc đầy đủ "**Amazon Web Services**" thay vì "A-W-S".
- **Upload lexicon** và dùng trong thao tác **SynthesizeSpeech**.

**2. SSML – Speech Synthesis Markup Language:** tùy biến sâu hơn cách tạo giọng nói:
- **Nhấn mạnh** từ hay cụm từ;
- **Phát âm theo phiên âm (phonetic)**;
- Thêm **tiếng thở**, **nói thì thầm (whisper)**;
- Dùng giọng **Newscaster** (phát thanh viên).
Thay vì sinh giọng từ văn bản thường, bạn có thể thêm thẻ whisper và nó sẽ bắt đầu thì thầm…

Nhớ: **phát âm từ cách điệu hay viết tắt** → **Pronunciation lexicons**; **tùy biến cách nói** (thì thầm, phiên âm…) → **SSML**.

### Demo
- Vào Polly, chọn engine **Neural** – giọng tự nhiên, giống người nhất – chọn giọng đọc. Nhập "Hey, my name is Stephane and I love AWS" → nghe.
- Dùng **SSML**: thêm `<break time="3s"/>` → câu "Hi, my name is Joanna", **dừng 3 giây**, rồi đọc tiếp. Thêm break 1 giây trước "I love AWS".
- Muốn đọc "AWS" thành "Amazon Web Services": vào **Additional settings → Customize pronunciation → Apply lexicon / Upload lexicon**: tạo file lexicon, upload, và mỗi khi gặp "AWS" Polly sẽ đọc "Amazon Web Services".

---

## 2. Phân tích & tóm tắt kiến thức

| Tính năng | Dùng để | Ví dụ |
|---|---|---|
| **Pronunciation Lexicons** | Phát âm **từ cách điệu, viết tắt** | "AWS" → "Amazon Web Services"; "St3ph4ne" → "Stephane" |
| **SSML** | Tùy biến **cách nói** | `<break>`, `<emphasis>`, `<phoneme>`, whisper, newscaster |

### Ví dụ SSML
```xml
<speak>
  Hi, my name is Joanna. <break time="3s"/>
  <amazon:effect name="whispered">I love AWS.</amazon:effect>
</speak>
```

### 💡 Mẹo thi SAA
- **"Text → speech / ứng dụng biết nói"** → **Polly**.
- **Đọc đúng viết tắt/tên riêng** → **Lexicon**; **thì thầm, nhấn mạnh, ngắt nghỉ** → **SSML**.

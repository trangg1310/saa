import os
import re
import sys
import json
import urllib.request
import urllib.error

# Set default encoding to UTF-8
if sys.platform.startswith('win'):
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

class UdemyTranscriptDownloader:
    def __init__(self, token, course_id, domain="www.udemy.com"):
        self.token = token.strip().replace("Bearer ", "")
        self.course_id = course_id.strip()
        
        # Clean domain
        domain = domain.strip().replace("https://", "").replace("http://", "").split("/")[0]
        if not domain:
            domain = "www.udemy.com"
        self.domain = domain
        
        # Set headers with BOTH Bearer token and Cookie for maximum compatibility (essential for Udemy Business)
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Cookie": f"access_token={self.token}",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "application/json, text/plain, */*",
            "Origin": f"https://{self.domain}",
            "Referer": f"https://{self.domain}/"
        }
        self.base_api_url = f"https://{self.domain}/api-2.0"

    def clean_filename(self, filename):
        return re.sub(r'[\\/*?:"<>|]', "", filename).strip()

    def make_request(self, url, silent=False):
        req = urllib.request.Request(url, headers=self.headers)
        try:
            with urllib.request.urlopen(req) as response:
                return response.read().decode('utf-8')
        except urllib.error.HTTPError as e:
            if not silent:
                print(f"[!] Lỗi HTTP {e.code}: {e.reason} khi tải {url}")
            return None
        except Exception as e:
            if not silent:
                print(f"[!] Lỗi kết nối hoặc hệ thống: {e}")
            return None

    def get_curriculum(self):
        print(f"[*] Đang tải danh sách bài học (curriculum) từ {self.domain}...")
        url = f"{self.base_api_url}/courses/{self.course_id}/cached-subscriber-curriculum-items/?page_size=1000&fields[lecture]=title,asset,object_index"
        response_text = self.make_request(url)
        if not response_text:
            return None
        try:
            data = json.loads(response_text)
            return data.get("results", [])
        except Exception as e:
            print(f"[!] Lỗi phân giải JSON curriculum: {e}")
            return None

    def get_captions_via_asset(self, asset_id):
        # Cách 1: Lấy caption trực tiếp từ Asset ID của bài học (Rất chuẩn xác và ít bị 404)
        url = f"{self.base_api_url}/assets/{asset_id}/?fields[asset]=captions"
        response_text = self.make_request(url, silent=True)
        if not response_text:
            return []
        try:
            data = json.loads(response_text)
            return data.get("captions", [])
        except Exception as e:
            pass
        return []

    def get_captions_via_lecture(self, lecture_id):
        # Cách 2 (Dự phòng): Lấy caption thông qua API bài học người dùng đăng ký
        url = f"{self.base_api_url}/users/me/subscribed-courses/{self.course_id}/lectures/{lecture_id}/captions/"
        response_text = self.make_request(url, silent=True)
        if not response_text:
            return []
        try:
            data = json.loads(response_text)
            return data.get("results", [])
        except Exception as e:
            pass
        return []

    def clean_vtt(self, vtt_content):
        # Loại bỏ các tag định dạng VTT và gộp văn bản thành transcript sạch
        lines = vtt_content.splitlines()
        clean_lines = []
        for line in lines:
            line = line.strip()
            # Bỏ qua dòng tiêu đề VTT, mốc thời gian và ID dòng
            if not line or line.startswith("WEBVTT") or line.startswith("NOTE") or "-->" in line or line.isdigit():
                continue
            # Loại bỏ các thẻ HTML đơn giản (như <b>, <i>, <c>)
            clean_line = re.sub(r'<[^>]+>', '', line)
            # Tránh trùng lặp nội dung liền kề nếu VTT ghi lặp
            if not clean_lines or clean_lines[-1] != clean_line:
                clean_lines.append(clean_line)
        return " ".join(clean_lines)

    def download_transcript(self, caption_url, output_path):
        try:
            req = urllib.request.Request(caption_url, headers={"User-Agent": self.headers["User-Agent"]})
            with urllib.request.urlopen(req) as response:
                vtt_content = response.read().decode('utf-8')
            
            # Lưu VTT gốc
            with open(output_path + ".vtt", "w", encoding="utf-8") as f:
                f.write(vtt_content)
                
            # Tạo transcript văn bản thuần túy (TXT)
            plain_text = self.clean_vtt(vtt_content)
            with open(output_path + ".txt", "w", encoding="utf-8") as f:
                f.write(plain_text)
            
            return True
        except Exception as e:
            print(f"[!] Lỗi khi tải phụ đề: {e}")
            return False

    def start(self):
        curriculum = self.get_curriculum()
        if not curriculum:
            print("[!] Không thể tiếp tục do không lấy được thông tin khóa học.")
            return

        # Tạo thư mục lưu kết quả
        output_dir = f"Udemy_Course_{self.course_id}"
        os.makedirs(output_dir, exist_ok=True)
        print(f"[*] Thư mục lưu transcript: {os.path.abspath(output_dir)}")

        lecture_count = 0
        transcript_count = 0

        # Lọc ra danh sách các bài học (lecture)
        for item in curriculum:
            if item.get("_class") == "lecture":
                lecture_count += 1
                lecture_id = item.get("id")
                lecture_title = item.get("title", f"Lecture_{lecture_id}")
                object_index = item.get("object_index", lecture_count)
                
                safe_title = self.clean_filename(f"{object_index:03d} - {lecture_title}")
                print(f"\n[*] Đang kiểm tra: {safe_title} (Lecture ID: {lecture_id})")

                captions = []
                
                # Cách 1: Sử dụng Asset ID từ curriculum (Ưu tiên vì cực kỳ chuẩn xác)
                asset_info = item.get("asset")
                if isinstance(asset_info, dict):
                    asset_id = asset_info.get("id")
                    if asset_id:
                        captions = self.get_captions_via_asset(asset_id)
                
                # Cách 2: Dự phòng nếu Cách 1 không có captions
                if not captions:
                    captions = self.get_captions_via_lecture(lecture_id)

                if not captions:
                    print("    -> Không tìm thấy phụ đề cho bài học này.")
                    continue

                # Ưu tiên tiếng Anh (en), nếu không có thì lấy ngôn ngữ đầu tiên tìm thấy
                caption_to_download = None
                for cap in captions:
                    locale = cap.get("locale_id", "")
                    lang = cap.get("language", "")
                    if locale == "en_US" or lang == "en" or "en" in locale.lower():
                        caption_to_download = cap
                        break
                if not caption_to_download and captions:
                    caption_to_download = captions[0]

                if caption_to_download:
                    cap_url = caption_to_download.get("url")
                    lang = caption_to_download.get("language", "unknown")
                    print(f"    -> Tìm thấy phụ đề tiếng: {lang}. Đang tải...")
                    
                    output_file_path = os.path.join(output_dir, safe_title)
                    if self.download_transcript(cap_url, output_file_path):
                        print(f"    -> Đã lưu thành công: {safe_title}.txt và {safe_title}.vtt")
                        transcript_count += 1
                    else:
                        print(f"    -> Lỗi khi tải hoặc lưu file.")
                else:
                    print("    -> Không tìm thấy link phụ đề hợp lệ.")

        print("\n" + "="*50)
        print(f"[+] Đã hoàn thành!")
        print(f"[-] Tổng số bài học: {lecture_count}")
        print(f"[-] Số transcript đã tải thành công: {transcript_count}")
        print(f"[-] Thư mục lưu trữ: {os.path.abspath(output_dir)}")
        print("="*50)

if __name__ == "__main__":
    print("=== UDEMY TRANSCRIPT DOWNLOADER ===")
    token = input("Nhập Access Token (Bearer token): ").strip()
    course_id = input("Nhập Course ID: ").strip()
    domain = input("Nhập Domain Udemy (bỏ trống nếu là www.udemy.com, ví dụ: congty.udemy.com): ").strip()
    
    if not token or not course_id:
        print("[!] Token hoặc Course ID không được để trống!")
        sys.exit(1)
        
    if not domain:
        domain = "www.udemy.com"
        
    downloader = UdemyTranscriptDownloader(token, course_id, domain)
    downloader.start()

import random
from datetime import datetime
from config import UPLOAD_TIMES


def get_dynamic_title():
    titles = [
        "Only 1% Can Find The Hidden Object In 5 Seconds! 😱 #shorts #puzzle",
        "Impossible Find It Challenge! Level 99 🧠 #minivibe #shorts",
        "Are You Fast Enough? Find The Hidden Object! ⏱️ #shorts",
        "Pause If You Need To... Hidden Object Challenge 👀 #shorts",
    ]
    return random.choice(titles)


def get_upload_slots():
    return UPLOAD_TIMES


def upload_to_youtube(video_path):
    title = get_dynamic_title()
    description = "Can you find the hidden object before the time runs out? Did you find it? Let me know in the comments! 👇\n\n#shorts #puzzle #findit #minivibe"
    print("🚀 MINIVIBE Yükleme Protokolü Hazır")
    print(f"📁 Dosya: {video_path}")
    print(f"🏷️ Başlık: {title}")
    print(f"🕕 Önerilen global yayın slotları: {', '.join(get_upload_slots())}")
    print(f"📝 Açıklama: {description}")
    print(f"⏳ Hazırlanma zamanı: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    return {"video_path": video_path, "title": title, "description": description, "slots": get_upload_slots()}

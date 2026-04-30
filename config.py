import os

# Ana Dizin Yolları
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE_DIR = os.path.join(BASE_DIR, "workspace")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

# Asset Yolları
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
AUDIO_DIR = os.path.join(ASSETS_DIR, "audio")
OVERLAYS_DIR = os.path.join(ASSETS_DIR, "overlays")

# Shorts Ayarları - MiniVibe / DataSwipe için 15-25 sn tatlı nokta
PUZZLES_PER_VIDEO = 3
HOOK_DURATION = 5.0
ANSWER_DURATION = 1.5
FAST_INTRO_DURATION = 1.0
TICK_TOCK_MAX_DURATION = 3.8
DING_DURATION = 0.8

FPS = 30
RENDER_THREADS = 4

# Global yayın saatleri notu
UPLOAD_TIMES = ["18:00", "01:00"]

# Sürekli üretim modu
CONTINUOUS_INTERVAL_MINUTES = 20

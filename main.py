import argparse
import os
import time
from config import WORKSPACE_DIR, OUTPUT_DIR, PUZZLES_PER_VIDEO, CONTINUOUS_INTERVAL_MINUTES
from modules.image_gen import generate_images
from modules.puzzle_maker import create_puzzle_pairs
from modules.video_editor import render_shorts
from modules.uploader import upload_to_youtube


def clean_workspace():
    os.makedirs(WORKSPACE_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for file in os.listdir(WORKSPACE_DIR):
        file_path = os.path.join(WORKSPACE_DIR, file)
        if os.path.isfile(file_path):
            os.remove(file_path)


def produce_video(video_index=1, do_upload=False):
    print(f"\n--- 📦 Üretim Hattı: Video {video_index} Başladı ---")
    clean_workspace()
    print("[1/4] Çalışma alanı temizlendi.")
    print(f"[2/4] Stable Diffusion {PUZZLES_PER_VIDEO} görsel üretiyor...")
    base_images = generate_images(count=PUZZLES_PER_VIDEO)
    puzzle_data = create_puzzle_pairs(base_images)
    print("[3/4] Gizli objeler yerleştirildi ve cevaplar hazırlandı.")
    final_video_path = render_shorts(puzzle_data, video_index=video_index)
    print(f"✅ Video {video_index} kaydedildi: {final_video_path}")
    if do_upload:
        upload_to_youtube(final_video_path)
    return final_video_path


def main():
    parser = argparse.ArgumentParser(description="MiniVibe / DataSwipe otomatik Shorts üretim sistemi")
    parser.add_argument("--count", type=int, default=None, help="Kaç adet stok video üretilecek?")
    parser.add_argument("--continuous", action="store_true", help="Sürekli üretim modunu açar")
    parser.add_argument("--interval", type=int, default=CONTINUOUS_INTERVAL_MINUTES, help="Sürekli modda kaç dakikada bir video üretilecek?")
    parser.add_argument("--upload", action="store_true", help="Render sonrası uploader stub'ını çalıştırır")
    args = parser.parse_args()

    print("🚀 MiniVibe / DataSwipe Shorts Fabrikası Başlatılıyor...")
    print("⏱️ Kural aktif: videolar 15-25 saniye aralığında tutulur.")

    if args.continuous:
        video_index = 1
        while True:
            try:
                produce_video(video_index=video_index, do_upload=args.upload)
                video_index += 1
            except KeyboardInterrupt:
                print("\n🛑 Sürekli üretim kullanıcı tarafından durduruldu.")
                break
            except Exception as exc:
                print(f"❌ Üretim hatası: {exc}")
            print(f"⏳ Sonraki üretim {args.interval} dakika sonra...")
            time.sleep(args.interval * 60)
    else:
        if args.count is None:
            v_sayisi_input = input("Kaç adet stok video üretilsin? (Örn: 5): ")
            video_count = int(v_sayisi_input) if v_sayisi_input.isdigit() else 1
        else:
            video_count = max(1, args.count)
        for i in range(1, video_count + 1):
            produce_video(video_index=i, do_upload=args.upload)
        print(f"\n🎉 Fabrika görevi tamamladı! {video_count} adet video stokta hazır.")


if __name__ == "__main__":
    main()

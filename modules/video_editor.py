import os
from moviepy.config import change_settings

change_settings({"IMAGEMAGICK_BINARY": r"C:\Program Files\ImageMagick-7.1.2-Q16-HDRI\magick.exe"})

from moviepy.editor import ImageClip, AudioFileClip, TextClip, CompositeVideoClip, concatenate_videoclips
from config import OUTPUT_DIR, AUDIO_DIR, HOOK_DURATION, ANSWER_DURATION, FPS, RENDER_THREADS, TICK_TOCK_MAX_DURATION, DING_DURATION

W, H = 1080, 1920


def _text(txt, fontsize, color, stroke_color="black", stroke_width=4, pos=("center", "center"), duration=1):
    clip = TextClip(txt, fontsize=fontsize, color=color, stroke_color=stroke_color, stroke_width=stroke_width, font="Impact", size=(1000, None), method="caption")
    return clip.set_position(pos).set_duration(duration)


def _attach_audio_limited(video_clip, audio_name, duration):
    audio_path = os.path.join(AUDIO_DIR, audio_name)
    if os.path.exists(audio_path):
        audio_file = AudioFileClip(audio_path)
        audio = audio_file.subclip(0, min(duration, audio_file.duration))
        return video_clip.set_audio(audio)
    return video_clip


def create_segment(soru_path, cevap_path, is_last=False, segment_index=0):
    clip_q = ImageClip(soru_path).resize((W, H)).set_duration(HOOK_DURATION)

    # Tik-tak sesi kısaltıldı: artık 10 sn / 1 dk hissi vermiyor.
    tick_duration = min(TICK_TOCK_MAX_DURATION, HOOK_DURATION)
    clip_q = _attach_audio_limited(clip_q, "tick-tock.mp3", tick_duration)

    title_text = "FIND IT FAST!" if segment_index == 0 else "ONLY 1% CAN FIND IT!"
    txt_q = _text(title_text, 82, "yellow", pos=("center", 170), duration=HOOK_DURATION)

    overlays = [clip_q, txt_q]

    # İlk kare hızlı giriş: kullanıcı kaydırmasın diye ilk saniyede ekstra büyük çağrı.
    if segment_index == 0:
        intro = _text("5 SEC CHALLENGE", 92, "white", stroke_width=5, pos=("center", 700), duration=1.0)
        overlays.append(intro)

    video_q = CompositeVideoClip(overlays, size=(W, H))

    if is_last:
        clip_a = ImageClip(soru_path).resize((W, H)).set_duration(ANSWER_DURATION)
        txt_a = _text("ANSWER IN THE COMMENTS!", 88, "red", stroke_width=5, pos="center", duration=ANSWER_DURATION)
        video_a = CompositeVideoClip([clip_a, txt_a], size=(W, H))
    else:
        clip_a = ImageClip(cevap_path).resize((W, H)).set_duration(ANSWER_DURATION)
        clip_a = _attach_audio_limited(clip_a, "ding.mp3", DING_DURATION)
        video_a = CompositeVideoClip([clip_a], size=(W, H))

    return concatenate_videoclips([video_q, video_a], method="compose")


def render_shorts(puzzle_data, video_index=1):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    segments = []
    total = len(puzzle_data)
    estimated_duration = total * (HOOK_DURATION + ANSWER_DURATION)

    if estimated_duration > 25:
        raise ValueError(f"Video süresi {estimated_duration:.1f} sn. MiniVibe kuralı: 15-25 sn.")

    print(f"🎬 Video {video_index} klipleri birleştiriliyor... Tahmini süre: {estimated_duration:.1f} sn")
    for i, data in enumerate(puzzle_data):
        is_last = (i == total - 1)
        seg = create_segment(data["soru"], data["cevap"], is_last=is_last, segment_index=i)
        segments.append(seg)

    final_video = concatenate_videoclips(segments, method="compose")
    output_path = os.path.join(OUTPUT_DIR, f"shorts_stok_{video_index}.mp4")

    print(f"🚀 Render {video_index} başlıyor... (Threads: {RENDER_THREADS})")
    final_video.write_videofile(output_path, fps=FPS, codec="libx264", audio_codec="aac", threads=RENDER_THREADS, preset="ultrafast")
    final_video.close()
    for seg in segments:
        seg.close()
    return output_path

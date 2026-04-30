import os
import random
from PIL import Image, ImageDraw
from config import WORKSPACE_DIR, OVERLAYS_DIR, BASE_DIR


def get_next_overlay():
    overlay_list = [
        "diamond.png", "eye.png", "cat.png", "potion.png",
        "spongebob.png", "shrek.png", "creeper.png", "frog.png", "x_mark.png"
    ]
    tracker_file = os.path.join(BASE_DIR, "overlay_tracker.txt")

    try:
        with open(tracker_file, "r", encoding="utf-8") as f:
            current_index = int(f.read().strip())
    except (FileNotFoundError, ValueError):
        current_index = 0

    selected_overlay = overlay_list[current_index % len(overlay_list)]
    next_index = (current_index + 1) % len(overlay_list)

    with open(tracker_file, "w", encoding="utf-8") as f:
        f.write(str(next_index))

    return selected_overlay


def create_puzzle_pairs(base_images):
    puzzle_data = []
    selected_overlay_name = get_next_overlay()
    print(f"🎯 Bu video için seçilen gizli obje: {selected_overlay_name}")

    overlay_path = os.path.join(OVERLAYS_DIR, selected_overlay_name)
    if not os.path.exists(overlay_path):
        raise FileNotFoundError(f"'{selected_overlay_name}' dosyası bulunamadı: {overlay_path}")

    overlay = Image.open(overlay_path).convert("RGBA")
    overlay_size = 35
    overlay = overlay.resize((overlay_size, overlay_size))

    for idx, img_path in enumerate(base_images):
        base = Image.open(img_path).convert("RGBA")
        w, h = base.size

        pad_x, pad_y = 50, 150
        rand_x = random.randint(pad_x, max(pad_x, w - pad_x - overlay_size))
        rand_y = random.randint(pad_y, max(pad_y, h - pad_y - overlay_size))

        question_img = base.copy()
        question_img.paste(overlay, (rand_x, rand_y), overlay)
        q_path = os.path.join(WORKSPACE_DIR, f"{idx}_soru.png")
        question_img.save(q_path, format="PNG")

        answer_img = question_img.copy()
        draw = ImageDraw.Draw(answer_img)
        radius = 70
        center_x = rand_x + overlay_size // 2
        center_y = rand_y + overlay_size // 2
        draw.ellipse(
            [(center_x - radius, center_y - radius), (center_x + radius, center_y + radius)],
            outline="red",
            width=12
        )
        a_path = os.path.join(WORKSPACE_DIR, f"{idx}_cevap.png")
        answer_img.save(a_path, format="PNG")

        puzzle_data.append({"soru": q_path, "cevap": a_path, "overlay": selected_overlay_name, "x": rand_x, "y": rand_y})

    return puzzle_data

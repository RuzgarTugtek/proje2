import os
import requests
import base64
from io import BytesIO
from PIL import Image
from config import WORKSPACE_DIR


def generate_images(count=4):
    """Stable Diffusion WebUI API ile 9:16 dikey puzzle arka planları üretir."""
    url = "http://127.0.0.1:7860/sdapi/v1/txt2img"

    payload = {
        "prompt": "masterpiece, best quality, highly detailed isometric puzzle game scene, complex maze, chaotic cyberpunk city, dense buildings, intricate details, neon lights, vibrant colors, 8k resolution, bustling streets, hidden alleys, tiny objects everywhere",
        "negative_prompt": "blurry, low quality, deformed, worst quality, empty space, simple background, text, watermark, character, human",
        "steps": 30,
        "cfg_scale": 7,
        "width": 512,
        "height": 896,
        "batch_size": count
    }

    response = requests.post(url, json=payload, timeout=180)
    if response.status_code != 200:
        raise Exception(f"❌ Stable Diffusion API Hatası: {response.status_code} - {response.text[:300]}")

    r = response.json()
    generated_paths = []

    for i, img_b64 in enumerate(r["images"]):
        clean_b64 = img_b64.split(",", 1)[-1]
        image = Image.open(BytesIO(base64.b64decode(clean_b64))).convert("RGB")
        img_path = os.path.join(WORKSPACE_DIR, f"{i}_base.png")
        image.save(img_path, format="PNG")
        generated_paths.append(img_path)

    return generated_paths

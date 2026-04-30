# MiniVibe / DataSwipe Shorts Fabrikası - Fixlenmiş Sürüm

Düzeltmeler:
- Video süresi 15-25 saniye aralığına çekildi.
- 1 dakika video üretme riski engellendi.
- Her video 3 puzzle üretir: yaklaşık 19.5 saniye.
- İlk kareye hızlı giriş yazısı eklendi: `FIND IT FAST!` + `5 SEC CHALLENGE`.
- Tik-tak sesi kısaltıldı.
- Ding sesi kısa tutuldu.
- Overlay objeleri sırayla döner; `overlay_tracker.txt` korunur.
- Global yayın saatleri not olarak 18:00 ve 01:00 tutuldu.
- Sürekli video üretim modu eklendi.

## Kurulum
```bash
pip install -r requirements.txt
```

Stable Diffusion WebUI API açık olmalı:
```text
http://127.0.0.1:7860/sdapi/v1/txt2img
```

## Normal stok üretim
```bash
python main.py --count 5
```

## Sürekli üretim
```bash
python main.py --continuous --interval 20
```

## Render sonrası uploader stub'ı
```bash
python main.py --count 2 --upload
```

YouTube API gerçek yükleme kodun `modules/uploader.py` içine bağlanacak.

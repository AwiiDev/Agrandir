---
title: Photo Upscaler — AwiiDev
emoji: 🔍
colorFrom: yellow
colorTo: gray
sdk: gradio
sdk_version: 6.34.0
app_file: app.py
pinned: false
license: other
short_description: Upscale your photos ×2 or ×4 without blur. Free.
---

# Photo Upscaler — AwiiDev

This tool enlarges a photo that is too small, ×2 or ×4. Edges stay sharp, and noise and JPEG artefacts
are removed. It works well for product photos, logos and old pictures.

![×4 upscale of a small, compressed portrait](screenshots/cover.webp)

## What it does

- **×2 or ×4**, up to 8000 px per side.
- **Three cleaning levels.** Light keeps the photo's grain, Medium suits most images and Strong is made for very noisy photos.
- **Before / after comparison.** A slider compares classic resizing with the result, on the whole photo or on a detail at 100%.
- **Transparency preserved.** A transparent PNG (a logo, a cut-out product) stays transparent.
- **PNG and JPG files** ready to download.
- **Offline.** Everything runs on your computer and no photo is sent anywhere.

## Screenshots

![The tool after a ×4 upscale](screenshots/01-agrandir.webp)

| Detail at 100% | Mobile |
|---|---|
| ![Detail at 100%](screenshots/02-detail.webp) | ![Mobile](screenshots/04-mobile.webp) |

The interface is in French and Arabic, following your browser language.

## 100% free, not for resale

You can use it freely for personal or professional photos.
You may not resell it, or offer it as a paid product under another name.

## Run it on your computer

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:7860. The models (about 5 MB each) are already in the `models/` folder,
so there is nothing else to download.

On an ordinary processor, upscaling a 360 × 422 px photo ×4 takes 10 to 20 seconds.

| Variable | Purpose | Default |
|---|---|---|
| `AWIIDEV_MAX_MPX` | Maximum size processed by the model, in megapixels. Above it, the tool works on a reduced copy, then resizes the image to the requested size. Raise it on a powerful computer. | `0.6` |
| `AWIIDEV_THREADS` | Number of processor cores used | all |

## Licences

The tool is built on [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) (BSD 3-Clause, © 2021 Xintao Wang),
with the `realesr-general-x4v3` and `realesr-general-wdn-x4v3` models. These models were blended into three levels,
then converted to ONNX; the conversion script is `tools/convert_models.py`.
Details are in the [LICENSES](LICENSES/README.md) folder. The AwiiDev layer (interface, theme, texts) follows
[LICENSE.md](LICENSE.md): free to use, resale forbidden.

Demo photo: official portrait of Grace Hopper, US Navy, public domain. It was downscaled and compressed for the demo.

## Contact

[awiidev.site](https://awiidev.site) · [Facebook](https://facebook.com/awiidev) · [GitHub](https://github.com/AwiiDev) · WhatsApp +213 660 90 51 35

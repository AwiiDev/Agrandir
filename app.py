"""AwiiDev · Agrandir vos photos — ×2 ou ×4, sans flou, avec nettoyage du bruit et des artefacts JPEG.

Basé sur Real-ESRGAN (BSD-3, Xintao Wang) : modèle realesr-general-x4v3, converti en ONNX
(voir tools/convert_models.py). Outil gratuit, non revendable.
"""
from __future__ import annotations

import html
import math
import os
import sys
import tempfile
import time
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "kit"):
    if (p / "awiidev_kit.py").exists():
        sys.path.insert(0, str(p))
        break

import gradio as gr  # noqa: E402
import numpy as np  # noqa: E402
import onnxruntime as ort  # noqa: E402
from PIL import Image, ImageOps  # noqa: E402

import awiidev_kit as kit  # noqa: E402

SOURCE_URL = "https://github.com/AwiiDev/awiidev-agrandir"
MODELS = HERE / "models"
LEVELS = {"Léger (garde le grain)": "leger", "Moyen": "moyen", "Fort (photo très bruitée)": "fort"}
FACTORS = {"×2": 2, "×4": 4}
MAX_WORK_PX = int(float(os.environ.get("AWIIDEV_MAX_MPX", "0.6")) * 1_000_000)   # pixels calculés par le modèle
MAX_OUT_SIDE = 8000
TILE, PAD = 256, 12
THREADS = int(os.environ.get("AWIIDEV_THREADS") or os.cpu_count() or 4)


@lru_cache(maxsize=3)
def session(level: str) -> ort.InferenceSession:
    so = ort.SessionOptions()
    so.intra_op_num_threads = THREADS
    return ort.InferenceSession(str(MODELS / f"realesr-general-x4v3-{level}.onnx"), so,
                                providers=["CPUExecutionProvider"])


def upscale4(rgb: np.ndarray, level: str, progress=None) -> np.ndarray:
    """×4 par tuiles qui se chevauchent (pas de couture visible, mémoire limitée)."""
    sess = session(level)
    h, w = rgb.shape[:2]
    x = rgb.astype(np.float32) / 255.0
    out = np.zeros((h * 4, w * 4, 3), np.uint8)
    tiles = [(ty, tx) for ty in range(0, h, TILE) for tx in range(0, w, TILE)]
    for i, (ty, tx) in enumerate(tiles):
        y0, y1 = max(ty - PAD, 0), min(ty + TILE + PAD, h)
        x0, x1 = max(tx - PAD, 0), min(tx + TILE + PAD, w)
        patch = np.ascontiguousarray(x[y0:y1, x0:x1].transpose(2, 0, 1)[None])
        res = sess.run(None, {"image": patch})[0][0].transpose(1, 2, 0)
        th, tw = min(TILE, h - ty) * 4, min(TILE, w - tx) * 4
        oy, ox = (ty - y0) * 4, (tx - x0) * 4
        out[ty * 4:ty * 4 + th, tx * 4:tx * 4 + tw] = np.clip(res[oy:oy + th, ox:ox + tw] * 255 + 0.5, 0, 255).astype(np.uint8)
        if progress is not None:
            progress((i + 1, len(tiles)), desc="Agrandissement")
    return out


def enlarge(img: Image.Image, factor: int, level: str, progress=None):
    img = ImageOps.exif_transpose(img)
    alpha = None
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        rgba = img.convert("RGBA")
        a = rgba.getchannel("A")
        if a.getextrema()[0] < 255:
            alpha = a
        img = rgba.convert("RGB")
    else:
        img = img.convert("RGB")
    w, h = img.size
    factor = min(factor, MAX_OUT_SIDE / max(w, h))
    target = (max(1, round(w * factor)), max(1, round(h * factor)))
    s = min(1.0, math.sqrt(MAX_WORK_PX / (w * h)))
    work = img if s >= 1 else img.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS)
    big = Image.fromarray(upscale4(np.asarray(work), level, progress))
    if big.size != target:
        big = big.resize(target, Image.LANCZOS)
    if alpha is not None:
        big.putalpha(alpha.resize(target, Image.LANCZOS))
    return img, alpha, big, s < 1, factor


def previews(src: Image.Image, big: Image.Image, max_side: int = 2000):
    """Vue entière (même taille) et détail à 100 % au centre : agrandissement classique contre AwiiDev."""
    classic = src.resize(big.size, Image.BICUBIC)
    f = min(1.0, max_side / max(big.size))
    size = (round(big.width * f), round(big.height * f))
    whole = (classic.resize(size, Image.LANCZOS), big.convert("RGB").resize(size, Image.LANCZOS))
    cw, ch = min(900, big.width), min(640, big.height)
    box = ((big.width - cw) // 2, (big.height - ch) // 2, (big.width + cw) // 2, (big.height + ch) // 2)
    detail = (classic.crop(box), big.convert("RGB").crop(box))
    return whole, detail


def cartel(w, h, big, factor, level_label, elapsed, two_steps, alpha) -> str:
    rows = [
        ("Agrandissement", f"×{factor:g}"),
        ("Nettoyage", level_label.split(" (")[0]),
        ("Temps", f"{elapsed:.0f} s"),
    ]
    if alpha:
        rows.append(("Transparence", "gardée"))
    if two_steps:
        rows.append(("Grande photo", "calcul sur une copie réduite, puis mise à la taille exacte"))
    body = "".join(f"<b>{html.escape(k)}</b><span>{html.escape(v)}</span>" for k, v in rows)
    return (f'<div class="aw-cartel"><div class="big">{w} × {h} → <i>{big.width} × {big.height}</i></div>{body}</div>')


def run(img, factor_label, level_label, progress=gr.Progress()):
    if img is None:
        raise gr.Error("Ajoutez d'abord une photo.")
    t0 = time.time()
    src, alpha, big, two_steps, factor = enlarge(img, FACTORS[factor_label], LEVELS[level_label], progress)
    whole, detail = previews(src, big)
    out = Path(tempfile.mkdtemp(prefix="awiidev-agrandir-"))
    stem = f"photo-x{factor:g}-awiidev"
    files = [out / f"{stem}.png"]
    big.save(files[0], optimize=True)
    if alpha is None:
        files.append(out / f"{stem}.jpg")
        big.save(files[1], quality=92, subsampling=0)
    info = cartel(src.width, src.height, big, factor, level_label, time.time() - t0, two_steps, alpha is not None)
    return whole, detail, info, [str(f) for f in files]


EMPTY = ('<div class="aw-cartel"><div class="big">Le résultat s\'affiche ici.</div>'
         "<b>Comparer</b><span>faites glisser la barre : à gauche l'agrandissement classique, à droite AwiiDev.</span></div>")

with gr.Blocks(title="Agrandir vos photos — AwiiDev") as demo:
    gr.HTML(kit.header("Agrandir vos photos"), elem_classes="aw-html")
    gr.HTML(
        elem_classes="aw-html",
        value=kit.hero(
            "Outil gratuit",
            "Agrandir vos photos, sans flou.",
            "Une photo trop petite, floue ou abîmée par la compression ? Agrandissez-la ×2 ou ×4 : "
            "les contours restent nets, le bruit et les artefacts JPEG disparaissent. "
            "Idéal pour les photos produits, les logos et les vieilles images.",
            "كبّر صورك ×2 أو ×4 دون ضبابية، مع إزالة التشويش وآثار الضغط.",
            pill="free",
        ),
    )
    with gr.Row(equal_height=False):
        with gr.Column(scale=2, min_width=300, elem_classes="aw-easel"):
            src = gr.Image(type="pil", image_mode=None, sources=["upload", "clipboard"], height=300,
                           label="Votre photo · صورتك")
            factor = gr.Radio(list(FACTORS), value="×4", label="Agrandissement · التكبير")
            level = gr.Radio(list(LEVELS), value="Moyen", label="Nettoyage · التنظيف")
            go = gr.Button("Agrandir", variant="primary", size="lg")
        with gr.Column(scale=3, elem_classes="aw-wall"):
            with gr.Tabs():
                with gr.Tab("Photo entière"):
                    whole = gr.ImageSlider(label="Classique · AwiiDev", show_label=False, interactive=False,
                                           max_height=620, slider_position=50, elem_classes="aw-print")
                with gr.Tab("Détail à 100 %"):
                    detail = gr.ImageSlider(label="Classique · AwiiDev (100 %)", show_label=False, interactive=False,
                                            max_height=620, slider_position=50, elem_classes="aw-print")
            info = gr.HTML(EMPTY, elem_classes="aw-html")
            files = gr.File(label="Télécharger (PNG, JPG)", file_count="multiple", interactive=False)

    gr.HTML(kit.free_notice(SOURCE_URL), elem_classes="aw-html")
    gr.HTML(
        elem_classes="aw-html",
        value=kit.footer(
            [
                ("Real-ESRGAN", "BSD-3", "https://github.com/xinntao/Real-ESRGAN"),
                ("ONNX Runtime", "MIT", "https://github.com/microsoft/onnxruntime"),
                ("Pillow", "MIT-CMU", "https://github.com/python-pillow/Pillow"),
                ("Gradio", "Apache 2.0", "https://github.com/gradio-app/gradio"),
            ]
        ),
    )
    go.click(run, [src, factor, level], [whole, detail, info, files], concurrency_limit=1)


if __name__ == "__main__":
    kit.launch(demo, skin="galerie")

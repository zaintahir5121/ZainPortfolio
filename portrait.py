"""Turns the portrait photo into dots for the first screen (run: python portrait.py).
Writes site/assets/portrait-dots.png (shown first, and when motion is off) and site/assets/portrait.json (used by site.js)."""
import json
import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

A = pathlib.Path(__file__).parent / "site" / "assets"
src = Image.open(A / "zain-abbas-tahir.jpg").convert("RGB")
# outline of the person, in photo pixels, so the office behind him disappears
line = [(205, 7), (232, 11), (250, 28), (256, 55), (255, 78), (260, 84), (258, 104), (251, 116), (246, 134), (246, 146), (272, 163),
        (318, 183), (334, 196), (342, 216), (339, 262), (333, 300), (322, 340), (304, 400), (60, 400), (50, 372), (56, 330), (72, 288),
        (88, 236), (102, 206), (122, 192), (160, 176), (180, 160), (182, 148), (170, 134), (163, 116), (156, 104), (155, 84), (160, 78),
        (158, 52), (164, 30), (180, 14)]
mask = Image.new("L", src.size, 0)
ImageDraw.Draw(mask).polygon(line, fill=255)
mask = mask.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.0))
box = (44, 0, 348, 330)
STEP = 2.0
cols, rows = int((box[2] - box[0]) / STEP), int((box[3] - box[1]) / STEP)
grey = ImageOps.autocontrast(ImageOps.grayscale(src), cutoff=0.5).filter(ImageFilter.UnsharpMask(2.5, 210, 0))
fit = lambda im: np.asarray(im.crop(box).resize((cols, rows), Image.LANCZOS), dtype=float)
g, m = fit(grey) / 255, fit(mask) / 255
rgb = fit(src)
size = np.maximum(np.clip((g - 0.12) / 0.84, 0, 1) ** 1.15, 0.115) * (m > 0.5)
fade = np.clip((rows - np.arange(rows)) / (rows * 0.16), 0, 1)[:, None]
size *= fade
red = (rgb[..., 0] > rgb[..., 1] * 1.55) & (rgb[..., 0] > rgb[..., 2] * 1.15)
yy, xx = np.mgrid[0:rows, 0:cols]
tie = red & (yy > 178 / STEP) & (xx > (160 - box[0]) / STEP) & (xx < (215 - box[0]) / STEP)
size = np.where(tie, np.maximum(size, 0.62 * fade), size)
dots = [(int(x), int(y), round(float(size[y, x]) * 9), int(tie[y, x])) for y in range(rows) for x in range(cols) if size[y, x] > 0.09]
code = "".join(str(min(9, round(float(size[y, x]) * 9)) if size[y, x] > 0.09 else 0) if not tie[y, x] else "abcdefghij"[min(9, round(float(size[y, x]) * 9))]
               for y in range(rows) for x in range(cols))
(A / "portrait.json").write_text(json.dumps({"w": cols, "h": rows, "d": code}), encoding="utf-8")
K = 24
img = Image.new("RGBA", (cols * K // 3, rows * K // 3), (255, 255, 255, 0))
big = Image.new("RGBA", (cols * K, rows * K), (255, 255, 255, 0))
d = ImageDraw.Draw(big)
for x, y, s, t in dots:
    r = K * 0.56 * (s / 9) ** 0.5 if s else 0
    if r:
        cx, cy = (x + 0.5) * K, (y + 0.5) * K
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 210, 63, 255) if t else (255, 255, 255, 255))
big.resize(img.size, Image.LANCZOS).quantize(32).save(A / "portrait-dots.png", optimize=True)
print(cols, rows, len(dots), "dots")

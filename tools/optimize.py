"""Make web-sized copies of the files in screenshots/ for the site.

Usage (from the repo root):  python3 tools/optimize.py
- screenshots/<App>-<n>.png     -> assets/shots/<app>-<n>.webp  (720px wide)
- screenshots/<App>-icon.png    -> assets/icons/<app>.png        (max 256px)
Originals are never modified.
"""
import glob
import os
import re
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "screenshots")
SHOTS = os.path.join(ROOT, "assets", "shots")
ICONS = os.path.join(ROOT, "assets", "icons")
os.makedirs(SHOTS, exist_ok=True)
os.makedirs(ICONS, exist_ok=True)

for path in sorted(glob.glob(os.path.join(SRC, "*.*"))):
    name = os.path.basename(path)
    m = re.match(r"^(.+?)-(icon|\d+)\.(png|jpe?g|webp)$", name, re.I)
    if not m:
        continue
    app, kind = m.group(1).lower(), m.group(2).lower()
    im = Image.open(path).convert("RGB")
    if kind == "icon":
        im.thumbnail((256, 256), Image.LANCZOS)
        im.save(os.path.join(ICONS, f"{app}.png"), optimize=True)
    else:
        w = 720
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(os.path.join(SHOTS, f"{app}-{kind}.webp"), quality=82, method=6)
    print("ok", name)

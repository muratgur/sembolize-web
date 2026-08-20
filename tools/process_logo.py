"""Sembolize logo isleme: beyaz arka plani sil, kirp, boyutlandir, favicon uret."""
from PIL import Image, ImageDraw
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "logo.png"

img = Image.open(SRC).convert("RGBA")
w, h = img.size

# Kenarlardan flood-fill ile beyaza yakin pikselleri seffaf yap
# (logonun icindeki beyaz konturlara dokunmadan sadece disaridaki beyazi siler)
px = img.load()
THRESH = 235

def is_white(p):
    r, g, b, a = p
    return a > 0 and r >= THRESH and g >= THRESH and b >= THRESH

visited = bytearray(w * h)
stack = []
for x in range(w):
    for y in (0, h - 1):
        stack.append((x, y))
for y in range(h):
    for x in (0, w - 1):
        stack.append((x, y))

while stack:
    x, y = stack.pop()
    if x < 0 or y < 0 or x >= w or y >= h:
        continue
    i = y * w + x
    if visited[i]:
        continue
    visited[i] = 1
    if not is_white(px[x, y]):
        continue
    px[x, y] = (0, 0, 0, 0)
    stack.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))

# Seffaf kenarlari kirp
bbox = img.getbbox()
img = img.crop(bbox)

# Ana logo: 1024px
logo = img.copy()
logo.thumbnail((1024, 1024), Image.LANCZOS)
logo.save("assets/img/logo.png", optimize=True)

# Favicon: 64px
fav = img.copy()
fav.thumbnail((64, 64), Image.LANCZOS)
fav.save("assets/img/favicon.png", optimize=True)

print(f"kaynak: {w}x{h}, kirpilmis: {img.size}, logo: {logo.size}, favicon: {fav.size}")

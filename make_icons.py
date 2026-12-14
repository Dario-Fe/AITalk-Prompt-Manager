import os
from PIL import Image

SRC = "icona-promptup.png"

png_sizes = {
    "favicon-16x16.png": 16,
    "favicon-32x32.png": 32,
    "icon-48x48.png": 48,
    "icon-64x64.png": 64,
    "icon-128x128.png": 128,
    "icon-256x256.png": 256,
    "icon-512x512.png": 512,
}

for name, size in png_sizes.items():
    out = Image.open(SRC).convert("RGBA").resize((size, size), Image.LANCZOS)
    out.save(name)
    print(f"OK {name} ({size})")

ico_sizes = [16, 32, 48, 64, 128, 256]

# Multi-size .ico: il single-save di PIL 11.3 genera già un .ico con tutti i frame
Image.open(SRC).convert("RGBA").resize((256, 256), Image.LANCZOS).save("promptup.ico")
print("OK promptup.ico (multi-size)", os.path.getsize("promptup.ico"), "bytes")

# Verifica frame embedded
import struct
d = open("promptup.ico", "rb").read()
count = struct.unpack("<H", d[4:6])[0]
sizes = []
for i in range(count):
    e = d[6 + i*16:6 + i*16 + 16]
    w,h,nc,rp,planes,bit,rsz,off = struct.unpack("<BBBBHHII", e)
    sizes.append((w or 256, h or 256, bit))
print("  frames:", sizes)

# .ico singolo per app grande
Image.open(SRC).convert("RGBA").resize((256, 256), Image.LANCZOS).save("app-256.ico")
print("OK app-256.ico")

# .ico singolo 64 (favicon classica browsers)
Image.open(SRC).convert("RGBA").resize((64, 64), Image.LANCZOS).save("favicon-64.ico")
print("OK favicon-64.ico")

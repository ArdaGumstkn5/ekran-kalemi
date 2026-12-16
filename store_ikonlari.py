import os
from PIL import Image

os.makedirs("store_assets", exist_ok=True)
img = Image.open("ikon.ico").convert("RGBA")

boyutlar = {
    "StoreLogo.png": (50, 50),
    "Square44x44Logo.png": (44, 44),
    "Square71x71Logo.png": (71, 71),
    "Square150x150Logo.png": (150, 150),
    "Square310x310Logo.png": (310, 310),
    "Wide310x150Logo.png": (310, 150),
}

for ad, (w, h) in boyutlar.items():
    tuval = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    kenar = min(w, h)
    kucuk = img.resize((kenar, kenar), Image.Resampling.LANCZOS)
    tuval.paste(kucuk, ((w - kenar) // 2, (h - kenar) // 2), kucuk)
    tuval.save(os.path.join("store_assets", ad))

print("Tum Microsoft Store ikonlari 'store_assets' klasorunde olusturuldu!")

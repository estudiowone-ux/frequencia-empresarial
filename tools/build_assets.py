"""Gera as imagens do site a partir dos originais (fora do repositório). Rodar no PC do estúdio:
python tools/build_assets.py"""
import os
import shutil
from PIL import Image, ImageOps

Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "assets")
ATILA = r"F:\Clientes\Clientes\Andamento\ATILA NOVA IDENTIDADE"
MARCA = os.path.join(ATILA, "Frequencia Empresarial - Marca")
MICHAEL = r"F:\Michael\Status Artis\Fotos"


def save(im, name, widths, q=80):
    im = im.convert("RGB") if im.mode not in ("RGB", "RGBA") else im
    for w in widths:
        r = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        r.save(os.path.join(OUT, f"{name}-{w}.webp"), "WEBP", quality=q, method=6)


def crop_frac(im, x0, y0, x1, y1):
    w, h = im.size
    return im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))


# Michael Dias: retrato de estúdio (foto real), 4:5
m = ImageOps.exif_transpose(Image.open(os.path.join(MICHAEL, "IMG_7097.jpg")))
w, h = m.size
cw = int(w * 0.86); ch = int(cw * 5 / 4)
x0 = (w - cw) // 2; y0 = int(h * 0.06)
save(m.crop((x0, y0, x0 + cw, y0 + ch)), "michael", [520, 800, 1100])

# Átila Siqueira: recorte oficial (fundo transparente) sobre fundo escuro de estúdio, 4:5, mesmo enquadramento do Michael
import numpy as np
a = Image.open(os.path.join(ATILA, "Fotos", "atila 12.png")).convert("RGBA")
bx0, by0, bx1, by1 = a.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
fw = int((bx1 - bx0) * 1.18); fh = int(fw * 5 / 4)
cx = (bx0 + bx1) // 2; top = by0 - int(fh * 0.09)
yy, xx = np.mgrid[0:fh, 0:fw]
d = np.sqrt(((xx - fw * 0.5) / fw) ** 2 + ((yy - fh * 0.32) / fh) ** 2)
t = np.clip(d / 0.75, 0, 1)[..., None]
bg = (np.array([40, 44, 48]) * (1 - t) + np.array([12, 14, 17]) * t).astype("uint8")
bg = Image.fromarray(bg, "RGB").convert("RGBA")
frame = a.crop((cx - fw // 2, top, cx - fw // 2 + fw, top + fh))
bg.alpha_composite(frame)
save(bg.convert("RGB"), "atila", [520, 800, 1100])

# Palco e plateia (eventos do Átila)
save(Image.open(os.path.join(ATILA, "site-landing", "assets", "plateia.webp")), "plateia", [800, 1400])
save(Image.open(os.path.join(ATILA, "site-landing", "assets", "mbi.webp")), "palco", [800, 1400])
# Michael em sala, conduzindo
mx = Image.open(os.path.join(MICHAEL, "Michael Explicando.png"))
save(mx.convert("RGB"), "michael-sala", [800, 1400])

# Marca
logos = os.path.join(MARCA, "Logos PNG")
for src, name in [("02_Horizontal/FE_horizontal_transparente-creme_para-fundo-escuro.png", "logo-creme"),
                  ("02_Horizontal/FE_horizontal_transparente-petroleo_para-fundo-claro.png", "logo-petroleo"),
                  ("04_Horizontal-com-endosso/FE_horizontal-endosso_transparente-creme_para-fundo-escuro.png", "logo-endosso-creme")]:
    im = Image.open(os.path.join(logos, src)).convert("RGBA")
    im = im.crop(im.getbbox())
    save(im, name, [480, 960], q=90)
for svg in ["FE-OFICIAL-creme.svg", "FE-OFICIAL-petroleo.svg", "FE-OFICIAL-lima.svg"]:
    shutil.copy(os.path.join(MARCA, "Simbolo FE", svg), os.path.join(OUT, svg.replace("FE-OFICIAL-", "fe-").lower()))

# Ícones
ic = Image.open(os.path.join(logos, "05_Icone-e-Avatar", "FE_icone-app_1024.png")).convert("RGBA")
for s_, n_ in [(180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png"), (32, "favicon-32.png"), (16, "favicon-16.png")]:
    ic.resize((s_, s_), Image.LANCZOS).save(os.path.join(HERE, n_))
ic.resize((48, 48), Image.LANCZOS).save(os.path.join(HERE, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
print("ok")

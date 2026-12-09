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


import numpy as np

NAVY_IN, NAVY_OUT = np.array([12, 28, 46]), np.array([3, 9, 16])  # fundo da foto oficial do Michael


def navy_bg(fw, fh, cy=0.45):
    yy, xx = np.mgrid[0:fh, 0:fw]
    d = np.sqrt(((xx - fw * 0.5) / fw) ** 2 + ((yy - fh * cy) / fh) ** 2)
    t = np.clip(d / 0.7, 0, 1)[..., None]
    return Image.fromarray((NAVY_IN * (1 - t) + NAVY_OUT * t).astype("uint8"), "RGB").convert("RGBA")


# Michael Dias: foto oficial (fundo marinho), 2:3. Os cantos arredondados do arquivo são preenchidos com o fundo.
m = Image.open(os.path.join(MARCA, "Fotos", "michael-dias-oficial.webp")).convert("RGBA")
bg = navy_bg(*m.size)
bg.alpha_composite(m)
w, h = bg.size
pad = int(w * 0.03)
mm = bg.crop((pad, pad, w - pad, h - pad)).convert("RGB")
cw = mm.width; ch = int(cw * 3 / 2)
mm = mm.crop((0, 0, cw, min(ch, mm.height)))
save(mm, "michael", [520, 800, 1100])

# Átila Siqueira: recorte oficial (fundo transparente) sobre o mesmo fundo marinho, 2:3, rosto no mesmo tamanho
a = Image.open(os.path.join(ATILA, "Fotos", "atila 12.png")).convert("RGBA")
al = np.asarray(a.getchannel("A")) > 40
ys, xs = np.nonzero(al)
by0, by1 = ys.min(), ys.max()
head = al[by0:by0 + int((by1 - by0) * 0.12)]
hx = int(np.nonzero(head)[1].mean())
hw = int(np.ptp(np.nonzero(head)[1]))
fw = int(hw * 2.25); fh = int(fw * 3 / 2)
top = by0 - int(fh * 0.07)
frame = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
frame.alpha_composite(a.crop((hx - fw // 2, top, hx - fw // 2 + fw, top + fh)))
bg = navy_bg(fw, fh)
bg.alpha_composite(frame)
save(bg.convert("RGB"), "atila", [520, 800, 1100])

# Palco e plateia (eventos do Átila)
save(Image.open(os.path.join(ATILA, "site-landing", "assets", "plateia.webp")), "plateia", [800, 1400])
save(Image.open(os.path.join(ATILA, "site-landing", "assets", "mbi.webp")), "palco", [800, 1400])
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

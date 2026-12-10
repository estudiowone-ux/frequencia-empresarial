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

# Átila Siqueira: fotos oficiais de dez/2026 (fundo preto de estúdio).
# Hero: blazer azul, 2:3; o preto do fundo vira o mesmo marinho do Michael (mistura "clarear").
FOT = os.path.join(MARCA, "Fotos")
a = Image.open(os.path.join(FOT, "atila-oficial-01-blazer-azul-fundo-preto.jpg")).convert("RGB")
w, h = a.size
chh = int(h * 0.74); cw = int(chh * 2 / 3)  # aproxima para o rosto ficar do tamanho do rosto do Michael
x0 = max(0, min(w - cw, int(w * 0.44) - cw // 2)); y0 = int(h * 0.015)
a = a.crop((x0, y0, x0 + cw, y0 + chh))
bg = np.asarray(navy_bg(*a.size).convert("RGB")).astype(int)
a = Image.fromarray(np.maximum(np.asarray(a).astype(int), bg).astype("uint8"), "RGB")
save(a, "atila", [520, 800, 1100])
# Quem conduz: blazer azul em fundo claro, 4:5
b = Image.open(os.path.join(FOT, "atila-oficial-03-blazer-azul-fundo-claro.webp")).convert("RGB")
w, h = b.size
ch = min(h, int(w * 5 / 4))
b = b.crop((0, 0, w, ch))
save(b, "atila-perfil", [520, 800])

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

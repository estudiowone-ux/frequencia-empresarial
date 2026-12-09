"""og.jpg 1200x630 para compartilhamento (WhatsApp, LinkedIn etc.)."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(HERE, "assets")
FD = os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")
sora = lambda s: ImageFont.truetype(os.path.join(FD, "Sora-Bold.ttf"), s)
im = Image.new("RGB", (1200, 630), (10, 34, 46))
d = ImageDraw.Draw(im)
for i, n in enumerate(["atila-520.webp", "michael-520.webp"]):
    p = Image.open(os.path.join(A, n)); p = p.crop((0, 0, p.width, int(p.width * 1.25))).resize((260, 325), Image.LANCZOS)
    im.paste(p, (640 + i * 280, 150 + (0 if i == 0 else 40)))
logo = Image.open(os.path.join(A, "logo-creme-480.webp")).convert("RGBA")
logo = logo.resize((230, round(logo.height * 230 / logo.width)), Image.LANCZOS)
im.paste(logo, (64, 60), logo)
y = 190
for line, col in [("Você não vai sair", (242, 237, 228)), ("daqui motivado.", (242, 237, 228)), ("Vai sair com", (197, 216, 75)), ("um plano.", (197, 216, 75))]:
    d.text((64, y), line, font=sora(52), fill=col); y += 64
d.text((64, 480), "IMERSÃO · 9H ÀS 20H · R$ 997", font=sora(22), fill=(157, 176, 185))
d.text((64, 516), "Átila Siqueira & Michael Dias", font=sora(22), fill=(242, 237, 228))
d.rectangle((0, 622, 1200, 630), fill=(197, 216, 75))
im.save(os.path.join(HERE, "og.jpg"), quality=88)
print("ok")

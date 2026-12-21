"""Story jue 24-dic · saludo de Navidad · 1080x1920 · foto real del arco hexagonal con luces cálidas."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.environ.get('HERRERA_REPO', '/home/claude/herrera-contenido/')
FOTO = R + 'medios/eventos-reales/arco-hexagonal-novios.jpg'
FD = R + 'medios/marca/fuentes/'; LOGO = R + 'medios/marca/logos/logo-herrera-blanco.png'
OUT = os.environ.get('SALIDA', 'story-navidad.jpg')
W, H = 1080, 1920; CH = (207, 175, 116); WHITE = (245, 240, 232); X = 84
F = lambda n, s: ImageFont.truetype(FD + n, s)
sora = lambda s: F('sora-800.ttf', s); mont = lambda s: F('montserrat-600.ttf', s)

im = Image.open(FOTO).convert('RGB'); s = max(W / im.width, H / im.height)
im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
l = (im.width - W) // 2; t = int((im.height - H) * 0.4); im = im.crop((l, t, l + W, t + H)).convert('RGBA')
# degradado oscuro abajo (texto) y suave arriba (logo); deja libres los 250 px de arriba y 340 de abajo
y = np.arange(H, dtype=float)
a = np.clip((y - 900) / 500.0, 0, 1); a = a * a * (3 - 2 * a) * 230
a = np.maximum(a, np.clip((420 - y) / 260.0, 0, 1) * 120)
arr = np.zeros((H, W, 4), np.uint8); arr[..., :3] = (12, 10, 9); arr[..., 3] = a[:, None].astype(np.uint8)
im = Image.alpha_composite(im, Image.fromarray(arr, 'RGBA'))
textos = [(1250, 'DE PARTE DE TODO EL EQUIPO', mont(34), CH), (1360, 'Feliz Navidad', sora(104), WHITE),
          (1440, 'Gracias por dejarnos ser parte', mont(38), WHITE), (1494, 'de sus celebraciones este 2026.', mont(38), WHITE),
          (1572, 'Nos vemos en 2027.', mont(38), CH)]
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
for yy, tx, f, c in textos: sd.text((X, yy), tx, font=f, fill=(0, 0, 0, 160), anchor='ls')
im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
for yy, tx, f, c in textos: d.text((X, yy), tx, font=f, fill=c + (255,), anchor='ls')
lg = Image.open(LOGO).convert('RGBA'); lg = lg.crop(lg.getbbox()); w = 280; h = int(lg.height * w / lg.width)
im.alpha_composite(lg.resize((w, h), Image.LANCZOS), (int(W / 2 - w / 2), 270))
im.convert('RGB').save(OUT, quality=93); print('ok')

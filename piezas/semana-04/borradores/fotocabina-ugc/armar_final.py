"""Foto 4 final: tira angosta (5 x 15 real, sin la frase chica) y logo correcto. Correr desde la raíz del repo."""
import runpy
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

D = 'piezas/semana-04/borradores/fotocabina-ugc'
tira = runpy.run_path(f'{D}/armar_tira.py')['a']
ImageDraw.Draw(tira).rectangle((30, 1345, 570, 1450), fill='white')

base = Image.open(f'{D}/amelia-op4-sin-tira.jpg').convert('RGB')
k = base.width / 864
P = lambda pts: [(x * k, y * k) for x, y in pts]
a = np.array(base)
rgb = a.astype(int)

def caja(x0, y0, x1, y1):
    m = np.zeros(a.shape[:2], bool)
    m[int(y0 * k):int(y1 * k), int(x0 * k):int(x1 * k)] = True
    return m

# dedos: piel dentro de la zona de la mano, van por delante de la tira
piel = (rgb[..., 0] > 80) & (rgb[..., 0] - rgb[..., 2] > 18) & caja(555, 470, 660, 610)
dedos = cv2.morphologyEx((piel * 255).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))

# logo de la polera
hp = (rgb[..., 0] > 80) & (rgb[..., 0] - rgb[..., 2] > 40) & caja(545, 740, 625, 830)
hp = cv2.dilate((hp * 255).astype(np.uint8), np.ones((11, 11), np.uint8))
base = Image.fromarray(cv2.inpaint(a, hp, 7, cv2.INPAINT_TELEA))
logo = Image.open(f'{D}/amelia-foto-a.jpg').convert('RGB').crop((995, 1512, 1140, 1650))
lg = logo.resize((round(logo.width * .95), round(logo.height * .95)), Image.LANCZOS)
m = lg.convert('L').point(lambda v: 255 if v > 55 else 0).filter(ImageFilter.GaussianBlur(0.8))
base.paste(lg, (round(581 * k - lg.width / 2), round(798 * k - lg.height / 2)), m)

def coefs(dst, src):
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        b += [u, v]
    return list(np.linalg.solve(A, b))

quad = P([(506, 497), (586, 504), (565, 744), (485, 737)])   # 80 x 241: proporción 1 a 3
s = ImageChops.multiply(tira, Image.new('RGB', tira.size, (240, 235, 232)))
w, h = s.size
warp = s.transform(base.size, Image.PERSPECTIVE, coefs(quad, [(0, 0), (w, 0), (w, h), (0, h)]),
                   Image.BICUBIC, fillcolor=(240, 235, 232)).filter(ImageFilter.GaussianBlur(0.6))
mask = Image.new('L', base.size, 0)
ImageDraw.Draw(mask).polygon(quad, fill=255)
mask = ImageChops.subtract(mask, Image.fromarray(dedos))
base.paste(warp, (0, 0), mask.filter(ImageFilter.GaussianBlur(0.8)))
base.save(f'{D}/amelia-op4-angosta.jpg', quality=95, subsampling=0)

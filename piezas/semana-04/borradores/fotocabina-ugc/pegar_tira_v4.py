"""Foto A final: pega la tira original (tamaño real) y el logo correcto de la polera. Correr desde la raíz del repo."""
import runpy
from PIL import Image, ImageDraw, ImageFilter, ImageChops

D = 'piezas/semana-04/borradores/fotocabina-ugc'
tira = runpy.run_path(f'{D}/armar_tira.py')['a']
base = Image.open(f'{D}/amelia-foto-a-v4-base.jpg').convert('RGB')
k = base.width / 864   # coordenadas medidas sobre una vista de 864 px de ancho

def P(pts): return [(x * k, y * k) for x, y in pts]
def Z(pts): return P([(530 + x / 3, 500 + y / 3) for x, y in pts])   # medidas sobre el acercamiento

def coefs(dst, src):
    M = []
    for (x, y), (u, v) in zip(dst, src):
        M += [[x, y, 1, 0, 0, 0, -u * x, -u * y, u], [0, 0, 0, x, y, 1, -v * x, -v * y, v]]
    for c in range(8):
        p = max(range(c, 8), key=lambda r: abs(M[r][c])); M[c], M[p] = M[p], M[c]
        for r in range(8):
            if r != c:
                f = M[r][c] / M[c][c]; M[r] = [a - f * q for a, q in zip(M[r], M[c])]
    return [M[i][8] / M[i][i] for i in range(8)]

# logo de la polera: se borra el mal escrito y se pegan SOLO las letras y el dibujo de la primera foto A
def claro(im, corte):
    return im.convert('L').point(lambda v: 255 if v > corte else 0)
caja = (1009, 1549, 1154, 1694)
zona = base.crop(caja)
tela = sorted(zona.getdata(), key=sum)[zona.width * zona.height // 3]
zona.paste(Image.new('RGB', zona.size, tela), (0, 0), claro(zona, 62).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)))
base.paste(zona, caja[:2])
lg = Image.open(f'{D}/amelia-foto-a.jpg').convert('RGB').crop((995, 1512, 1140, 1650))
base.paste(lg, (1009, 1559), claro(lg, 55).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8)))

# tira original, con el tono de la luz de la pieza
s = ImageChops.multiply(tira, Image.new('RGB', tira.size, (236, 228, 228)))
quad = Z([(560, 316), (805, 309), (771, 998), (531, 992)])
w, h = s.size
warp = s.transform(base.size, Image.PERSPECTIVE, coefs(quad, [(0, 0), (w, 0), (w, h), (0, h)]),
                   Image.BICUBIC, fillcolor=(236, 228, 228)).filter(ImageFilter.GaussianBlur(0.7))
mask = Image.new('L', base.size, 0)
d = ImageDraw.Draw(mask)
d.polygon(quad, fill=255)
for dedo in ([(774,604), (790,582), (832,590), (900,636), (950,692), (880,692), (826,662), (788,634)],
             [(738,722), (750,703), (775,694), (850,680), (990,676), (990,742), (850,742), (790,752), (748,744)]):
    d.polygon(Z(dedo), fill=0)
base.paste(warp, (0, 0), mask.filter(ImageFilter.GaussianBlur(0.8)))
base.save(f'{D}/amelia-foto-a-final.jpg', quality=95, subsampling=0)

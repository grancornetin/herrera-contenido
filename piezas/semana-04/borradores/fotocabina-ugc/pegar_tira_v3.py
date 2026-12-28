"""Foto A final: pega la tira original (tamaño real) y el logo correcto de la polera. Correr desde la raíz del repo."""
import runpy
from PIL import Image, ImageDraw, ImageFilter, ImageChops

D = 'piezas/semana-04/borradores/fotocabina-ugc'
tira = runpy.run_path(f'{D}/armar_tira.py')['a']
base = Image.open(f'{D}/amelia-foto-a-v3-base.jpg').convert('RGB')
k = base.width / 864   # coordenadas medidas sobre una vista de 864 px de ancho

def P(pts): return [(x * k, y * k) for x, y in pts]
def Z(pts): return P([(670 + x / 6, 550 + y / 6) for x, y in pts])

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
def claro(im, corte):  # pixeles del logo (mucho más claros que la polera negra)
    return im.convert('L').point(lambda v: 255 if v > corte else 0)
caja = (1005, 1535, 1150, 1680)
zona = base.crop(caja)
tela = sorted(zona.getdata(), key=sum)[len(zona.getdata()) // 3]
zona.paste(Image.new('RGB', zona.size, tela), (0, 0), claro(zona, 62).filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(2)))
base.paste(zona, caja[:2])
lg = Image.open(f'{D}/amelia-foto-a.jpg').convert('RGB').crop((995, 1512, 1140, 1650))
m = claro(lg, 55).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
base.paste(lg, (1005, 1545), m)

# tira original, con el tono de la luz de la pieza
s = ImageChops.multiply(tira, Image.new('RGB', tira.size, (234, 224, 224)))
quad = P([(700.3, 573.3), (794, 572.4), (779.3, 836), (690.2, 833.5)])
w, h = s.size
warp = s.transform(base.size, Image.PERSPECTIVE, coefs(quad, [(0, 0), (w, 0), (w, h), (0, h)]),
                   Image.BICUBIC, fillcolor=(234, 224, 224)).filter(ImageFilter.GaussianBlur(0.7))
mask = Image.new('L', base.size, 0)
d = ImageDraw.Draw(mask)
d.polygon(quad, fill=255)
for dedo in ([(678,845),(712,808),(800,843),(960,930),(960,1000),(800,965),(722,935),(688,892)],
             [(603,1085),(640,1050),(720,1033),(820,1018),(960,1010),(960,1150),(720,1160),(642,1150),(618,1118)]):
    d.polygon(Z(dedo), fill=0)
base.paste(warp, (0, 0), mask.filter(ImageFilter.GaussianBlur(0.8)))
base.save(f'{D}/amelia-foto-a-final.jpg', quality=95, subsampling=0)
base.resize((864, 1548)).save('/tmp/claude-0/s/905785417051/scratchpad/full3.jpg')
base.crop((int(530*k), int(550*k), int(860*k), int(960*k))).resize((990, 1230)).save('/tmp/claude-0/s/905785417051/scratchpad/det3.jpg')

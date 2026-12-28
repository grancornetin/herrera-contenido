"""Pega la tira original sobre la foto A (la IA redibuja mal letras y caras). Correr desde la raíz del repo."""
import runpy
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

D = 'piezas/semana-04/borradores/fotocabina-ugc'
t = runpy.run_path(f'{D}/armar_tira.py')   # reutiliza fotos y fuentes
font, foto = t['font'], t['foto']

# misma tira, con el pie más corto para calzar con la forma que tiene en la foto
s = Image.new('RGB', (600, 1420), 'white')
for i, f in enumerate(t['FOTOS']):
    s.paste(foto(*f), (30, 30 + i * 384))
d = ImageDraw.Draw(s)
d.text((300, 1208), 'TU EVENTO', font=font('sora-800.ttf', 70), fill=(20, 20, 20), anchor='mm')
d.rectangle((245, 1250, 355, 1256), fill=t['AMARILLO'])
for y, txt in ((1286, 'La fiesta se vive.'), (1324, 'La foto se lleva.')):
    d.text((300, y), txt, font=font('montserrat-600.ttf', 33), fill=(20, 20, 20), anchor='mm')
lg = Image.open('medios/marca/logos/logo-herrera-negro.png').convert('RGBA')
lg = lg.crop(lg.getchannel('A').getbbox()); lg.thumbnail((230, 68), Image.LANCZOS)
s.paste(lg, (300 - lg.width // 2, 1348), lg)

base = Image.open(f'{D}/amelia-foto-a.jpg').convert('RGB')
def img(cx, cy): return (973 + cx / 1.891, 592 + cy / 1.891)
def fig(fx, fy): return img(600 + fx / 3, 980 + fy / 3)
quad = [img(*p) for p in ((193, 118), (878, 104), (712, 1759), (115, 1734))]
src = [(0, 0), (600, 0), (600, 1420), (0, 1420)]

def coefs(dst, src):
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; b += [u, v]
    n = 8
    M = [r + [v] for r, v in zip(A, b)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c])); M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                k = M[r][c] / M[c][c]; M[r] = [a - k * q for a, q in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

# tono del papel en la luz de la habitación
s = ImageChops.multiply(s, Image.new('RGB', s.size, (232, 222, 221)))
s = s.resize((1200, 2840), Image.LANCZOS)
src = [(u * 2, v * 2) for u, v in src]
warp = s.transform(base.size, Image.PERSPECTIVE, coefs(quad, src), Image.BICUBIC, fillcolor=(232, 222, 221)).filter(ImageFilter.GaussianBlur(0.6))
mask = Image.new('L', base.size, 0)
m = ImageDraw.Draw(mask)
m.polygon(quad, fill=255)
# los dedos quedan por delante de la tira
for dedo in (
    [(430,230),(460,140),(560,120),(700,130),(900,190),(900,380),(560,378),(485,345),(440,290)],
    [(314,495),(335,445),(420,410),(560,392),(900,378),(900,660),(640,650),(450,632),(360,605),(318,550)],
    [(330,800),(355,752),(450,730),(600,698),(900,700),(900,950),(520,937),(400,915),(342,860)],
    [(388,1080),(415,1012),(500,993),(700,996),(900,1050),(900,1200),(520,1180),(420,1152),(392,1112)],
):
    m.polygon([fig(*p) for p in dedo], fill=0)
mask = mask.filter(ImageFilter.GaussianBlur(0.8))
base.paste(warp, (0, 0), mask)
base.save(f'{D}/amelia-foto-a-final.jpg', quality=95, subsampling=0)
base.crop((973, 592, 1544, 1565)).resize((1080, 1840)).save('/tmp/claude-0/s/905785417051/scratchpad/crop2.jpg')
base.resize((864, 1548)).save('/tmp/claude-0/s/905785417051/scratchpad/full.jpg')

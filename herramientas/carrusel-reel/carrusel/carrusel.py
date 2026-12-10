"""Carrusel «¿Plataforma 360 o Aero360? Depende de tu lugar» · 6 láminas 1080x1350."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = '/home/user/herrera-contenido/medios/marca/'
FD = B + 'fuentes/'
LOGO = B + 'logos/logo-herrera-blanco.png'
FR = '/tmp/claude-0/-home-user/2ea62d3f-2dea-5775-b17f-4084d978ddf6/scratchpad/car/fr/'
OUT = '/tmp/claude-0/-home-user/2ea62d3f-2dea-5775-b17f-4084d978ddf6/scratchpad/car/out/'
import os; os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1350
CH = (207, 175, 116); WHITE = (245, 240, 232); ESP = (27, 25, 24); X = 84

def F(n, s): return ImageFont.truetype(FD + n, s)
_d = ImageDraw.Draw(Image.new('RGB', (4, 4)))
def tw(t, f, sp=0): return sum(_d.textlength(c, font=f) + sp for c in t) - sp

def cover(path, w, h, fx=0.5, fy=0.5, zoom=1.0):
    im = Image.open(path).convert('RGB')
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l = int((im.width - w) * fx); t = int((im.height - h) * fy)
    return im.crop((l, t, l + w, t + h)).convert('RGBA')

def scrim(im, y0, y1, a0, a1, x0=0, x1=None):
    x1 = x1 or im.width
    arr = np.zeros((im.height, im.width, 4), np.uint8); arr[..., 0] = 12; arr[..., 1] = 10; arr[..., 2] = 9
    t = np.clip((np.arange(im.height) - y0) / float(y1 - y0), 0, 1); t = t * t * (3 - 2 * t)
    a = (a0 + (a1 - a0) * t)[:, None] * np.ones((1, im.width)); a[:, :x0] = 0; a[:, x1:] = 0
    arr[..., 3] = a.astype(np.uint8)
    return Image.alpha_composite(im, Image.fromarray(arr, 'RGBA'))

class Capa:
    def __init__(self): self.items = []
    def t(self, x, base, txt, f, col, sp=0, large=False, anchor='l'):
        w = tw(txt, f, sp)
        if anchor == 'c': x = x - w / 2
        bb = _d.textbbox((x, base), txt, font=f, anchor='ls')
        self.items.append(dict(x=x, base=base, txt=txt, f=f, c=col, sp=sp, bb=(int(bb[0]), int(bb[1]), int(x + w), int(bb[3])), large=large))
    def rich(self, x, base, txt, f, large=True):
        """*palabra* en champagne."""
        for i, part in enumerate(txt.split('*')):
            if part: self.t(x, base, part, f, CH if i % 2 else WHITE, large=large); x += tw(part, f)
    def draw(self, im, shadow=True):
        if shadow:
            sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
            for it in self.items: self._txt(sd, it, (0, 0, 0, 150))
            im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(11)))
        d = ImageDraw.Draw(im)
        for it in self.items: self._txt(d, it, it['c'] + (255,))
        return im
    def _txt(self, d, it, fill):
        x = it['x']
        if it['sp'] == 0: d.text((x, it['base']), it['txt'], font=it['f'], fill=fill, anchor='ls'); return
        for ch in it['txt']:
            d.text((x, it['base']), ch, font=it['f'], fill=fill, anchor='ls'); x += d.textlength(ch, font=it['f']) + it['sp']

def logo(im, cx, y, w):
    lg = Image.open(LOGO).convert('RGBA'); lg = lg.crop(lg.getbbox()); h = int(lg.height * w / lg.width)
    lg = lg.resize((w, h), Image.LANCZOS); im.alpha_composite(lg, (int(cx - w / 2), y)); return (int(cx - w / 2), y, int(cx + w / 2), y + h)

def lum(a):
    c = np.asarray(a, float) / 255.0; c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]

def revisar(nombre, fondo, capa):
    arr = np.asarray(fondo.convert('RGB')); res = {}
    for it in capa.items:
        x0, y0, x1, y1 = it['bb']; reg = arr[max(0, y0):min(H, y1), max(0, x0):min(W, x1)]
        if reg.size == 0: continue
        L = np.percentile(lum(reg), 90); Lt = float(lum(np.array(it['c']))); r = (max(L, Lt) + .05) / (min(L, Lt) + .05)
        res[it['txt']] = min(res.get(it['txt'], 99), round(float(r), 1))
    peor = min(res.values()); print(nombre, 'peor contraste', peor, [k for k, v in res.items() if v < 4.5])

def punto(d, x, y, r=7): d.ellipse((x - r, y - r, x + r, y + r), fill=CH)

# ---------- 1 · gancho: duelo de dos fotos reales (mitad y mitad)
def s1():
    TOP = 440; PH = H - TOP
    L = cover(FR + 'f01.png', 540, PH, 0.5, 0.0, 1.0); R = cover(FR + 'f11.png', 540, PH, 0.55, 0.3, 1.0)
    im = Image.new('RGBA', (W, H), ESP + (255,)); im.paste(L, (0, TOP)); im.paste(R, (540, TOP))
    im = scrim(im, 1000, 1350, 0, 235)
    d = ImageDraw.Draw(im); d.rectangle((537, TOP, 543, H), fill=WHITE + (255,))
    c = Capa()
    c.t(X, 270, '¿Plataforma 360', F('sora-800.ttf', 100), WHITE, large=True)
    c.t(X, 380, 'o Aero360?', F('sora-800.ttf', 100), CH, large=True)
    c.t(X, 1196, 'PLATAFORMA 360', F('montserrat-600.ttf', 22), WHITE, sp=5)
    c.t(X, 1254, 'Interior', F('sora-800.ttf', 50), WHITE, large=True)
    c.t(576, 1196, 'AERO360', F('montserrat-600.ttf', 22), WHITE, sp=5)
    c.t(576, 1254, 'Aire libre', F('sora-800.ttf', 50), WHITE, large=True)
    bg = im.copy(); im = c.draw(im)
    d = ImageDraw.Draw(im); cx, cy, r = 540, 880, 54
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CH + (255,))
    d.text((cx, cy + 2), 'VS', font=F('sora-800.ttf', 42), fill=ESP + (255,), anchor='mm')
    logo(im, W / 2, 62, 220)
    revisar('s1', bg, c); return im

# ---------- 2 · Plataforma 360
def s2():
    im = cover(FR + 'f01.png', W, H, 0.5, 0.30, 1.0)
    im = scrim(im, 0, 240, 190, 0); im = scrim(im, 600, 960, 0, 250)
    c = Capa()
    c.t(X, 806, 'PLATAFORMA 360', F('montserrat-600.ttf', 28), WHITE, sp=8)
    c.t(X, 912, 'Cada invitado,', F('sora-800.ttf', 84), WHITE, large=True)
    c.t(X, 1004, 'protagonista', F('sora-800.ttf', 84), CH, large=True)
    hechos = ['Hasta 4 adultos por video', 'Humo y burbujas', 'Tu video, al instante']
    for i, h in enumerate(hechos): c.t(X + 34, 1096 + i * 56, h, F('montserrat-400.ttf', 38), WHITE)
    bg = im.copy(); im = c.draw(im); d = ImageDraw.Draw(im)
    for i in range(3): punto(d, X + 8, 1083 + i * 56)
    logo(im, W / 2, 62, 220); revisar('s2', bg, c); return im

# ---------- 3 · Aero360
def s3():
    im = cover(FR + 'f09.png', W, H, 0.5, 0.35, 1.0)
    im = scrim(im, 0, 240, 190, 0); im = scrim(im, 600, 960, 0, 250)
    c = Capa()
    c.t(X, 806, 'AERO360', F('montserrat-600.ttf', 28), WHITE, sp=8)
    c.t(X, 912, 'La energía de', F('sora-800.ttf', 84), WHITE, large=True)
    c.t(X, 1004, 'todo el grupo', F('sora-800.ttf', 84), CH, large=True)
    hechos = ['Hasta 12 personas', 'Cámara desde arriba', 'Kit neón, humo y burbujas']
    for i, h in enumerate(hechos): c.t(X + 34, 1096 + i * 56, h, F('montserrat-400.ttf', 38), WHITE)
    bg = im.copy(); im = c.draw(im); d = ImageDraw.Draw(im)
    for i in range(3): punto(d, X + 8, 1083 + i * 56)
    logo(im, W / 2, 62, 220); revisar('s3', bg, c); return im

# ---------- 4 · tu lugar decide: dos tarjetas con foto
def s4():
    im = Image.new('RGBA', (W, H), ESP + (255,))
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = (207, 175, 116)
    yy = np.arange(H)[:, None] * np.ones((1, W)); g[..., 3] = (26 * np.clip(1 - yy / 900.0, 0, 1)).astype(np.uint8)
    im = Image.alpha_composite(im, Image.fromarray(g, 'RGBA'))
    for x, f, fx, fy, z in ((60, 'f02.png', 0.5, 0.4, 1.0), (570, 'f05.png', 0.5, 0.5, 1.7)):
        ph = cover(FR + f, 450, 640, fx, fy, z)
        m = Image.new('L', (450, 640), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 449, 639), radius=28, fill=255)
        im.paste(ph, (x, 330), m)
    c = Capa()
    c.t(X, 214, 'Tu lugar', F('sora-800.ttf', 92), WHITE, large=True)
    c.t(X + tw('Tu lugar ', F('sora-800.ttf', 92)), 214, 'decide', F('sora-800.ttf', 92), CH, large=True)
    c.t(60, 1040, 'Salón o suelo plano', F('montserrat-600.ttf', 34), WHITE)
    c.t(60, 1100, 'Plataforma 360', F('sora-800.ttf', 52), CH, large=True)
    c.t(570, 1040, 'Pasto o terreno irregular', F('montserrat-600.ttf', 34), WHITE)
    c.t(570, 1100, 'Aero360', F('sora-800.ttf', 52), CH, large=True)
    c.t(60, 1210, 'Al aire libre y en grupos grandes, la Aero360 se adapta mejor.', F('montserrat-400.ttf', 28), WHITE)
    bg = im.copy(); im = c.draw(im, shadow=False); logo(im, W / 2, 62, 220)
    revisar('s4', bg, c); return im

# ---------- 5 · los números
def s5():
    im = Image.new('RGBA', (W, H), ESP + (255,))
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = (207, 175, 116)
    yy = np.arange(H)[:, None] * np.ones((1, W)); g[..., 3] = (26 * np.clip(1 - yy / 900.0, 0, 1)).astype(np.uint8)
    im = Image.alpha_composite(im, Image.fromarray(g, 'RGBA'))
    c = Capa()
    c.t(X, 214, '¿CUÁNTOS SON?', F('montserrat-600.ttf', 30), CH, sp=8)
    c.t(X - 12, 572, '4', F('sora-800.ttf', 360), CH, large=True)
    c.t(380, 456, 'adultos', F('sora-800.ttf', 72), WHITE, large=True)
    c.t(380, 536, 'por video', F('sora-800.ttf', 72), WHITE, large=True)
    c.t(380, 590, 'Plataforma 360', F('montserrat-600.ttf', 32), WHITE)
    c.t(X - 12, 1086, '12', F('sora-800.ttf', 360), CH, large=True)
    c.t(500, 970, 'personas', F('sora-800.ttf', 72), WHITE, large=True)
    c.t(500, 1050, 'como máximo', F('sora-800.ttf', 72), WHITE, large=True)
    c.t(500, 1104, 'Aero360', F('montserrat-600.ttf', 32), WHITE)
    bg = im.copy(); im = c.draw(im, shadow=False); d = ImageDraw.Draw(im); d.line((X, 700, W - X, 700), fill=CH + (255,), width=3)
    logo(im, W / 2, 62, 220); revisar('s5', bg, c); return im

# ---------- 6 · cierre
def s6():
    im = cover(FR + 'f07.png', W, H, 0.5, 0.55, 1.0)
    im = im.convert('RGB').filter(ImageFilter.GaussianBlur(26)).convert('RGBA')
    im = Image.alpha_composite(im, Image.new('RGBA', (W, H), (12, 10, 9, 190)))
    c = Capa()
    c.t(X, 596, 'DEPENDE DE TU LUGAR', F('montserrat-600.ttf', 28), WHITE, sp=8)
    c.t(X, 704, 'Cuéntanos tu lugar', F('sora-800.ttf', 84), WHITE, large=True)
    c.t(X, 796, 'y tu *fecha*'.replace('*', ''), F('sora-800.ttf', 84), CH, large=True)
    c.t(X, 868, 'Te ayudamos a elegir.', F('montserrat-400.ttf', 38), WHITE)
    bg = im.copy(); im = c.draw(im); d = ImageDraw.Draw(im)
    txt = 'Escríbenos por WhatsApp'; f = F('montserrat-600.ttf', 40); w = tw(txt, f)
    d.rounded_rectangle((X, 940, X + w + 84, 1030), radius=45, fill=CH + (255,))
    d.text((X + 42, 985), txt, font=f, fill=ESP + (255,), anchor='lm')
    logo(im, W / 2, 62, 220)
    cc = Capa(); cc.items = c.items; revisar('s6', bg, cc); return im

if __name__ == '__main__':
    hoja = Image.new('RGB', (6 * 360 + 7 * 14, 450 + 28), (20, 18, 17))
    for i, fn in enumerate([s1, s2, s3, s4, s5, s6], 1):
        im = fn().convert('RGB'); im.save(OUT + f'carrusel-{i}.jpg', quality=95)
        hoja.paste(im.resize((360, 450), Image.LANCZOS), (14 + (i - 1) * 374, 14))
    hoja.save(OUT + 'hoja.png'); print('ok')

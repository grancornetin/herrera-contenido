"""Carrusel «¿Te casas en 2027? Así reservas tu fecha» · 6 láminas 1080x1350 · fotos reales del repo, sin montos.
Pasos según negocio/como-se-reserva-y-entrega.md: abono que se descuenta del total y saldo 48 h antes."""
import os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.environ.get('HERRERA_REPO', '/home/claude/herrera-contenido/')
EV = R + 'medios/eventos-reales/'; FD = R + 'medios/marca/fuentes/'; LOGO = R + 'medios/marca/logos/logo-herrera-blanco.png'
OUT = os.environ.get('SALIDA', 'reserva-2027'); os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1350; CH = (207, 175, 116); WHITE = (245, 240, 232); ESP = (27, 25, 24); X = 84; MAXW = W - 2 * X
F = lambda n, s: ImageFont.truetype(FD + n, s)
sora = lambda s: F('sora-800.ttf', s); mont = lambda s: F('montserrat-600.ttf', s)
_d = ImageDraw.Draw(Image.new('RGB', (4, 4))); tw = lambda t, f: _d.textlength(t, font=f)

# fotograma de la sesión de novios en Fotocabina para la última lámina
FR11 = OUT + '/_m11.png'
if not os.path.exists(FR11):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '3', '-i', R + 'medios/servicios/fotocabina/m11-fotocabina-extracto-de-sesion-novios.mp4', '-frames:v', '1', FR11], check=True)

def cover(path, fx=0.5, fy=0.5):
    im = Image.open(path).convert('RGB'); s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l = int((im.width - W) * fx); t = int((im.height - H) * fy); return im.crop((l, t, l + W, t + H)).convert('RGBA')

def scrim(im, y0, y1, a):
    arr = np.zeros((H, W, 4), np.uint8); arr[..., :3] = (12, 10, 9)
    t = np.clip((np.arange(H) - y0) / float(y1 - y0), 0, 1); t = t * t * (3 - 2 * t)
    al = a * t; al = np.maximum(al, np.clip((260 - np.arange(H)) / 160.0, 0, 1) * 90)   # sombra suave arriba para el logo
    arr[..., 3] = al[:, None].astype(np.uint8); return Image.alpha_composite(im, Image.fromarray(arr, 'RGBA'))

def wrap(txt, f, maxw=MAXW):
    out, line = [], ''
    for w in txt.split():
        p = (line + ' ' + w).strip()
        if tw(p, f) <= maxw: line = p
        else: out.append(line); line = w
    return out + [line]

def lamina(n, foto, fx, fy, kicker, titulo, cuerpo=None, pill=None, num=None, pagina=None):
    im = scrim(cover(foto, fx, fy), 560, 1010, 235)
    items = []; y = 1350 - 120
    fc = mont(32); body = []
    for l in (wrap(cuerpo, fc) if cuerpo else []): body.append(l)
    ft = sora(64 if len(titulo) > 21 else 76); tl = wrap(titulo, ft)
    # se arma de abajo hacia arriba
    if pill: items.append(('pill', pill, y - 76)); y -= 76 + 34
    for l in reversed(body): items.append(('t', l, y, fc, WHITE)); y -= 46
    if body: y -= 16
    for l in reversed(tl): items.append(('t', l, y, ft, WHITE)); y -= int(ft.size * 1.08)
    if kicker: y -= 6; items.append(('t', kicker, y, mont(30), CH)); y -= 50
    if num: items.append(('num', num, y))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for it in items:
        if it[0] == 't': sd.text((X, it[2]), it[1], font=it[3], fill=(0, 0, 0, 160), anchor='ls')
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
    for it in items:
        if it[0] == 't': d.text((X, it[2]), it[1], font=it[3], fill=it[4] + (255,), anchor='ls')
        elif it[0] == 'pill':
            f = mont(34); w = int(tw(it[1], f)) + 72; py = it[2]
            d.rounded_rectangle((X, py, X + w, py + 76), radius=38, fill=CH + (255,)); d.text((X + 36, py + 40), it[1], font=f, fill=ESP + (255,), anchor='lm')
        elif it[0] == 'num':
            cy = it[2] - 44; d.ellipse((X, cy - 44, X + 88, cy + 44), fill=CH + (255,)); d.text((X + 44, cy + 2), it[1], font=sora(48), fill=ESP + (255,), anchor='mm')
    lg = Image.open(LOGO).convert('RGBA'); lg = lg.crop(lg.getbbox()); w = 230; h = int(lg.height * w / lg.width)
    im.alpha_composite(lg.resize((w, h), Image.LANCZOS), (int(W / 2 - w / 2), 70))
    if pagina: d = ImageDraw.Draw(im); d.text((W - X, H - 60), pagina, font=mont(24), fill=WHITE + (200,), anchor='rs')
    im.convert('RGB').save(f'{OUT}/{n:02d}.jpg', quality=93)

lamina(1, EV + 'arco-hexagonal-novios.jpg', 0.5, 0.45, 'MATRIMONIOS 2027', '¿Te casas en 2027?', 'Así reservas tu fecha con nosotros, en 4 pasos.', pill='Desliza', pagina='1/6')
lamina(2, EV + 'plataforma-360-novia-ramo.jpg', 0.5, 0.35, 'PASO 1', 'Cuéntanos de tu matri', 'Fecha, comuna y cuántos invitados esperas. Con eso revisamos la disponibilidad.', num='1', pagina='2/6')
lamina(3, EV + 'cabina-inflable-novios-accesorios.jpg', 0.5, 0.3, 'PASO 2', 'Te ayudamos a elegir', 'Un servicio, un dúo de experiencias o un pack, según tus invitados.', num='2', pagina='3/6')
lamina(4, EV + 'eco-de-amor-telefono.jpg', 0.5, 0.3, 'PASO 3', 'Reservas con un abono', 'Se descuenta del total y deja tu fecha bloqueada.', num='3', pagina='4/6')
lamina(5, EV + 'cabina-360-invitada-camara.jpg', 0.5, 0.3, 'PASO 4', 'El saldo, 48 horas antes', 'Así el día de tu matri solo te preocupas de disfrutar.', num='4', pagina='5/6')
lamina(6, FR11, 0.5, 0.35, '¿YA TIENES FECHA?', 'Reserva tu fecha 2027', 'Cuéntanos tu fecha y te respondemos con disponibilidad.', pill='Escríbenos por WhatsApp', pagina='6/6')
print('ok')

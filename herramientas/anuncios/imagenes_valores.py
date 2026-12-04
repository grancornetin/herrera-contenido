# Imágenes de valores por servicio, listas para enviar por WhatsApp (1080x1350).
# Fuente de precios: precios/tarifario-vigente.md (si cambia una tarifa, se corrige ahí y aquí).
# Uso:  python3 imagenes_valores.py aero360   |   python3 imagenes_valores.py   (todas)
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

R = '/home/user/herrera-contenido/'
F = R + 'medios/marca/fuentes/'
OUT = R + 'piezas/semana-03/borradores/valores/'
TMP = '/tmp/claude-0/-home-user/2ea62d3f-2dea-5775-b17f-4084d978ddf6/scratchpad/valores_tmp/'
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
W, H = 1080, 1350
CH = (207, 175, 116); WHITE = (255, 255, 255); SOFT = (214, 216, 220)
MS = R + 'medios/servicios/'

def font(n, s): return ImageFont.truetype(F + n, s)

# nombre: (título, línea bajo el título, clip de fondo, segundo, filas [(etiqueta, precio)], nota extra)
SERV = {
 'aero360': ('Aero360', 'Video 360 desde arriba', MS + 'aero360/m03-aero-360-video-modelo.mp4', 3,
             [('1 hora', '$90.000'), ('2 horas', '$120.000'), ('3 horas', '$180.000'), ('Hora adicional', '$60.000')], None),
 'plataforma-360': ('Plataforma 360', 'Tu fiesta. En todos los ángulos.', MS + 'plataforma-360/m24-plataforma-360-pov-desde-afuera.mp4', 3,
             [('1 hora', '$90.000'), ('2 horas', '$120.000'), ('3 horas', '$180.000'), ('Hora adicional', '$60.000')], None),
 'fotocabina': ('Fotocabina', 'La fiesta se vive. La foto se lleva.', MS + 'fotocabina/m39-sesion-grupal-fotocabina-extraxto.mp4', 2,
             [('1 hora', '$120.000'), ('2 horas', '$160.000'), ('3 horas', '$230.000'), ('Hora adicional', '$70.000')], None),
 'punto-foto': ('Punto Foto', 'Tu rincón. Sus mejores recuerdos.', MS + 'punto-foto/m30-puntofoto-sesion-grupal.mp4', 3,
             [('1 hora', '$90.000'), ('2 horas', '$120.000'), ('3 horas', '$170.000'), ('Hora adicional', '$70.000')],
             'Hora adicional sujeta a disponibilidad de papel'),
 'eco-de-amor': ('Eco de Amor', 'Guarda la voz de tus seres queridos', MS + 'eco-de-amor/m09-eco-de-amor-en-accion.mp4', 4,
             [('1 hora', '$60.000'), ('2 horas', '$90.000'), ('3 horas', '$120.000'), ('Hora adicional', '$48.000')], None),

 'selfie-mirror': ('Selfie Mirror', 'El rincón donde todos quieren una foto', MS + 'selfie-mirror/m36-selfie-mirror-uso.mp4', 5,
             [('Evento completo', '$60.000')], 'El espejo se queda durante todo el evento'),
 'ceremonia': ('Ceremonia', 'Un marco para el gran sí', MS + 'ceremonia/m06-arco-hexagonal-spot-de-fotos.mp4', 2,
             [('Arco hexagonal', '$80.000'), ('Puertas de roble + arco', '$100.000')],
             'Instalación y retiro incluidos · Flores y decoración no incluidas'),
}

def fondo(clip, t):
    fr = TMP + 'fr.jpg'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(t), '-i', clip, '-frames:v', '1', fr], check=True)
    ph = ImageOps.fit(Image.open(fr).convert('RGB'), (W, H), method=Image.LANCZOS, centering=(0.5, 0.4))
    ph = ph.filter(ImageFilter.GaussianBlur(24))
    veil = Image.new('RGB', (W, H), (10, 11, 14))
    return Image.blend(ph, veil, 0.72).convert('RGBA')

def center(d, y, t, f, fill=WHITE):
    d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=fill)

def hacer(key):
    titulo, sub, clip, seg, filas, extra = SERV[key]
    im = fondo(clip, seg)
    logo = Image.open(R + 'medios/marca/logos/logo-herrera-blanco.png').convert('RGBA')
    lw = 230; lh = int(logo.height * lw / logo.width)
    im.alpha_composite(logo.resize((lw, lh)), ((W - lw) // 2, 70))
    d = ImageDraw.Draw(im)
    center(d, 215, 'Valores', font('sora-600.ttf', 44), CH)
    size = 104
    while d.textlength(titulo, font=font('sora-800.ttf', size)) > 900: size -= 4
    center(d, 270, titulo, font('sora-800.ttf', size))
    center(d, 270 + size + 24, sub, font('sora-600.ttf', 36), SOFT)
    # filas
    y0 = 560 if len(filas) > 2 else 640; alto = 120; gap = 22
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for i in range(len(filas)):
        y = y0 + i * (alto + gap)
        od.rounded_rectangle((90, y, W - 90, y + alto), radius=26, fill=(255, 255, 255, 30), outline=(207, 175, 116, 140), width=2)
    im = Image.alpha_composite(im, ov); d = ImageDraw.Draw(im)
    for i, (et, pr) in enumerate(filas):
        y = y0 + i * (alto + gap)
        adic = et.startswith('Hora adicional')
        fs = 46 if len(et) < 18 else 38
        d.text((130, y + 30 + (46 - fs) // 2), et, font=font('sora-600.ttf', fs), fill=CH if adic else WHITE)
        f = font('sora-800.ttf', 58); w = d.textlength(pr, font=f)
        d.text((W - 130 - w, y + 24), pr, font=f, fill=CH if adic else WHITE)
    yb = y0 + len(filas) * (alto + gap) + 8
    pie = ['Valores netos en pesos chilenos, más traslado.',
           'Empresas con boleta o factura: + IVA.',
           'Reservas con abono de $25.000, que se descuenta del total.']
    if key in ('selfie-mirror', 'ceremonia'): pie[0] = 'Valor por evento, neto en pesos chilenos, más traslado.'
    if extra: pie.insert(0, extra)
    for k, t in enumerate(pie):
        center(d, yb + k * 40, t, font('sora-600.ttf', 28), SOFT)
    p = OUT + f'valores-{key}.png'
    im.convert('RGB').save(p, optimize=True); print(p)

if __name__ == '__main__':
    for k in (sys.argv[1:] or list(SERV)): hacer(k)

"""Borrador de la tira de Fotocabina (5x15 cm a 300 dpi). Correr desde la raíz del repo."""
from PIL import Image, ImageDraw, ImageFont, ImageOps

D = 'piezas/semana-04/borradores/fotocabina-ugc'
F = 'medios/marca/fuentes/'
R = 'medios/referencias-stories/01-fotocabina/'
FOTOS = [('c3-img-6060-20251109-002530.jpg', (0.5, 0.5), 1.0),
         ('c3-img-6361-20251122-235448.jpg', (0.34, 0.6), 1.3),
         ('c3-img-6062-20251109-002620.jpg', (0.5, 0.5), 1.0)]
AMARILLO = (250, 186, 0)

def font(n, s):
    return ImageFont.truetype(F + n, s)

def foto(nombre, centro, zoom):
    im = ImageOps.exif_transpose(Image.open(R + nombre)).convert('RGB')
    w, h = im.size
    cw, ch = w / zoom, h / zoom
    x = min(max(centro[0] * w - cw / 2, 0), w - cw)
    y = min(max(centro[1] * h - ch / 2, 0), h - ch)
    return im.crop((int(x), int(y), int(x + cw), int(y + ch))).resize((540, 360), Image.LANCZOS)

def texto(d, y, t, f, color):
    d.text((300, y), t, font=f, fill=color, anchor='mm')

def tira(fondo, tinta, logo):
    c = Image.new('RGB', (600, 1800), fondo)
    for i, f in enumerate(FOTOS):
        c.paste(foto(*f), (30, 30 + i * 384))
    d = ImageDraw.Draw(c)
    texto(d, 1262, 'TU EVENTO', font('sora-800.ttf', 74), tinta)
    d.rectangle((240, 1318, 360, 1326), fill=AMARILLO)
    texto(d, 1376, 'La fiesta se vive.', font('montserrat-600.ttf', 36), tinta)
    texto(d, 1424, 'La foto se lleva.', font('montserrat-600.ttf', 36), tinta)
    lg = Image.open('medios/marca/logos/' + logo).convert('RGBA')
    lg = lg.crop(lg.getchannel('A').getbbox())
    lg.thumbnail((300, 210), Image.LANCZOS)
    c.paste(lg, (300 - lg.width // 2, 1545), lg)
    texto(d, 1748, '@herrera.producciones', font('montserrat-400.ttf', 26), tinta)
    return c

a = tira('white', (20, 20, 20), 'logo-herrera-negro.png')
b = tira((14, 14, 14), (255, 255, 255), 'logo-herrera-blanco.png')
for n, t in (('a-blanca', a), ('b-negra', b)):
    t.save(f'{D}/tira-{n}.png', dpi=(300, 300))
    hoja = Image.new('RGB', (1200, 1800), 'white')   # hoja 10x15 cm: dos tiras
    hoja.paste(t, (0, 0)); hoja.paste(t, (600, 0))
    hoja.save(f'{D}/imprimir-10x15-{n}.jpg', quality=95, dpi=(300, 300))
vista = Image.new('RGB', (1380, 1900), (190, 190, 190))
vista.paste(a, (60, 50)); vista.paste(b, (720, 50))
vista.save(f'{D}/vista-las-dos-opciones.jpg', quality=92)

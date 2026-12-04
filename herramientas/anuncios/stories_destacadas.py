# Stories 1080x1920 para las DESTACADAS del perfil (Reseñas, Packs, Cómo reservar) + portadas de destacadas. 3-dic-2026.
# Sin precios (regla: nunca en destacadas), sin urgencia, sin números de teléfono (CTA único: «Escríbenos por WhatsApp»).
# Uso: python3 stories_destacadas.py   -> deja los PNG en piezas/semana-03/borradores/stories/
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

R = '/home/user/herrera-contenido/'
F = R + 'medios/marca/fuentes/'
OUT = R + 'piezas/semana-03/borradores/stories/'
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
CH = (207, 175, 116)          # champagne de marca
BG1, BG2 = (14, 15, 19), (28, 29, 35)
WHITE = (255, 255, 255)
SOFT = (255, 255, 255, 190)
SAFE_TOP, SAFE_BOT = 270, 1580  # fuera de esto, Instagram tapa con su interfaz

def font(name, size): return ImageFont.truetype(F + name, size)

FOTO = None      # ruta de una foto real para el fondo (difuminada + oscurecida); None = negro liso
OSCURO = 0.66    # cuánto se oscurece la foto (0 = nada, 1 = negro)
BLUR = 26        # difuminado

def base():
    if FOTO:
        ph = ImageOps.fit(Image.open(FOTO).convert('RGB'), (W, H), method=Image.LANCZOS, centering=(0.5, 0.45))
        ph = ph.filter(ImageFilter.GaussianBlur(BLUR))
        veil = Image.new('RGB', (W, H), (10, 11, 14))
        im = Image.blend(ph, veil, OSCURO).convert('RGBA')   # solo difumina y oscurece: no cambia el color de la foto
    else:
        im = Image.new('RGB', (W, H), BG1)
        d = ImageDraw.Draw(im)
        for y in range(H):  # degradado suave arriba->abajo
            t = y / H
            d.line([(0, y), (W, y)], fill=tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3)))
        im = im.convert('RGBA')
    logo = Image.open(R + 'medios/marca/logos/logo-herrera-blanco.png').convert('RGBA')
    lw = 230; lh = int(logo.height * lw / logo.width)
    logo = logo.resize((lw, lh))
    im.alpha_composite(logo, ((W - lw) // 2, 150))
    return im

def wrap(d, text, f, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    if cur: lines.append(cur)
    return lines

def center(d, y, text, f, fill=WHITE):
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)

def rich_center(d, y, text, f, fill=WHITE, hi=CH):
    """*palabra* va en champagne."""
    parts = [(p, i % 2) for i, p in enumerate(text.split('*')) if p]
    w = sum(d.textlength(p, font=f) for p, _ in parts); x = (W - w) / 2
    for p, h in parts:
        d.text((x, y), p, font=f, fill=hi if h else fill); x += d.textlength(p, font=f)

def line_gold(d, y, half=90):
    d.line([(W // 2 - half, y), (W // 2 + half, y)], fill=CH, width=4)

def footer(d, text='Escríbenos por WhatsApp'):
    center(d, SAFE_BOT - 70, text, font('sora-700.ttf', 44), CH)

# ------------------------------------------------------------------ RESEÑAS (textos tal cual los escribió cada cliente)
RESENAS = {
    'Karen M.': 'Excelente servicio, responsable con los horarios y muy amables en cuanto al trato con los invitados.',
    'Liliana H.': 'Muy buen servicio, 100 % recomendables! Muy responsables y cordiales. Felicitaciones a todo el equipo de la productora!!',
    'Juan Carlos F.': 'Servicio muy profesional, 100 % confiable se recomienda ya que la experiencia es única y queda un lindo recuerdo para el momento mágico que uno quiere atesorar, se agradece el profesionalismo un abrazo y nuevamente muchas gracias.',
    'Fernanda P.': 'Excelente servicio, 100% recomendable. No nada que decir me encanto',
    'Aaron L.': 'Amables puntuales excelente atencion',
    'Estefania G.': 'Todo muy lindo muy ordenado los invitados quedaron muy contentos muchas gracias por haber formado de esta tarde especial se los agradezco mucho',
    'Pamela U.': 'Responsables , amables y preocupados, 100% recomendables!!!',
    'Robert P.': 'Excelente servicio 100 % recomendable',
}
GRUPOS = [['Liliana H.', 'Pamela U.'], ['Juan Carlos F.'], ['Karen M.', 'Aaron L.'], ['Estefania G.'], ['Fernanda P.', 'Robert P.']]

def resena_frame(path, names):
    im = base(); d = ImageDraw.Draw(im, 'RGBA')
    size = 50 if len(names) == 2 else 52
    ft = font('montserrat-600.ttf', size); fn = font('sora-700.ttf', 40); fq = font('sora-800.ttf', 120)
    blocks = []
    for n in names:
        lines = wrap(d, '“' + RESENAS[n] + '”', ft, 800)
        blocks.append((n, lines, len(lines) * (size + 14) + 150))
    gap = 50; total = sum(b[2] for b in blocks) + gap * (len(blocks) - 1)
    y = SAFE_TOP + (SAFE_BOT - 120 - SAFE_TOP - total) / 2 + 60
    assert total <= SAFE_BOT - 120 - SAFE_TOP, (names, total)
    for n, lines, h in blocks:
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).rounded_rectangle([90, y, W - 90, y + h], radius=36, fill=(255, 255, 255, 22), outline=CH + (170,), width=3)
        im.alpha_composite(ov); d = ImageDraw.Draw(im)
        yy = y + 38
        for l in lines: d.text((140, yy), l, font=ft, fill=WHITE); yy += size + 14
        d.text((140, y + h - 80), n, font=fn, fill=CH)
        y += h + gap
    footer(d, 'Escríbenos por WhatsApp')
    im.convert('RGB').save(path)

def resena_portada(path):
    im = base(); d = ImageDraw.Draw(im, 'RGBA')
    center(d, 640, 'Lo que dicen', font('sora-800.ttf', 100))
    rich_center(d, 770, '*nuestros clientes*', font('sora-800.ttf', 100))
    line_gold(d, 960)
    center(d, 1010, 'Reseñas reales de quienes', font('sora-600.ttf', 46), SOFT)
    center(d, 1075, 'ya vivieron la experiencia', font('sora-600.ttf', 46), SOFT)
    im.convert('RGB').save(path)

# ------------------------------------------------------------------ PACKS (según tipo de evento; sin precios ni horas sueltas)
PACKS = [
    ('Matrimonios', [('Menos de 90 invitados', 'Un servicio a tu elección'),
                     ('De 90 a 120', 'Pack Estrella|Fotocabina + Plataforma 360 + Selfie Mirror'),
                     ('Más de 120', 'Todo Incluido|Pack Estrella + Eco de Amor')], 'Mínimo 2 horas de servicio'),
    ('Cumpleaños y baby shower', [('Infantiles o con rincón decorado', 'Punto Foto'),
                                  ('15 y 18 años', 'Fotocabina + Plataforma 360'),
                                  ('Para llevarse fotos impresas', 'Fotocabina')], None),
    ('Graduaciones y galas', [('Graduación', 'Pack Estrella'),
                              ('Licenciatura', 'Punto Foto'),
                              ('Gala', 'Selfie Mirror + Plataforma 360')], None),
    ('Empresas', [('Más de 50 personas', 'Plataforma 360 + Fotocabina'),
                  ('Activación de marca', 'Punto Foto con tu logo en la tira'),
                  ('Aniversarios', 'Fotocabina + Aero360|y Selfie Mirror')], None),
]

def pack_frame(path, titulo, filas, nota):
    im = base(); d = ImageDraw.Draw(im, 'RGBA')
    ftit = font('sora-800.ttf', 82)
    s = 82
    while d.textlength(titulo, font=ftit) > 880: s -= 4; ftit = font('sora-800.ttf', s)
    center(d, 350, 'Recomendado para', font('sora-600.ttf', 40), SOFT)
    rich_center(d, 410, '*' + titulo + '*', ftit)
    line_gold(d, 530)
    fq = font('sora-600.ttf', 40); fa = font('sora-800.ttf', 54); fs = font('montserrat-600.ttf', 36)
    y = 660
    for q, a in filas:
        center(d, y, q, fq, CH); y += 66
        if '|' in a:
            t, sub = a.split('|')
            center(d, y, t, fa); y += 72
            for l in wrap(d, sub, fs, 860): center(d, y, l, fs, SOFT); y += 46
        else:
            lines = wrap(d, a, fa, 990)
            for l in lines: center(d, y, l, fa); y += 72
        y += 96
    if nota: center(d, SAFE_BOT - 150, nota, font('sora-600.ttf', 40), SOFT)
    footer(d, 'Cuéntanos tu evento por WhatsApp')
    im.convert('RGB').save(path)

def pack_portada(path):
    im = base(); d = ImageDraw.Draw(im, 'RGBA')
    center(d, 640, '¿Qué va con', font('sora-800.ttf', 100))
    rich_center(d, 770, 'tu *evento*?', font('sora-800.ttf', 100))
    line_gold(d, 960)
    center(d, 1010, 'Te recomendamos según el tipo', font('sora-600.ttf', 44), SOFT)
    center(d, 1070, 'de evento y cuántos invitados', font('sora-600.ttf', 44), SOFT)
    im.convert('RGB').save(path)

# ------------------------------------------------------------------ CÓMO RESERVAR (abono $25.000, confirmado por el dueño 3-dic)
def reservar(path):
    im = base(); d = ImageDraw.Draw(im, 'RGBA')
    center(d, 340, 'Reservar tu fecha es', font('sora-800.ttf', 72))
    rich_center(d, 430, '*más simple de lo que parece*', font('sora-800.ttf', 56))
    line_gold(d, 540)
    pasos = [('1', 'Nos escribes por WhatsApp', 'Tipo de evento, fecha y comuna'),
             ('2', 'Confirmamos tu fecha', 'Revisamos disponibilidad y horario'),
             ('3', 'Abonas $25.000', 'Reserva tu fecha, se descuenta del total'),
             ('4', 'Pagas el saldo', '48 horas antes de tu evento')]
    y = 620; fnum = font('sora-800.ttf', 56); ft = font('sora-700.ttf', 46); fs = font('montserrat-600.ttf', 36)
    for n, t, s in pasos:
        d.ellipse([110, y, 200, y + 90], fill=CH)
        d.text((155 - d.textlength(n, font=fnum) / 2, y + 12), n, font=fnum, fill=(20, 20, 24))
        d.text((240, y - 4), t, font=ft, fill=WHITE)
        d.text((240, y + 56), s, font=fs, fill=SOFT)
        y += 215
    footer(d, 'Escríbenos por WhatsApp')
    im.convert('RGB').save(path)

# ------------------------------------------------------------------ PORTADAS de destacadas (el círculo de IG recorta al centro)
def portada_dest(path, palabra):
    im = Image.new('RGB', (W, H), BG1); d = ImageDraw.Draw(im, 'RGBA')
    cx, cy, r = W // 2, H // 2, 330
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=CH, width=10)
    f = font('sora-800.ttf', 110); s = 110
    while d.textlength(palabra, font=f) > 2 * r - 90: s -= 4; f = font('sora-800.ttf', s)
    d.text((cx - d.textlength(palabra, font=f) / 2, cy - s * 0.62), palabra, font=f, fill=CH)
    im.save(path)

if __name__ == '__main__':
    resena_portada(OUT + 'resenas-0-portada.png')
    for i, g in enumerate(GRUPOS, 1): resena_frame(OUT + f'resenas-{i}.png', g)
    pack_portada(OUT + 'packs-0-portada.png')
    for i, (t, f, n) in enumerate(PACKS, 1): pack_frame(OUT + f'packs-{i}.png', t, f, n)
    reservar(OUT + 'reservar-1-pasos.png')
    for p in ['Reseñas', 'Packs', 'Reservar', 'Servicios', 'Eventos']:
        portada_dest(OUT + f'destacada-{p.lower()}.png', p)
    print('listo', sorted(os.listdir(OUT)))

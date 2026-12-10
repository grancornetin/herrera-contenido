"""Láminas 2 a 6 en el estilo aprobado (texto grande sobre el clip, pastillas)."""
import subprocess, os
import numpy as np
from PIL import Image, ImageDraw
src = open('carrusel.py').read(); src = src[:src.index('# ---------- 1 · gancho')]
g = {}; exec(compile(src, 'h', 'exec'), g)
F, tw, scrim, Capa, logo, revisar = (g[k] for k in ('F','tw','scrim','Capa','logo','revisar'))
W, H, CH, WHITE, ESP, X = g['W'], g['H'], g['CH'], g['WHITE'], g['ESP'], g['X']
M = '/home/user/herrera-contenido/medios/servicios/'
CLIP = {'m40': M+'plataforma-360/m40-plataforma-360-invitada-con-ramo.mp4', 'm26': M+'plataforma-360/m26-plataforma-360-pov-final-2.mp4', 'm27': M+'plataforma-360/m27-plataforma-360-pov-final.mp4',
        'a03': M+'aero360/m03-aero-360-video-modelo.mp4', 'a01': M+'aero360/m01-aero-360-antes-vs-despues.mp4', 'a02': M+'aero360/m02-aero-360-pov-interno-externo.mp4'}
os.makedirs('lc', exist_ok=True); DUR = 4.5
sora = lambda s: F('sora-800.ttf', s); mont = lambda s: F('montserrat-600.ttf', s)
T = lambda: Image.new('RGBA', (W, H), (0, 0, 0, 0))
def pill(d, x, y, txt, f, pad=20, fill=(27, 25, 24, 225), col=WHITE):
    w = int(tw(txt, f)) + pad * 2; d.rounded_rectangle((x, y, x + w, y + 62), radius=31, fill=fill); d.text((x + pad, y + 32), txt, font=f, fill=col + (255,), anchor='lm'); return w
def fit(a, b):
    n = 96
    while n > 60 and max(tw(a, sora(n)), tw(b, sora(n))) > 912: n -= 2
    return n
def lamina(n, clip, ini, l1, l2, pills, kick=None, fy=.35, cta=False, blur=False, dimv=46, bot=160):
    base = Image.new('RGBA', (W, H), (10, 9, 8, dimv)); base = scrim(scrim(base, 0, 130, 110, 0), 850, 985, 0, bot)
    o = 30 if kick else 0
    c = Capa()
    if kick: c.t(X, 1044, kick, mont(30), CH, sp=8)
    c.t(X, 1098 + o, l1, sora(fit(l1, l2)), WHITE, large=True)
    c.t(X, 1196 + o, l2, sora(fit(l1, l2)), WHITE, large=True)
    if pills: c.t(X, 1262 + o, '   ·   '.join(pills), mont(28), WHITE)
    im = c.draw(base.copy()); d = ImageDraw.Draw(im); x = X
    if cta:
        f = mont(30); tx = 'Escríbenos por WhatsApp'; w = int(tw(tx, f)) + 80
        d.rounded_rectangle((X, 1236, X + w, 1316), radius=40, fill=CH + (255,)); d.text((X + 40, 1276), tx, font=f, fill=ESP + (255,), anchor='lm')
    logo(im, W / 2, 52, 200); out = f'lc/lamina-{n}'; im.save(out + '.png')
    vf = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})/2:(ih-{H})*{fy},fps=30,setsar=1' + (',boxblur=22:3' if blur else '')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(ini), '-t', str(DUR), '-i', CLIP[clip], '-loop', '1', '-t', str(DUR), '-i', out + '.png',
        '-filter_complex', f'[0:v]{vf}[a];[a][1:v]overlay=0:0:format=auto,format=yuv420p[o]', '-map', '[o]', '-t', str(DUR), '-an', '-c:v', 'libx264', '-crf', '19', '-movflags', '+faststart', out + '.mp4'], check=True)
    peor = 99
    for t in (0.3, 2.0, 4.0):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(ini + t), '-i', CLIP[clip], '-frames:v', '1', '-vf', vf, 'lc/raw.png'], check=True)
        bg = Image.alpha_composite(Image.open('lc/raw.png').convert('RGBA'), base)
        import io, contextlib
        b = io.StringIO()
        with contextlib.redirect_stdout(b): revisar('x', bg, c)
        peor = min(peor, float(b.getvalue().split('contraste ')[1].split()[0]))
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '2', '-i', out + '.mp4', '-frames:v', '1', out + '.jpg'], check=True)
    print(n, 'contraste mínimo', peor)
lamina(2, 'm40', 0.3, 'Lo esencial', 'viene en las dos', ['Video al instante', 'Humo y burbujas', 'Iluminación incluida'])
lamina(3, 'm26', 1.0, 'Cada invitado,', 'protagonista', ['Hasta 4 adultos por video', 'Ideal para salones'], kick='PLATAFORMA 360')
lamina(4, 'a03', 5.0, 'Más gente,', 'cualquier suelo', ['Hasta 12 personas', 'Aire libre', 'Terreno irregular'], kick='AERO360', fy=.3)
lamina(5, 'a01', 0.0, 'Las dos, 3 × 3 m', 'Aero360, 3 m de alto', ['Mide tu lugar antes de elegir'], kick='EL ESPACIO', fy=.4)
lamina(6, 'a02', 3.5, 'Cuéntanos tu lugar', 'y tu fecha', [], cta=True, blur=True, dimv=120, bot=190)

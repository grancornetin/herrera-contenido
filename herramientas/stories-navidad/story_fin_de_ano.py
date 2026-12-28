"""Story jue 31-dic · «Gracias por este 2026» · video 9:16 con clips de eventos de 2026 elegidos por el dueño (28-dic).
Pantalla completa, fundidos de 0,3 s, música, sin repetir clips. M18 queda fuera porque se reconocen caras de niños."""
import os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.environ.get('HERRERA_REPO', '/home/claude/herrera-contenido/')
C26 = os.environ.get('HERRERA_CLIPS_2026', '/mnt/project-files/herrera-producciones/clips-2026/')
PF = R + 'medios/servicios/punto-foto/'
FD = R + 'medios/marca/fuentes/'; LOGO = R + 'medios/marca/logos/logo-herrera-blanco.png'
MUSICA = R + 'herramientas/anuncios/musica-disco-funk.mp3'
W, H = 1080, 1920; CH = (207, 175, 116); WHITE = (245, 240, 232); X = 84; BEAT = 0.48; XS = 0.3
SALIDA = os.environ.get('SALIDA', 'story-fin-de-ano-v1.mp4')
F = lambda n, s: ImageFont.truetype(FD + n, s)
sora = lambda s: F('sora-800.ttf', s); mont = lambda s: F('montserrat-600.ttf', s)
CLIPS = [  # (archivo, inicio s, golpes, paneo)
    (C26 + '027_1796427109.mp4', 3.0, 4, False),
    (C26 + 'IMG_4489.mov', 2.0, 4, False),
    (PF + 'm30-puntofoto-sesion-grupal.mp4', 3.0, 4, False),
    (C26 + 'IMG_4446.mov', 1.0, 4, False),
    (PF + 'm17-gif-punto-foto-v2.mp4', 0.0, 4, True),
    (C26 + 'IMG_4486.mov', 3.0, 4, False),
    (C26 + 'IMG_4455.mov', 0.5, 4, False),
    (C26 + 'IMG_4451.mov', 2.0, 4, False),
]
def clip(src, ini, dur, out, paneo):
    if paneo:   # horizontal: escala a 1920 de alto y recorre el grupo de izquierda a derecha, sin franjas
        vf = (f"scale=-2:{H},crop={W}:{H}:x='(iw-{W})*0.25+(iw-{W})*0.5*t/{dur:.3f}':y=0,fps=30,setsar=1,format=yuv420p")
    else:
        vf = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,format=yuv420p'
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', str(ini), '-t', f'{dur:.3f}', '-i', src, '-vf', vf,
                    '-an', '-c:v', 'libx264', '-crf', '18', '-r', '30', out], check=True)
partes, durs = [], []
for i, (src, ini, g, pan) in enumerate(CLIPS):
    d = g * BEAT; durs.append(d); p = f'p{i}.mp4'; clip(src, ini, d + XS, p, pan); partes.append(p)
inp = []; [inp.extend(['-i', p]) for p in partes]
fc = []; t = 0.0; prev = '0:v'
for i in range(1, len(partes)):
    t += durs[i - 1]; fc.append(f'[{prev}][{i}:v]xfade=transition=fade:duration={XS}:offset={t - XS * 0:.3f}[x{i}]'); prev = f'x{i}'
total = sum(durs) + XS
# capa de texto fija
y = np.arange(H, dtype=float); a = np.clip((y - 980) / 420.0, 0, 1); a = a * a * (3 - 2 * a) * 215
a = np.maximum(a, np.clip((430 - y) / 260.0, 0, 1) * 110)
arr = np.zeros((H, W, 4), np.uint8); arr[..., :3] = (12, 10, 9); arr[..., 3] = a[:, None].astype(np.uint8)
im = Image.fromarray(arr, 'RGBA')
textos = [(1250, 'DE PARTE DE TODO EL EQUIPO', mont(32), CH), (1352, 'Gracias por este 2026', sora(84), WHITE),
          (1432, 'Fueron muchas celebraciones juntos.', mont(38), WHITE), (1508, 'Nos vemos en 2027.', mont(38), CH)]
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
for yy, tx, f, c in textos: sd.text((X, yy), tx, font=f, fill=(0, 0, 0, 170), anchor='ls')
im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
for yy, tx, f, c in textos: d.text((X, yy), tx, font=f, fill=c + (255,), anchor='ls')
lg = Image.open(LOGO).convert('RGBA'); lg = lg.crop(lg.getbbox()); w = 280; h = int(lg.height * w / lg.width)
im.alpha_composite(lg.resize((w, h), Image.LANCZOS), (int(W / 2 - w / 2), 270)); im.save('capa.png')
fc.append(f'[{prev}][{len(partes)}:v]overlay=0:0:format=auto,format=yuv420p[v]')
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', *inp, '-loop', '1', '-t', f'{total:.3f}', '-i', 'capa.png', '-i', MUSICA,
                '-filter_complex', ';'.join(fc) + f';[{len(partes)+1}:a]atrim=0:{total:.3f},afade=t=out:st={total - 1.2:.3f}:d=1.2[a]',
                '-map', '[v]', '-map', '[a]', '-t', f'{total:.3f}', '-c:v', 'libx264', '-crf', '18', '-r', '30', '-c:a', 'aac', '-b:a', '192k',
                '-movflags', '+faststart', SALIDA], check=True)
print('duración', total)

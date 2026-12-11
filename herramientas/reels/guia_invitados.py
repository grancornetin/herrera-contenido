"""Reel sáb 19-dic · «¿Cuántos servicios según tus invitados?» · estilo texto grande sobre el clip (como el reel 360/Aero del 10-dic)."""
import subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = os.environ.get('HERRERA_REPO', '/home/claude/herrera-contenido/')
M = R + 'medios/servicios/'
FD = R + 'medios/marca/fuentes/'
LOGO = R + 'medios/marca/logos/logo-herrera-blanco.png'
MUSICA = R + 'herramientas/anuncios/musica-disco-funk.mp3'
W, H = 1080, 1920
CH = (207, 175, 116); WHITE = (245, 240, 232); ESP = (27, 25, 24); X = 84
BEAT = 0.48
C = {
    'm39': 'fotocabina/m39-sesion-grupal-fotocabina-extraxto.mp4',
    'm13': 'fotocabina/m13-fotocabina-sesion-grupal-v1.mp4',
    'm19': 'fotocabina/m19-grupo-fotocabina.mp4',
    'm24': 'plataforma-360/m24-plataforma-360-pov-desde-afuera.mp4',
    'm40': 'plataforma-360/m40-plataforma-360-invitada-con-ramo.mp4',
    'm36': 'selfie-mirror/m36-selfie-mirror-uso.mp4',
    'm09': 'eco-de-amor/m09-eco-de-amor-en-accion.mp4',
    'm27': 'plataforma-360/m27-plataforma-360-pov-final.mp4',
    'm35': 'selfie-mirror/m35-selfie-mirror-registro-propio.mp4',
}
F = lambda n, s: ImageFont.truetype(FD + n, s)
sora = lambda s: F('sora-800.ttf', s); mont = lambda s: F('montserrat-600.ttf', s)
_d = ImageDraw.Draw(Image.new('RGB', (4, 4)))
tw = lambda t, f: _d.textlength(t, font=f)

def banda(y0, y1, a, base=40):
    arr = np.zeros((H, W, 4), np.uint8); arr[..., 0] = 12; arr[..., 1] = 10; arr[..., 2] = 9
    y = np.arange(H, dtype=float); t = np.clip((y - y0) / float(y1 - y0), 0, 1); t = t * t * (3 - 2 * t)
    al = base + (a - base) * t
    al = np.maximum(al, np.clip((300 - y) / 300.0, 0, 1) * 120)   # sombra arriba para el logo
    arr[..., 3] = al[:, None].astype(np.uint8); return Image.fromarray(arr, 'RGBA')

def capa(textos, pill=None, y0=820, y1=1140, a=215, lineas=None):
    im = banda(y0, y1, a)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for x, y, t, f, c in textos: sd.text((x, y), t, font=f, fill=(0, 0, 0, 150), anchor='ls')
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(11)))
    d = ImageDraw.Draw(im)
    for x, y, t, f, c in textos: d.text((x, y), t, font=f, fill=c + (255,), anchor='ls')
    if lineas:
        for l in lineas: d.rectangle(l, fill=WHITE + (255,))
    if pill:
        txt, py = pill; f = mont(34); w = int(tw(txt, f)) + 72
        d.rounded_rectangle((X, py, X + w, py + 76), radius=38, fill=CH + (255,)); d.text((X + 36, py + 40), txt, font=f, fill=ESP + (255,), anchor='lm')
    lg = Image.open(LOGO).convert('RGBA'); lg = lg.crop(lg.getbbox()); w = 280; h = int(lg.height * w / lg.width)
    im.alpha_composite(lg.resize((w, h), Image.LANCZOS), (int(W / 2 - w / 2), 150))
    return im


XF = 0.4    # fundido entre tramos
XS = 0.3    # fundido entre clips dentro de un tramo

def clip(c, ini, dur, out, blur=False):
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', str(ini), '-t', str(dur), '-i', M + C[c],
                    '-vf', f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1' + (',boxblur=24:3' if blur else '') + ',format=yuv420p',
                    '-an', '-c:v', 'libx264', '-crf', '18', '-r', '30', out], check=True)

def fundir(archivos, durs, xf, out):
    """Une clips con fundido: cada clip dura durs[i] + xf (salvo el último) para que el corte caiga en el golpe."""
    if len(archivos) == 1:
        os.replace(archivos[0], out); return
    inp = []
    for a in archivos: inp += ['-i', a]
    fc = []; t = 0.0; prev = '0:v'
    for i in range(1, len(archivos)):
        t += durs[i - 1]
        fc.append(f'[{prev}][{i}:v]xfade=transition=fade:duration={xf}:offset={t:.3f}[x{i}]'); prev = f'x{i}'
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', f'[{prev}]',
                    '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', out], check=True)

def tramo(n, clips, png, extra_final, blur=False):
    """clips: [(clave, inicio, golpes)] a pantalla completa, uno tras otro con fundido; texto fijo encima."""
    durs = [g * BEAT for _, _, g in clips]
    partes = []
    for i, (c, ini, g) in enumerate(clips):
        d = durs[i] + (XS if i < len(clips) - 1 else 0) + extra_final * (i == len(clips) - 1)
        p = f't{n}_{i}.mp4'; clip(c, ini, d, p, blur); partes.append(p)
    fundir(partes, durs, XS, f't{n}_base.mp4')
    total = sum(durs) + extra_final
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', f't{n}_base.mp4', '-loop', '1', '-t', f'{total:.3f}', '-i', png,
                    '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[o]', '-map', '[o]', '-t', f'{total:.3f}',
                    '-an', '-c:v', 'libx264', '-crf', '18', '-r', '30', f'tramo{n}.mp4'], check=True)
    return f'tramo{n}.mp4', sum(durs)

T60_90 = os.environ.get('T60_90', 'Un dúo de experiencias')
plan = [
    ([(X, 1050, 'MATRIMONIOS', mont(30), CH), (X, 1160, '¿Cuántos servicios', sora(88), WHITE), (X, 1258, 'necesita tu matri?', sora(88), WHITE)],
     dict(pill=('Depende de tus invitados', 1310)), [('m40', 0.0, 6)]),
    ([(X, 1050, 'MENOS DE 60 INVITADOS', mont(30), CH), (X, 1160, 'Con un servicio', sora(88), WHITE), (X, 1258, 'basta', sora(88), WHITE),
      (X, 1330, 'Fotocabina, Punto Foto o Plataforma 360', mont(30), WHITE)], {}, [('m13', 1.5, 6)]),
    ([(X, 1050, 'DE 60 A 90 INVITADOS', mont(30), CH), (X, 1160, T60_90.split(' de ')[0] if ' de ' in T60_90 else T60_90, sora(88), WHITE),
      (X, 1258, ('de ' + T60_90.split(' de ', 1)[1]) if ' de ' in T60_90 else '', sora(88), WHITE)], {}, [('m19', 1.0, 3), ('m24', 4.0, 3)]),
    ([(X, 1050, 'DE 90 A 120 INVITADOS', mont(30), CH), (X, 1160, 'Un dúo o el', sora(88), WHITE), (X, 1258, 'Pack Estrella', sora(88), WHITE),
      (X, 1330, 'Fotocabina, Plataforma 360 y Selfie Mirror', mont(30), WHITE)], {}, [('m39', 6.0, 3), ('m27', 2.0, 3), ('m35', 1.0, 3)]),
    ([(X, 1050, 'MÁS DE 120 INVITADOS', mont(30), CH), (X, 1160, 'Todo Incluido', sora(88), WHITE),
      (X, 1232, 'Fotos, videos, selfies y mensajes de voz', mont(30), WHITE)], {}, [('m12', 2.4, 3), ('m24', 6.5, 3), ('m35', 4.0, 3), ('m09', 2.0, 3)]),
    ([(X, 1180, 'Cuéntanos cuántos', sora(80), WHITE), (X, 1270, 'invitados tienes', sora(80), WHITE)],
     dict(pill=('Escríbenos por WhatsApp', 1330)), [('m35', 1.0, 8)]),
]
C['m12'] = 'fotocabina/m12-fotocabina-sesion-en-camara-rapida.mp4'
C['m21'] = 'selfie-mirror/m21-novios-frente-al-selfie-mirror.mp4'
secs, durs = [], []
for n, (textos, kw, clips) in enumerate(plan, 1):
    textos = [t for t in textos if t[2]]
    capa(textos, **kw).save(f'c{n}.png')
    ultimo = n == len(plan)
    a, d = tramo(n, clips, f'c{n}.png', 0 if ultimo else XF, blur=ultimo)
    secs.append(a); durs.append(d)
fundir(secs, durs, XF, 'mudo.mp4')
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'mudo.mp4'], capture_output=True, text=True).stdout)
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', 'mudo.mp4', '-i', MUSICA, '-filter_complex',
                f'[1:a]atrim=0:{dur},afade=t=out:st={dur - 1.0}:d=1.0[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', os.environ.get('SALIDA', 'reel-guia-invitados-v3.mp4')], check=True)
print('duración', dur)

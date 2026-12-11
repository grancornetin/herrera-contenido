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

def seccion(n, clips, dur, png, grid=None, blur=False):
    """clips: lista de (clave, inicio). 1 = pantalla completa · 2 = mitad y mitad · 4 = cuadrícula 2x2."""
    inp, fc = [], []
    k = len(clips)
    if k == 1: cw, chh = W, H
    elif k == 2: cw, chh = W // 2, H
    else: cw, chh = W // 2, 480
    for i, (c, ini) in enumerate(clips):
        inp += ['-ss', str(ini), '-t', str(dur), '-i', M + C[c]]
        fc.append(f'[{i}:v]scale={cw}:{chh}:force_original_aspect_ratio=increase,crop={cw}:{chh},fps=30,setsar=1' + (',boxblur=24:3' if blur else '') + f'[v{i}]')
    if k == 1: fc.append('[v0]null[b]')
    elif k == 2: fc.append('[v0][v1]hstack[b]')
    else: fc.append(f'[v0][v1]hstack[t];[v2][v3]hstack[u];[t][u]vstack,pad={W}:{H}:0:290:color=0x0C0A09[b]')
    inp += ['-loop', '1', '-t', str(dur), '-i', png]
    fc.append(f'[b][{k}:v]overlay=0:0:format=auto,format=yuv420p[o]')
    out = f'sec{n}.mp4'
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[o]', '-t', str(dur),
                    '-an', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', out], check=True)
    return out

secs = []
# 1 · gancho (6 golpes)
capa([(X, 1050, 'MATRIMONIOS', mont(30), CH), (X, 1160, '¿Cuántos servicios', sora(88), WHITE), (X, 1258, 'necesita tu matri?', sora(88), WHITE)],
     pill=('Depende de tus invitados', 1310)).save('c1.png')
secs.append(seccion(1, [('m40', 0.0)], 6 * BEAT, 'c1.png'))
# 2 · menos de 90
capa([(X, 1050, 'MENOS DE 90 INVITADOS', mont(30), CH), (X, 1160, 'Con un servicio', sora(88), WHITE), (X, 1258, 'basta', sora(88), WHITE),
      (X, 1330, 'Fotocabina, Punto Foto o Plataforma 360', mont(30), WHITE)]).save('c2.png')
secs.append(seccion(2, [('m13', 1.5)], 6 * BEAT, 'c2.png'))
# 3 · de 90 a 120 (mitad y mitad)
capa([(X, 1050, 'DE 90 A 120 INVITADOS', mont(30), CH), (X, 1160, 'Dos o tres', sora(88), WHITE), (X, 1258, 'experiencias', sora(88), WHITE),
      (X, 1330, 'Un dúo o el Pack Estrella', mont(30), WHITE)],
     lineas=[(537, 0, 543, 960)]).save('c3.png')
secs.append(seccion(3, [('m19', 1.0), ('m24', 3.0)], 6 * BEAT, 'c3.png'))
# 4 · más de 120 (cuadrícula)
capa([(X, 1330, 'MÁS DE 120 INVITADOS', mont(30), CH), (X, 1440, 'Todo Incluido', sora(88), WHITE),
      (X, 1512, 'Fotos, videos, selfies y mensajes de voz', mont(30), WHITE)],
     y0=1000, y1=1150, a=0, lineas=[(537, 290, 543, 1250), (0, 767, W, 773)]).save('c4.png')
secs.append(seccion(4, [('m39', 6.0), ('m24', 6.0), ('m35', 1.0), ('m09', 2.0)], 6 * BEAT, 'c4.png'))
# 5 · cierre (8 golpes)
capa([(X, 1180, 'Cuéntanos cuántos', sora(80), WHITE), (X, 1270, 'invitados tienes', sora(80), WHITE)],
     pill=('Escríbenos por WhatsApp', 1330)).save('c5.png')
secs.append(seccion(5, [('m35', 1.0)], 8 * BEAT, 'c5.png', blur=True))

open('lista.txt', 'w').write(''.join(f"file '{s}'\n" for s in secs))
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'lista.txt', '-c', 'copy', 'mudo.mp4'], check=True)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'mudo.mp4'], capture_output=True, text=True).stdout)
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', 'mudo.mp4', '-i', MUSICA, '-filter_complex',
                f'[1:a]atrim=0:{dur},afade=t=out:st={dur - 0.8}:d=0.8[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', 'reel-guia-invitados-v1.mp4'], check=True)
print('duración', dur)

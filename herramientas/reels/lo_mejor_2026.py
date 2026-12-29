"""Reel jue 31-dic · «Lo mejor de nuestro 2026» · mismos clips de 2026 que la story (elegidos por el dueño el 28-dic), sin M18.
Pantalla completa 9:16, fundidos suaves, música, sin repetir clips, texto sobre la zona segura."""
import subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = os.environ.get('HERRERA_REPO', '/home/claude/herrera-contenido/')
M = R + 'medios/servicios/'
E = os.environ.get('HERRERA_CLIPS_2026', '/mnt/project-files/herrera-producciones/clips-2026/')
PF = R + 'medios/servicios/punto-foto/'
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

def banda(y0, y1, a, base=0):
    arr = np.zeros((H, W, 4), np.uint8); arr[..., 0] = 12; arr[..., 1] = 10; arr[..., 2] = 9
    y = np.arange(H, dtype=float); t = np.clip((y - y0) / float(y1 - y0), 0, 1); t = t * t * (3 - 2 * t)
    al = base + (a - base) * t
    al = np.maximum(al, np.clip((340 - y) / 140.0, 0, 1) * 70)    # sombra suave detrás del logo
    arr[..., 3] = al[:, None].astype(np.uint8); return Image.fromarray(arr, 'RGBA')

def capa(textos, pill=None, y0=1040, y1=1300, a=190, lineas=None):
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
    im.alpha_composite(lg.resize((w, h), Image.LANCZOS), (int(W / 2 - w / 2), 240))
    return im



XF = 0.5    # transición entre tramos (deslizamiento suave)
XS = 0.3    # fundido entre clips dentro de un tramo
C['m12'] = 'fotocabina/m12-fotocabina-sesion-en-camara-rapida.mp4'
C['m10'] = 'fotocabina/m10-extracto-sesion-fotocabina.mp4'
C['m16'] = 'fotocabina/m16-fotocabina-vista-interna.mp4'
C['m30'] = 'punto-foto/m30-puntofoto-sesion-grupal.mp4'
C['m26'] = 'plataforma-360/m26-plataforma-360-pov-final-2.mp4'
C['m25'] = 'plataforma-360/m25-plataforma-360-pov-externo-con-staff.mp4'
C['m08'] = 'eco-de-amor/m08-eco-de-amor-clese-view-de-grabado.mp4'
C['m14'] = 'fotocabina/m14-fotocabina-solo-totem.mp4'
C['m32'] = 'selfie-mirror/m32-selfie-mirror-foto-de-uso.jpg'

PAN = {'m17'}
def clip(c, ini, dur, out, blur=False):
    src = E + c if '.' in c else (PF + 'm17-gif-punto-foto-v2.mp4' if c == 'm17' else (PF + 'm30-puntofoto-sesion-grupal.mp4' if c == 'm30' else M + C[c]))
    if c in PAN:
        vf = (f"scale=-2:{H},crop={W}:{H}:x='(iw-{W})*0.25+(iw-{W})*0.5*t/{dur:.3f}':y=0,fps=30,setsar=1" + (',boxblur=24:3' if blur else '') + ',format=yuv420p')
        subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', str(ini), '-t', str(dur), '-i', src, '-vf', vf,
                        '-an', '-c:v', 'libx264', '-crf', '18', '-r', '30', out], check=True); return
    if src.endswith('.jpg'):
        n = int(round(dur * 30)) + 2
        vf = (f'scale=2160:-2,crop=2160:3840,zoompan=z=\'1+0.0012*on\':x=\'iw/2-(iw/zoom/2)\':y=\'ih/2-(ih/zoom/2)\':d={n}:s={W}x{H}:fps=30,setsar=1,format=yuv420p')
        subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', src, '-vf', vf, '-frames:v', str(n), '-t', f'{dur:.3f}',
                        '-c:v', 'libx264', '-crf', '18', '-r', '30', out], check=True); return
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', str(ini), '-t', str(dur), '-i', src,
                    '-vf', f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1' + (',boxblur=24:3' if blur else '') + ',format=yuv420p',
                    '-an', '-c:v', 'libx264', '-crf', '18', '-r', '30', out], check=True)

def unir(archivos, durs, xf, out, trans='fade'):
    if len(archivos) == 1:
        os.replace(archivos[0], out); return
    inp = []
    for a in archivos: inp += ['-i', a]
    fc = []; t = 0.0; prev = '0:v'
    for i in range(1, len(archivos)):
        t += durs[i - 1]
        fc.append(f'[{prev}][{i}:v]xfade=transition={trans}:duration={xf}:offset={t:.3f}[x{i}]'); prev = f'x{i}'
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', f'[{prev}]',
                    '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', out], check=True)

def contador(n, etiqueta, a, b, mas=False, frames=36):
    """Secuencia PNG: número grande que sube de a a b (0,8 s) y da un golpe al llegar."""
    d = f'cont{n}'; os.makedirs(d, exist_ok=True)
    for i in range(frames):
        t = i / 30.0
        k = min(1.0, t / 0.8); e = 1 - (1 - k) ** 3
        v = int(round(a + (b - a) * e))
        pop = 1.0 + (0.14 * max(0.0, 1 - abs(t - 0.9) / 0.12) if t >= 0.78 else 0.0)
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        txt = f'{v}' + ('+' if mas and t >= 0.8 else '')
        f = sora(int(170 * pop))
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        sd.text((X, 1300), txt, font=f, fill=(0, 0, 0, 160), anchor='ls')
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12))); dr = ImageDraw.Draw(im)
        dr.text((X, 1300), txt, font=f, fill=CH + (255,), anchor='ls')
        lab = mont(30); dr.text((X + 4, 1130), etiqueta, font=lab, fill=WHITE + (255,), anchor='ls')
        wn = dr.textlength(txt, font=f)
        dr.text((X + wn + 22, 1292), 'invitados', font=mont(36), fill=WHITE + (255,), anchor='ls')
        im.save(f'{d}/{i:03d}.png')
    return d

def tramo(n, clips, png, extra_final, cont=None, blur=False):
    durs = [g * BEAT for _, _, g in clips]
    partes = []
    for i, (c, ini, g) in enumerate(clips):
        d = durs[i] + (XS if i < len(clips) - 1 else 0) + extra_final * (i == len(clips) - 1)
        p = f't{n}_{i}.mp4'; clip(c, ini, d, p, blur); partes.append(p)
    unir(partes, durs, XS, f't{n}_base.mp4')
    total = sum(durs) + extra_final
    off = XF * 0.6
    inp = ['-i', f't{n}_base.mp4', '-loop', '1', '-t', f'{total:.3f}', '-i', png]
    if cont:
        inp += ['-itsoffset', f'{off:.2f}', '-framerate', '30', '-i', f'{cont}/%03d.png']
        fc = '[0:v][1:v]overlay=0:0:format=auto[a];[a][2:v]overlay=0:0:format=auto:eof_action=repeat,format=yuv420p[o]'
    else:
        fc = '[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[o]'
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[o]', '-t', f'{total:.3f}',
                    '-an', '-c:v', 'libx264', '-crf', '18', '-r', '30', f'tramo{n}.mp4'], check=True)
    return f'tramo{n}.mp4', sum(durs)

MAXW = W - X - 150   # margen derecho libre para los botones de Instagram
def ajustar(txt, base):
    sz = base
    while tw(txt, sora(sz)) > MAXW and sz > 40: sz -= 2
    return sora(sz)

def titulo(lineas, sub=None):
    t = [(X, 1385 + 78 * i, l, ajustar(l, 72), WHITE) for i, l in enumerate(lineas)]
    subs = sub if isinstance(sub, list) else ([sub] if sub else [])
    for j, ss in enumerate(subs):
        t.append((X, 1385 + 78 * (len(lineas) - 1) + 56 + 40 * j, ss, mont(28), WHITE))
    return t

plan = [
    ([(X, 1225, '2026 EN EVENTOS', mont(30), CH), (X, 1310, 'Lo mejor de', ajustar('nuestro 2026', 84), WHITE), (X, 1394, 'nuestro 2026', ajustar('nuestro 2026', 84), WHITE)],
     dict(pill=('Gracias por celebrar con nosotros', 1420), y0=1080, y1=1320),
     [('027_1796427109.mp4', 3.0, 5), ('IMG_4489.mov', 2.0, 4)], None),
    ([], dict(y0=1500, y1=1900, a=0),
     [('m30', 3.0, 4), ('IMG_4446.mov', 1.0, 4), ('m17', 0.0, 4), ('IMG_4486.mov', 3.0, 4), ('IMG_4455.mov', 0.5, 4)], None),
    ([(X, 1310, '¿Celebramos juntos', ajustar('¿Celebramos juntos', 76), WHITE), (X, 1392, 'en 2027?', ajustar('¿Celebramos juntos', 76), WHITE)],
     dict(pill=('Escríbenos por WhatsApp', 1420), y0=1080, y1=1320), [('IMG_4451.mov', 1.5, 8)], None),
]
SALIDA = 'reel-lo-mejor-2026-v1.mp4'
secs, durs = [], []
for n, (textos, kw, clips, cont) in enumerate(plan, 1):
    capa([t for t in textos if t[2]], **kw).save(f'c{n}.png')
    ultimo = n == len(plan)
    a, d = tramo(n, clips, f'c{n}.png', 0 if ultimo else XF, cont=None, blur=ultimo)
    secs.append(a); durs.append(d)
unir(secs, durs, XF, 'mudo.mp4', trans='smoothleft')
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'mudo.mp4'], capture_output=True, text=True).stdout)
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', 'mudo.mp4', '-i', MUSICA, '-filter_complex',
                f'[1:a]atrim=0:{dur},afade=t=out:st={dur - 1.2}:d=1.2[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', SALIDA], check=True)
print('duración', dur)

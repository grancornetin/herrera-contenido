import subprocess, numpy as np
from PIL import Image, ImageDraw
src = open('../car/carrusel.py').read(); src = src[:src.index('# ---------- 1 · gancho')]
g = {}; exec(compile(src, 'h', 'exec'), g)
F, tw, Capa, logo = (g[k] for k in ('F','tw','Capa','logo'))
CH, WHITE, ESP, X = g['CH'], g['WHITE'], g['ESP'], g['X']
W, H = 1080, 1920; DUR = 7.0
M = '/home/user/herrera-contenido/medios/servicios/'
MUS = '/home/user/herrera-contenido/herramientas/anuncios/musica-disco-funk.mp3'
sora = lambda s: F('sora-800.ttf', s); mont = lambda s: F('montserrat-600.ttf', s); mont4 = lambda s: F('montserrat-400.ttf', s)
def banda(y0, y1, a, base=46):
    arr = np.zeros((H, W, 4), np.uint8); arr[..., 0] = 12; arr[..., 1] = 10; arr[..., 2] = 9
    y = np.arange(H, dtype=float); up = np.clip((y - (y0 - 140)) / 140.0, 0, 1); dn = np.clip(((y1 + 140) - y) / 140.0, 0, 1)
    t = np.minimum(up, dn); t = t * t * (3 - 2 * t); arr[..., 3] = (base + (a - base) * t)[:, None].astype(np.uint8)
    im = Image.fromarray(arr, 'RGBA')
    top = np.clip((260 - y) / 260.0, 0, 1) * 110
    a2 = np.asarray(im.split()[3]).astype(float); a2[:, :] = np.maximum(a2, top[:, None]); im.putalpha(Image.fromarray(a2.astype(np.uint8))); return im
def hacer(nombre, clip, ini, kick, l1, l2, sub, y0, fy=.35):
    base = banda(y0 - 90, y0 + 330, 205)
    c = Capa(); c.t(X, y0, kick, mont(30), CH, sp=8); c.t(X, y0 + 104, l1, sora(100), WHITE, large=True); c.t(X, y0 + 210, l2, sora(100), WHITE, large=True)
    if sub: c.t(X, y0 + 290, sub, mont4(36), WHITE)
    im = c.draw(base.copy()); logo(im, W / 2, 292, 280); im.save(nombre + '.png')
    vf = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})/2:(ih-{H})*{fy},fps=30,setsar=1'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(ini), '-t', str(DUR), '-i', M + clip, '-loop', '1', '-t', str(DUR), '-i', nombre + '.png', '-i', MUS,
        '-filter_complex', f'[0:v]{vf}[a];[a][1:v]overlay=0:0:format=auto,format=yuv420p[o];[2:a]loudnorm=I=-18:TP=-1.5,afade=t=in:d=0.4,afade=t=out:st={DUR-0.9}:d=0.9,atrim=duration={DUR}[au]',
        '-map', '[o]', '-map', '[au]', '-t', str(DUR), '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', nombre + '.mp4'], check=True)
    # contraste: p90 de luminancia detrás de cada texto, 3 instantes
    def lum(a):
        c_ = np.asarray(a, float) / 255.0; c_ = np.where(c_ <= .03928, c_ / 12.92, ((c_ + .055) / 1.055) ** 2.4); return .2126 * c_[..., 0] + .7152 * c_[..., 1] + .0722 * c_[..., 2]
    peor = 99
    for t in (0.3, 3.0, 6.5):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(ini + t), '-i', M + clip, '-frames:v', '1', '-vf', vf, 'raw.png'], check=True)
        bg = Image.alpha_composite(Image.open('raw.png').convert('RGBA'), base); arr = np.asarray(bg.convert('RGB'))
        for it in c.items:
            x0, y0_, x1, y1 = it['bb']; reg = arr[y0_:y1, x0:x1]
            L = np.percentile(lum(reg), 90); Lt = float(lum(np.array(it['c']))); r = (max(L, Lt) + .05) / (min(L, Lt) + .05); peor = min(peor, r)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '2', '-i', nombre + '.mp4', '-frames:v', '1', nombre + '_f.png'], check=True)
    print(nombre, 'contraste mínimo', round(float(peor), 1))
hacer('story-1-votacion', 'aero360/m03-aero-360-video-modelo.mp4', 5.0, 'VOTA', '¿Dónde será', 'tu evento?', 'Salón o aire libre', 1190, .3)
hacer('story-2-pregunta', 'plataforma-360/m26-plataforma-360-pov-final-2.mp4', 1.0, 'CUÉNTANOS', '¿Qué evento', 'estás planeando?', 'Te recomendamos cuál va mejor', 1190, .35)

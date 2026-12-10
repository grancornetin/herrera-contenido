import subprocess, numpy as np
from PIL import Image, ImageDraw
src = open('../car/carrusel.py').read(); src = src[:src.index('# ---------- 1 · gancho')]
g = {}; exec(compile(src, 'h', 'exec'), g)
F, tw, Capa, logo = (g[k] for k in ('F','tw','Capa','logo'))
CH, WHITE, ESP, X = g['CH'], g['WHITE'], g['ESP'], g['X']
W, H = 1080, 1920
M = '/home/user/herrera-contenido/medios/servicios/'
C = {'m24': 'plataforma-360/m24-plataforma-360-pov-desde-afuera.mp4', 'm26': 'plataforma-360/m26-plataforma-360-pov-final-2.mp4', 'm27': 'plataforma-360/m27-plataforma-360-pov-final.mp4',
     'm40': 'plataforma-360/m40-plataforma-360-invitada-con-ramo.mp4', 'a03': 'aero360/m03-aero-360-video-modelo.mp4', 'a02': 'aero360/m02-aero-360-pov-interno-externo.mp4'}
sora = lambda s: F('sora-800.ttf', s); mont = lambda s: F('montserrat-600.ttf', s); mont4 = lambda s: F('montserrat-400.ttf', s)
def lum(a):
    c_ = np.asarray(a, float) / 255.0; c_ = np.where(c_ <= .03928, c_ / 12.92, ((c_ + .055) / 1.055) ** 2.4); return .2126 * c_[..., 0] + .7152 * c_[..., 1] + .0722 * c_[..., 2]
def banda(y0, y1, a, base=46, blur=False):
    base_a = 120 if blur else base
    arr = np.zeros((H, W, 4), np.uint8); arr[..., 0] = 12; arr[..., 1] = 10; arr[..., 2] = 9
    y = np.arange(H, dtype=float); t = np.clip((y - y0) / float(y1 - y0), 0, 1); t = t * t * (3 - 2 * t)
    al = base_a + (a - base_a) * t
    al = np.maximum(al, np.clip((260 - y) / 260.0, 0, 1) * 110)
    arr[..., 3] = al[:, None].astype(np.uint8); return Image.fromarray(arr, 'RGBA')
secs = []
def sec(n, clips, dur, y0, y1, a, textos, extra=None, blur=False):
    """clips: [(clave, ini)] uno (pantalla completa) o dos (mitad y mitad)."""
    base = banda(y0, y1, a, blur=blur); c = Capa()
    for t in textos: c.t(*t[:3], t[3], t[4], large=(len(t) > 5 and t[5]))
    im = c.draw(base.copy()); d = ImageDraw.Draw(im)
    if extra: extra(d)
    if len(clips) == 2: d.rectangle((537, 0, 543, H), fill=WHITE + (255,))
    # la raya central va sobre el texto: se redibuja el texto después
    if len(clips) == 2: im = c.draw(Image.alpha_composite(base, Image.new('RGBA', (W, H), (0, 0, 0, 0)))); d = ImageDraw.Draw(im); d.rectangle((537, 0, 543, 1000), fill=WHITE + (255,)); d.rectangle((537, 1480, 543, H), fill=WHITE + (255,))
    if extra: extra(d)
    logo(im, W / 2, 200, 280); png = f'sec{n}.png'; im.save(png)
    inp = []; fc = []
    for i, (k, ini) in enumerate(clips):
        inp += ['-ss', str(ini), '-t', str(dur), '-i', M + C[k]]
        w = W // len(clips)
        fc.append(f'[{i}:v]scale=-2:{H},crop={w}:{H}:(iw-{w})/2:0,fps=30,setsar=1' + (',boxblur=24:3' if blur else '') + f'[v{i}]')
    if len(clips) == 1: fc.append('[v0]null[b]')
    else: fc.append('[v0][v1]hstack[b]')
    inp += ['-loop', '1', '-t', str(dur), '-i', png]
    fc.append(f'[b][{len(clips)}:v]overlay=0:0:format=auto,format=yuv420p[o]')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[o]', '-t', str(dur), '-an', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', f'sec{n}.mp4'], check=True)
    peor = 99
    for t in (0.2, dur / 2, dur - 0.2):
        frames = []
        for i, (k, ini) in enumerate(clips):
            w = W // len(clips); subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(ini + t), '-i', M + C[k], '-frames:v', '1', '-vf', f'scale=-2:{H},crop={w}:{H}:(iw-{w})/2:0' + (',boxblur=24:3' if blur else ''), f'r{i}.png'], check=True); frames.append(Image.open(f'r{i}.png').convert('RGB'))
        raw = Image.new('RGB', (W, H)); [raw.paste(f, (i * (W // len(frames)), 0)) for i, f in enumerate(frames)]
        arr = np.asarray(Image.alpha_composite(raw.convert('RGBA'), base).convert('RGB'))
        for it in c.items:
            x0, y0_, x1, y1_ = it['bb']; reg = arr[y0_:y1_, x0:x1]
            L = np.percentile(lum(reg), 90); Lt = float(lum(np.array(it['c']))); peor = min(peor, (max(L, Lt) + .05) / (min(L, Lt) + .05))
    print(n, 'contraste mínimo', round(float(peor), 1)); secs.append(f'sec{n}.mp4')
def pill(d, x, y, txt, f, h=76, pad=36, fill=CH + (255,), col=ESP):
    w = int(tw(txt, f)) + pad * 2; d.rounded_rectangle((x, y, x + w, y + h), radius=h // 2, fill=fill); d.text((x + pad, y + h / 2 + 2), txt, font=f, fill=col + (255,), anchor='lm')
# 1 gancho: se hace aparte (hook.py)
secs.append('sec1.mp4')
# 2 lo esencial
sec(2, [('m40', 0.3)], 3.5, 800, 1120, 200,
    [(X, 1170, 'Lo esencial', sora(96), WHITE, True), (X, 1270, 'viene en las dos', sora(96), WHITE, True), (X, 1362, 'Video al instante   ·   Humo y burbujas   ·   Iluminación incluida', mont(28), WHITE)])
# 3 plataforma
sec(3, [('m26', 1.0)], 3.5, 800, 1120, 210,
    [(X, 1100, 'PLATAFORMA 360', mont(30), CH), (X, 1200, 'Cada invitado,', sora(92), WHITE, True), (X, 1300, 'protagonista', sora(92), WHITE, True), (X, 1392, 'Hasta 4 adultos por video   ·   Ideal para salones', mont(28), WHITE)])
# 4 aero
sec(4, [('a03', 5.0)], 3.5, 800, 1120, 200,
    [(X, 1100, 'AERO360', mont(30), CH), (X, 1200, 'Más gente,', sora(92), WHITE, True), (X, 1300, 'cualquier suelo', sora(92), WHITE, True), (X, 1392, 'Hasta 12 personas   ·   Aire libre   ·   Terreno irregular', mont(28), WHITE)])
# 5 dónde brilla
filas = [('Salones y suelos parejos', 'Plataforma 360'), ('Graduaciones y galas', 'Plataforma 360'), ('Aire libre y terrenos irregulares', 'Aero360'), ('Fiestas con muchos invitados', 'Aero360')]
t5 = [(X, 1000, 'TE RECOMENDAMOS', mont(30), CH), (X, 1092, 'Dónde brilla cada una', sora(g['tw'] and 80), WHITE, True)]
y = 1210
for ev, sv in filas: t5 += [(X, y, ev, mont(32), WHITE), (W - X - tw(sv, sora(32)), y, sv, sora(32), CH)]; y += 70
sec(5, [('m27', 3.0)], 4.0, 780, 1060, 210, t5)
# 6 cierre
sec(6, [('a02', 3.5)], 3.5, 800, 1120, 200,
    [(X, 1180, 'Cuéntanos tu lugar', sora(80), WHITE, True), (X, 1270, 'y tu fecha', sora(80), WHITE, True)],
    extra=lambda d: pill(d, X, 1330, 'Escríbenos por WhatsApp', mont(32)), blur=True)
open('lista.txt', 'w').write(''.join(f"file '{s}'\n" for s in secs))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'lista.txt', '-c', 'copy', 'mudo.mp4'], check=True)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'mudo.mp4'], capture_output=True, text=True).stdout)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'mudo.mp4', '-i', '../car/musica/pista.wav', '-filter_complex', f'[1:a]atrim=0:{dur},afade=t=in:d=0.4,afade=t=out:st={dur-1.0}:d=1.0[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'reel.mp4'], check=True)
print('duración', dur)

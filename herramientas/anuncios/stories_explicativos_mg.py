# Stories explicativos en motion graphics (sin voz): Plataforma 360 y Aero360 (6-dic).
# Estilo B3 editorial: logo arriba, texto abajo (zona segura de Instagram), clips reales, música de la marca.
# Duración <= 15 s para que Instagram lo suba como UNA sola story (sin cortarla ni repetirla).
# Uso:  python3 stories_explicativos_mg.py            (hace los dos)   |   python3 stories_explicativos_mg.py 360
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = '/home/user/herrera-contenido/'
M = R + 'medios/servicios/'
FD = R + 'medios/marca/fuentes/'
LOGO = R + 'medios/marca/logos/logo-herrera-blanco.png'
MUS = R + 'herramientas/anuncios/musica-disco-funk.mp3'
OUT = os.environ.get('MG_OUT', R + 'piezas/semana-03/borradores/stories/')
TMP = os.environ.get('MG_TMP', '/tmp/mg_tmp') + '/'
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
W, H = 1080, 1920
CH = (207, 175, 116); WHITE = (245, 240, 232); X = 84

CL = {'m24': M + 'plataforma-360/m24-plataforma-360-pov-desde-afuera.mp4',
      'm25': M + 'plataforma-360/m25-plataforma-360-pov-externo-con-staff.mp4',
      'm26': M + 'plataforma-360/m26-plataforma-360-pov-final-2.mp4',
      'm27': M + 'plataforma-360/m27-plataforma-360-pov-final.mp4',
      'm40': M + 'plataforma-360/m40-plataforma-360-invitada-con-ramo.mp4',
      'a01': M + 'aero360/m01-aero-360-antes-vs-despues.mp4',
      'a02': M + 'aero360/m02-aero-360-pov-interno-externo.mp4',
      'a03': M + 'aero360/m03-aero-360-video-modelo.mp4'}

def font(n, s): return ImageFont.truetype(FD + n, s)
_dm = ImageDraw.Draw(Image.new('RGB', (10, 10)))

def tw(txt, f, sp=0): return sum(_dm.textlength(c, font=f) + sp for c in txt) - sp

def scrim(im, y0, y1, a0, a1):
    arr = np.zeros((H, W, 4), np.uint8); arr[..., 0] = 12; arr[..., 1] = 10; arr[..., 2] = 9
    t = np.clip((np.arange(H) - y0) / float(y1 - y0), 0, 1); t = t * t * (3 - 2 * t)
    arr[..., 3] = (a0 + (a1 - a0) * t)[:, None].astype(np.uint8)
    return Image.alpha_composite(im, Image.fromarray(arr, 'RGBA'))

def capa_fija():
    """Sombras (arriba para el logo, abajo para el texto) + logo. Se queda toda la story."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    arr = np.zeros((H, W, 4), np.uint8); arr[..., 0] = 12; arr[..., 1] = 10; arr[..., 2] = 9
    t = np.clip((np.arange(H) - 330) / 240.0, 0, 1); t = t * t * (3 - 2 * t)
    arr[..., 3] = (190 * (1 - t))[:, None].astype(np.uint8)
    im = Image.alpha_composite(im, Image.fromarray(arr, 'RGBA'))
    im = scrim(im, 1130, 1480, 0, 225)
    lg = Image.open(LOGO).convert('RGBA'); lg = lg.crop(lg.getbbox())
    w = 280; h = int(lg.size[1] * w / lg.size[0]); lg = lg.resize((w, h), Image.LANCZOS)
    im.alpha_composite(lg, (int((W - w) / 2), 292))
    p = TMP + 'fija.png'; im.save(p); return p

def linea_png(path, txt, f, color, sp=0):
    """Una línea de texto con sombra suave, recortada a su caja. Devuelve (ancho, alto, dy_base)."""
    pad = 40
    w = int(tw(txt, f, sp)) + pad * 2; h = int(f.size * 1.5) + pad * 2
    base = pad + int(f.size * 1.1)
    sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for dr, fill in ((sd, (0, 0, 0, 140)), (d, color + (255,))):
        x = pad
        for ch in txt:
            dr.text((x, base), ch, font=f, fill=fill, anchor='ls'); x += dr.textlength(ch, font=f) + sp
    sh = sh.filter(ImageFilter.GaussianBlur(13))
    im = Image.alpha_composite(sh, im); im.save(path); return w, h, base, pad

def ajustar(lineas, top=104, ancho=912):
    s = top
    while s > 56:
        f = font('sora-800.ttf', s)
        if max(tw(l.replace('*', ''), f) for l in lineas) <= ancho: return s
        s -= 2
    return s

def seg(clip, ini, dur, rotulo, lineas, sub=None):
    return dict(clip=clip, ini=ini, dur=dur, rot=rotulo, lin=lineas, sub=sub)

def construir(nombre, segs, total):
    out = OUT + nombre + '.mp4'
    inp = []; fl = []; k = 0; vl = []
    # 1) clips en secuencia
    for s in segs:
        inp += ['-ss', str(s['ini']), '-t', f"{s['dur']:.3f}", '-i', CL[s['clip']]]
        fl.append(f"[{k}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,"
                  f"trim=duration={s['dur']:.3f},setpts=PTS-STARTPTS[v{k}]"); vl.append(f'[v{k}]'); k += 1
    fl.append(''.join(vl) + f'concat=n={k}:v=1:a=0[base]')
    # 2) sombras + logo (fijos)
    inp += ['-loop', '1', '-framerate', '30', '-t', str(total), '-i', capa_fija()]
    fl.append(f'[base][{k}:v]overlay=0:0[b0]'); last = 'b0'; k += 1
    # 3) textos: cada línea entra con ease-out (sube 30 px y aparece) escalonada 70 ms
    t0 = 0.0; n = 0; LIM = 1740
    for si, s in enumerate(segs):
        t1 = t0 + s['dur']
        capas = []   # (png, w, h, base, pad, color)
        f_rot = font('montserrat-600.ttf', 28); f_sub = font('montserrat-400.ttf', 34)
        size = ajustar(s['lin']); f_big = font('sora-800.ttf', size)
        # bloque desde abajo hacia arriba, el último renglón termina cerca de LIM
        y_base = LIM
        filas = []
        if s['sub']: filas.append(('sub', s['sub'], f_sub, WHITE, 0, 0));
        for ln in reversed(s['lin']): filas.append(('big', ln, f_big, None, 0, int(size * 1.08)))
        filas.append(('rot', s['rot'], f_rot, WHITE, 9, 0))
        items = []
        y = y_base
        for tipo, txt, f, col, sp, paso in filas:
            if tipo == 'sub': paso = 52
            if tipo == 'rot': paso = 70
            items.append((tipo, txt, f, col, sp, y)); y -= paso if tipo != 'rot' else paso
        # items está de abajo hacia arriba; reordenar para dar el escalonado de arriba hacia abajo
        items.reverse()
        retraso = 0.0
        for idx, (tipo, txt, f, col, sp, yb) in enumerate(items):
            if tipo == 'big':
                partes = txt.split('*');
                # línea con palabra clave en champagne: se dibuja en dos colores en una sola imagen
                pad = 40; ww = int(tw(txt.replace('*', ''), f)) + pad * 2; hh = int(f.size * 1.5) + pad * 2; base = pad + int(f.size * 1.1)
                sh = Image.new('RGBA', (ww, hh), (0, 0, 0, 0)); im = Image.new('RGBA', (ww, hh), (0, 0, 0, 0))
                sd = ImageDraw.Draw(sh); d = ImageDraw.Draw(im); x = pad
                for pi, parte in enumerate(partes):
                    if not parte: continue
                    c = CH if pi % 2 else WHITE
                    sd.text((x, base), parte, font=f, fill=(0, 0, 0, 140), anchor='ls')
                    d.text((x, base), parte, font=f, fill=c + (255,), anchor='ls'); x += d.textlength(parte, font=f)
                sh = sh.filter(ImageFilter.GaussianBlur(13)); im = Image.alpha_composite(sh, im)
                png = f'{TMP}{nombre}_{si}_{idx}.png'; im.save(png); w2, h2, b2, p2 = ww, hh, base, pad
            else:
                png = f'{TMP}{nombre}_{si}_{idx}.png'; w2, h2, b2, p2 = linea_png(png, txt, f, col, sp)
            px = X - p2; py = yb - b2
            T = t0 + retraso
            inp += ['-loop', '1', '-framerate', '30', '-t', str(total), '-i', png]
            fl.append(f'[{k}:v]format=rgba,fade=t=in:st={T:.3f}:d=0.3:alpha=1[p{n}]')
            fl.append(f"[{last}][p{n}]overlay=x={px}:y='{py}+30*pow(1-min(1,max(0,(t-{T:.3f})/0.5)),3)':"
                      f"enable='between(t,{T:.3f},{t1 - 0.001:.3f})'[o{n}]")
            last = f'o{n}'; k += 1; n += 1; retraso += 0.07
        t0 = t1
    # 4) música sola (sin voz): entra suave y cierra con fade
    inp += ['-i', MUS]
    fl.append(f'[{k}:a]loudnorm=I=-18:TP=-1.5,volume=0.9,afade=t=in:d=0.4,afade=t=out:st={total - 0.9}:d=0.9,atrim=duration={total}[aud]')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *inp, '-filter_complex', ';'.join(fl), '-map', f'[{last}]', '-map', '[aud]',
                    '-t', str(total), '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                    '-movflags', '+faststart', out], check=True)
    print(nombre, 'ok', total)
    return out

VIDEOS = {
 # Plataforma 360: 5 ideas, un plano por idea (12,4 s)
 '360': ('story-explicativo-plataforma360', [
    seg('m24', 3.2, 2.6, 'PLATAFORMA 360', ['Cada invitado,', '*protagonista*']),
    seg('m26', 5.0, 2.4, 'CAPACIDAD', ['Hasta *4*', 'adultos por video']),
    seg('m40', 0.6, 2.4, 'INCLUYE', ['Humo y', '*burbujas*']),
    seg('m25', 1.0, 2.4, 'IDEAL PARA', ['Interior o', '*suelo plano*']),
    seg('m27', 4.0, 2.6, 'PLATAFORMA 360', ['Tu video,', '*al instante*'])]),
 # Aero360: el plano de grupos (m03) es el protagonista (12,0 s)
 'aero': ('story-explicativo-aero360', [
    seg('a03', 0.0, 2.6, 'AERO360', ['La energía,', '*desde arriba*']),
    seg('a03', 3.0, 2.4, 'CAPACIDAD', ['Hasta *12*', 'personas']),
    seg('a01', 2.6, 2.4, 'INCLUYE', ['Kit *neón*,', 'humo y burbujas']),
    seg('a02', 1.2, 2.4, 'AIRE LIBRE', ['Incluso en', '*terrenos irregulares*']),
    seg('a03', 6.0, 2.4, 'AERO360', ['Para grupos', '*grandes y animados*'])]),
}

if __name__ == '__main__':
    pedidos = sys.argv[1:] or list(VIDEOS)
    for k in pedidos:
        nombre, segs = VIDEOS[k]
        construir(nombre, segs, round(sum(s['dur'] for s in segs), 2))

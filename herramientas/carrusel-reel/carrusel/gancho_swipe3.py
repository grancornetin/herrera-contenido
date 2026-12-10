import subprocess, os
import numpy as np
from PIL import Image, ImageDraw
src = open('carrusel.py').read(); src = src[:src.index('# ---------- 1 · gancho')]
g = {}; exec(compile(src, 'h', 'exec'), g)
F, tw, scrim, Capa, logo, revisar = (g[k] for k in ('F','tw','scrim','Capa','logo','revisar'))
W, H, CH, WHITE, ESP, X = g['W'], g['H'], g['CH'], g['WHITE'], g['ESP'], g['X']
M = '/home/user/herrera-contenido/medios/servicios/'
L_CLIP = M+'plataforma-360/m24-plataforma-360-pov-desde-afuera.mp4'; R_CLIP = M+'aero360/m03-aero-360-video-modelo.mp4'
os.makedirs('gs', exist_ok=True); DUR = 4.5
sora = lambda s: F('sora-800.ttf', s); mont = lambda s: F('montserrat-600.ttf', s)
T = lambda: Image.new('RGBA', (W, H), (0, 0, 0, 0))
# capas
dim = Image.new('RGBA', (W, H), (10, 9, 8, 46)); ImageDraw.Draw(dim).rectangle((537, 0, 543, H), fill=WHITE + (255,))
dim = scrim(scrim(dim, 0, 130, 110, 0), 990, 1170, 0, 175); logo(dim, W / 2, 52, 200); dim.save('gs/fijo.png')
c = Capa(); c.t(X, 1098, '¿Plataforma 360', sora(96), WHITE, large=True); c.t(X, 1196, 'o Aero360?', sora(96), WHITE, large=True)
head = c.draw(T()); head.save('gs/head.png')
pill = T(); d = ImageDraw.Draw(pill); f = mont(32); tx = 'Depende de tu lugar'; w = int(tw(tx, f)) + 64
d.rounded_rectangle((X, 1236, X + w, 1308), radius=36, fill=CH + (255,)); d.text((X + 32, 1273), tx, font=f, fill=ESP + (255,), anchor='lm'); pill.save('gs/pill.png')
def tira(T0, P, m):
    tau = f"(t-{T0})"; s = f"({tau}-0.30)"
    return (f"if(lt(t,{T0}),0,if(lt({tau},0.30),-{P*m}*(1-pow(1-{tau}/0.30,3)),-{P*m}*exp(-7*{s})*cos(14*{s})))")
def D(m): return tira(2.0, 170, m) + '+' + tira(3.3, 120, m)
# logo fijo aparte; sombras/divisor se mueven con el clip
dim2 = Image.new('RGBA', (W, H), (10, 9, 8, 46)); ImageDraw.Draw(dim2).rectangle((537, 0, 543, H), fill=WHITE + (255,))
dim2 = scrim(scrim(dim2, 0, 130, 110, 0), 990, 1170, 0, 175); dim2.save('gs/mueve.png')
lg = T(); logo(lg, W / 2, 52, 200); lg.save('gs/logo.png')
fc = (f"[0:v]scale=540:1350:force_original_aspect_ratio=increase,crop=540:1350:(iw-540)/2:(ih-1350)*0.35,fps=30,setsar=1[a];"
      f"[1:v]scale=540:1350:force_original_aspect_ratio=increase,crop=540:1350:(iw-540)/2:(ih-1350)*0.3,fps=30,setsar=1[b];"
      f"color=c=0x1b1918:s={W}x{H}:r=30,format=yuv420p[bg0];[bg0][a]overlay=0:0[x];[x][b]overlay=540:0[y];[y][2:v]overlay=0:0:format=auto[med];"
      f"color=c=0x1b1918:s={W}x{H}:r=30,format=yuv420p[bg1];[bg1][med]overlay=x='{D(1)}':y=0:format=auto[z1];"
      f"[z1][3:v]overlay=x='{D(1.25)}':y=0:format=auto[z2];[z2][4:v]overlay=x='{D(1.25)}':y=0:format=auto[z3];[z3][5:v]overlay=0:0:format=auto,format=yuv420p[o]")
inp = ['-ss', '4.0', '-t', str(DUR), '-i', L_CLIP, '-ss', '5.0', '-t', str(DUR), '-i', R_CLIP]
for p in ('mueve', 'head', 'pill', 'logo'): inp += ['-loop', '1', '-t', str(DUR), '-i', f'gs/{p}.png']
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[o]', '-t', str(DUR), '-an', '-c:v', 'libx264', '-crf', '19', '-movflags', '+faststart', 'gs/gancho-v3.mp4'], check=True)
for t in (1.9, 2.3, 2.5, 3.5, 3.6, 3.8):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(t), '-i', 'gs/gancho-v3.mp4', '-frames:v', '1', f'gs/g{t}.png'], check=True)

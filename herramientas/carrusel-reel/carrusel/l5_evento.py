s = open('laminas_c.py').read(); s = s[:s.index("lamina(2,")]
exec(compile(s, 'lc', 'exec'))
import io, contextlib
FILAS = [('Salones y suelos parejos', 'Plataforma 360'), ('Graduaciones y galas', 'Plataforma 360'), ('Aire libre y terrenos irregulares', 'Aero360'), ('Fiestas con muchos invitados', 'Aero360')]
base = Image.new('RGBA', (W, H), (10, 9, 8, 46)); base = scrim(scrim(base, 0, 130, 110, 0), 690, 850, 0, 175)
c = Capa(); c.t(X, 868, 'TE RECOMENDAMOS', mont(30), CH, sp=8); c.t(X, 960, 'Dónde brilla cada una', sora(fit('Dónde brilla cada una', 'x')), WHITE, large=True)
y = 1050; RX = W - X
for ev, sv in FILAS:
    c.t(X, y, ev, mont(32), WHITE); w = tw(sv, sora(32)); c.t(RX - w, y, sv, sora(32), CH, large=False); y += 68
c.t(X, 1318, 'Cuéntanos tu lugar y te ayudamos a elegir', F('montserrat-400.ttf', 24), WHITE)
im = c.draw(base.copy()); d = ImageDraw.Draw(im)
for i in range(1, 4): d.line((X, 1050 + 68 * (i - 1) + 22, RX, 1050 + 68 * (i - 1) + 22), fill=(245, 240, 232, 70), width=2)
logo(im, W / 2, 52, 200); out = 'lc/l5evento'; im.save(out + '.png')
vf = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})/2:(ih-{H})*0.3,fps=30,setsar=1'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '3.0', '-t', '4.5', '-i', CLIP['m27'], '-loop', '1', '-t', '4.5', '-i', out + '.png', '-filter_complex', f'[0:v]{vf}[a];[a][1:v]overlay=0:0:format=auto,format=yuv420p[o]', '-map', '[o]', '-t', '4.5', '-an', '-c:v', 'libx264', '-crf', '19', '-movflags', '+faststart', out + '.mp4'], check=True)
peor = 99
for t in (0.3, 2.0, 4.0):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(3.0 + t), '-i', CLIP['m27'], '-frames:v', '1', '-vf', vf, 'lc/raw.png'], check=True)
    bg = Image.alpha_composite(Image.open('lc/raw.png').convert('RGBA'), base); b = io.StringIO()
    with contextlib.redirect_stdout(b): revisar('x', bg, c)
    peor = min(peor, float(b.getvalue().split('contraste ')[1].split()[0]))
print('contraste mínimo', peor)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '1', '-i', out + '.mp4', '-frames:v', '1', out + '.png'], check=True)

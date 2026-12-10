import subprocess, math
s = open('reel2.py').read(); s = s[:s.index("secs = []")]
exec(compile(s, 'r2', 'exec'))
DUR = 4.0; FPS = 30
P = "(620+240*cos(PI*{t}/2))"            # posición de la línea: 860 → 220 → 860 en 4 s
# capa de texto + degradé abajo (sin raya: esa se anima aparte)
base = banda(800, 1120, 205); c = Capa()
c.t(X, 1200, '¿Plataforma 360', sora(96), WHITE, large=True); c.t(X, 1300, 'o Aero360?', sora(96), WHITE, large=True)
c.t(X, 400, 'PLATAFORMA 360', mont(26), WHITE, sp=6); lab = mont(26); w = tw('AERO360', lab, 6); c.t(W - X - w, 400, 'AERO360', lab, WHITE, sp=6)
im = c.draw(base.copy()); d = ImageDraw.Draw(im)
f = mont(34); tx = 'Depende de tu lugar'; ww = int(tw(tx, f)) + 72
d.rounded_rectangle((X, 1360, X + ww, 1436), radius=38, fill=CH + (255,)); d.text((X + 36, 1400), tx, font=f, fill=ESP + (255,), anchor='lm')
logo(im, W / 2, 200, 280); im.save('h_texto.png')
# raya + manija (se mueven con la línea)
rl = Image.new('RGBA', (8, H), WHITE + (255,)); rl.save('h_raya.png')
hd = Image.new('RGBA', (112, 112), (0, 0, 0, 0)); dd = ImageDraw.Draw(hd)
dd.ellipse((0, 0, 111, 111), fill=WHITE + (255,))
dd.polygon([(34, 56), (52, 40), (52, 72)], fill=ESP + (255,)); dd.polygon([(78, 56), (60, 40), (60, 72)], fill=ESP + (255,)); hd.save('h_manija.png')
A = M + C['m24']; B = M + C['a03']
mask = (f"color=c=black:s=270x480:r={FPS}:d={DUR},format=gray,geq=lum='if(gte(X*4,{P.format(t='T')}),255,0)',scale=1080:1920:flags=bilinear")
fc = (f"[0:v]scale=-2:{H},crop={W}:{H},fps={FPS},setsar=1[a];[1:v]scale=-2:{H},crop={W}:{H},fps={FPS},setsar=1,format=yuva420p[b0];"
      f"{mask}[m];[b0][m]alphamerge[b];[a][b]overlay=0:0[ab];"
      f"[ab][3:v]overlay=x='{P.format(t='t')}-4':y=0:eval=frame[t1];[t1][4:v]overlay=x='{P.format(t='t')}-56':y=760:eval=frame[t2];"
      f"[t2][2:v]overlay=0:0:format=auto,format=yuv420p[o]")
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '4.0', '-t', str(DUR), '-i', A, '-ss', '5.0', '-t', str(DUR), '-i', B,
    '-loop', '1', '-t', str(DUR), '-i', 'h_texto.png', '-loop', '1', '-t', str(DUR), '-i', 'h_raya.png', '-loop', '1', '-t', str(DUR), '-i', 'h_manija.png',
    '-filter_complex', fc, '-map', '[o]', '-t', str(DUR), '-an', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', 'sec1.mp4'], check=True)
print('hook ok')

# G7 «3 infaltables» para el PERFIL (reel normal y anuncio «Ver perfil»), 3-dic. Sin precio, sin cierre hablado,
# sin música (la pone el dueño en Instagram), textos más chicos para que no se corten en los bordes.
# Uso:  python3 g7_organico_montaje.py principal   |   python3 g7_organico_montaje.py varianta   |   (sin argumento = ambos)
# Voz: piezas/semana-02/aprobadas/g7-voz.mp3 (20,8 s). Se usa hasta 15,9 s (termina en «…de tus invitados»).
import sys, os, subprocess
sys.path.insert(0, '/home/user/herrera-contenido/herramientas/anuncios')
from armar_anuncio import build, F
from PIL import ImageFont, Image, ImageDraw

R = '/home/user/herrera-contenido/'
OUT = R + 'piezas/semana-03/borradores/'
TMP = os.environ.get('G7_TMP', '/tmp/g7_tmp') + '/'
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)

TOTAL = 16.0
MAX_W = 780          # ancho máximo del texto (de 1080); con el golpe de entrada (+10 %) queda en ~860
vo = TMP + 'vo-g7-organico.mp3'; mus = TMP + 'silencio.mp3'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', R + 'piezas/semana-02/aprobadas/g7-voz.mp3', '-t', '15.9',
                '-af', 'afade=t=out:st=15.7:d=0.2', vo], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', '20', mus], check=True)

def fit(main, top=96):
    """Tamaño de letra más grande (hasta `top`) con que la línea más ancha cabe en MAX_W."""
    s = top
    while s > 50:
        f = ImageFont.truetype(F + 'sora-800.ttf', s)
        w = max(f.getlength(l.replace('*', '')) for l in main.split('|'))
        if w <= MAX_W: return s
        s -= 2
    return s

def seg(t0, t1, clips, main, sup=None, sub=None, pop=False):
    d = {'size': fit(main)}
    if sup: d['sup'] = sup
    if sub: d['sub'] = sub
    if pop: d['pop'] = True
    return (t0, t1, clips, main, d)

# Textos y cortes (los cortes caen en las pausas de la voz: 2,66 · 5,42 · 8,65 · 12,22)
T = ['*3 infaltables*|para tu evento', 'La tercera es|la más *top*', '*Fotocabina*', '*Plataforma 360*', '*Selfie Mirror*']
RECETAS = {
 'principal': [   # misma receta del G7 que ganó, solo cambian los textos (más chicos) y se quita el precio y el cierre
  seg(0,    2.66, [('m40', 0.6), ('m27', 2.3)], T[0], pop=True),
  seg(2.66, 5.42, [('m12', 0.2), ('m39', 7.5)], T[1]),
  seg(5.42, 8.65, [('m11', 0.4), ('m19', 1.0)], T[2], sup='1 de 3', sub='risas impresas'),
  seg(8.65, 12.22, [('m26', 5.0), ('m24', 3.2)], T[3], sup='2 de 3', sub='siéntete protagonista'),
  seg(12.22, TOTAL, [('m36', 8.2), ('m35', 1.2), ('m21', 1.0)], T[4], sup='3 de 3', sub='la más top')],
 'varianta': [    # variante A: mismo guion, misma voz y mismos textos, OTROS clips (una sola variable)
  seg(0,    2.66, [('m24', 3.2), ('m25', 1.0)], T[0], pop=True),
  seg(2.66, 5.42, [('m10', 2.0), ('m13', 3.0)], T[1]),
  seg(5.42, 8.65, [('m16', 16.0), ('m12', 2.0)], T[2], sup='1 de 3', sub='risas impresas'),
  seg(8.65, 12.22, [('m40', 0.6), ('m26', 5.0)], T[3], sup='2 de 3', sub='siéntete protagonista'),
  seg(12.22, TOTAL, [('m34', 6.0), ('m36', 8.2), ('m21', 1.0)], T[4], sup='3 de 3', sub='la más top')],
}
NOMBRES = {'principal': 'g7-principal.mp4', 'varianta': 'g7-variante-a-otros-clips.mp4'}

# --- Versiones CON CIERRE (3-dic): voz hasta «…de tus invitados» + «Escríbenos por WhatsApp» (sin precio) ---
vo2 = TMP + 'vo-g7-cierre.mp3'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', R + 'piezas/semana-02/aprobadas/g7-voz.mp3', '-filter_complex',
    '[0:a]atrim=0:15.75,asetpts=PTS-STARTPTS,afade=t=out:st=15.6:d=0.15[a];'
    '[0:a]atrim=19.45:20.77,asetpts=PTS-STARTPTS[b];anullsrc=r=44100:cl=mono,atrim=0:0.35[s];'
    '[a][s][b]concat=n=3:v=0:a=1[o]', '-map', '[o]', vo2], check=True)
T2 = 17.4
W = 'Escríbenos por|*WhatsApp*'
def con_cierre(rec):
    base = [x for x in rec[:-1]]
    ult = rec[-1]
    base.append((ult[0], 16.1, ult[2], ult[3], ult[4]))                 # el espejo llega hasta que termina la voz
    base.append(seg(16.1, T2, [('m40', 2.6)], W))                       # cierre sin precio
    return base
RECETAS['principal-cierre'] = con_cierre(RECETAS['principal'])
RECETAS['varianta-cierre'] = con_cierre(RECETAS['varianta'])
NOMBRES['principal-cierre'] = 'g7-principal-con-cierre.mp4'
NOMBRES['varianta-cierre'] = 'g7-variante-a-con-cierre.mp4'

# --- Versiones con CIERRE NUEVO hablado (3-dic): «¿Quieres tenerlos en tu evento? Escríbenos por WhatsApp y cotiza tu fecha.» ---
# Uso: python3 g7_organico_montaje.py nuevo-principal 1   (o 2 = toma 2)  |  nuevo-varianta 1
def cierre_nuevo(rec, toma):
    voz = R + f'piezas/semana-03/borradores/g7-cierre-toma{toma}.mp3'
    v3 = TMP + f'vo-g7-cierre-nuevo{toma}.mp3'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', R + 'piezas/semana-02/aprobadas/g7-voz.mp3', '-i', voz, '-filter_complex',
        '[0:a]atrim=0:15.75,asetpts=PTS-STARTPTS,afade=t=out:st=15.6:d=0.15,loudnorm=I=-16:TP=-1.5[a];'
        '[1:a]loudnorm=I=-16:TP=-1.5[b];anullsrc=r=44100:cl=mono,atrim=0:0.35[s];[a][s][b]concat=n=3:v=0:a=1[o]', '-map', '[o]', v3], check=True)
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v3]))
    tot = round(dur + 0.1, 2)
    ult = rec[-1]
    q = 16.1 + 1.75    # «¿Quieres tenerlos en tu evento?» termina ~1,6 s después de entrar; «Escríbenos» entra a ~1,8 s
    seg_list = rec[:-1] + [(ult[0], 16.1, ult[2], ult[3], ult[4]),
        seg(16.1, q, [('m40', 2.0)], '¿Quieres tenerlos|en tu *evento*?'),
        seg(q, tot, [('m27', 4.0)], 'Escríbenos por|*WhatsApp*', sub='y cotiza tu fecha')]
    return v3, tot, seg_list

# --- Versión con la voz de Amelia (guion completo, sin precio). Cortes sacados de los tiempos por palabra de ElevenLabs ---
def amelia():
    voz = OUT + 'g7-voz-amelia.mp3'
    tot = 20.58
    sl = [
      seg(0,     3.30, [('m40', 0.6), ('m27', 2.3)], T[0], pop=True),
      seg(3.30,  6.45, [('m12', 0.2), ('m39', 7.5)], T[1]),
      seg(6.45,  9.70, [('m11', 0.4), ('m19', 1.0)], T[2], sup='1 de 3', sub='risas impresas'),
      seg(9.70, 13.17, [('m26', 5.0), ('m24', 3.2)], T[3], sup='2 de 3', sub='siéntete protagonista'),
      seg(13.17, 16.67, [('m36', 8.2), ('m35', 1.2), ('m21', 1.0)], T[4], sup='3 de 3', sub='la más top'),
      seg(16.67, 18.13, [('m40', 2.0)], '¿Quieres tenerlos|en tu *evento*?'),
      seg(18.13, tot, [('m27', 4.0)], 'Escríbenos por|*WhatsApp*', sub='y cotiza tu fecha')]
    build('amelia', voz, tot, sl, mus, OUT + 'g7-principal-voz-amelia.mp4', estilo='A')

# --- Amelia mejorada (3-dic): voz más «cerca del micrófono» (filtros) y 10 % más rápida; cortes = tiempos originales / factor ---
def amelia_mejorada(f=1.10):
    src = OUT + 'g7-voz-amelia.mp3'; voz = OUT + 'g7-voz-amelia-mejorada.mp3'
    cadena = ('highpass=f=110,equalizer=f=250:t=q:w=1.0:g=-3,equalizer=f=3500:t=q:w=1.0:g=3,'
              'highshelf=f=8000:g=2,agate=threshold=0.03:ratio=2:attack=2:release=120:range=0.25,'
              'acompressor=threshold=-21dB:ratio=3.5:attack=5:release=90:makeup=4,'
              f'atempo={f}')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-af', cadena, voz], check=True)
    tot = round(20.58 / f, 2)
    c = lambda x: round(x / f, 2)
    sl = [
      seg(0,       c(3.30),  [('m40', 0.6), ('m27', 2.3)], T[0], pop=True),
      seg(c(3.30), c(6.45),  [('m12', 0.2), ('m39', 7.5)], T[1]),
      seg(c(6.45), c(9.70),  [('m11', 0.4), ('m19', 1.0)], T[2], sup='1 de 3', sub='risas impresas'),
      seg(c(9.70), c(13.17), [('m26', 5.0), ('m24', 3.2)], T[3], sup='2 de 3', sub='siéntete protagonista'),
      seg(c(13.17), c(16.67), [('m36', 8.2), ('m35', 1.2), ('m21', 1.0)], T[4], sup='3 de 3', sub='la más top'),
      seg(c(16.67), c(18.13), [('m40', 2.0)], '¿Quieres tenerlos|en tu *evento*?'),
      seg(c(18.13), tot, [('m27', 4.0)], 'Escríbenos por|*WhatsApp*', sub='y cotiza tu fecha')]
    build('amelia-mejorada', voz, tot, sl, mus, OUT + 'g7-principal-voz-amelia-mejorada.mp4', estilo='A')

if sys.argv[1:2] == ['amelia-mejorada']:
    amelia_mejorada(); sys.exit(0)

if sys.argv[1:2] == ['amelia']:
    amelia(); sys.exit(0)

for k in sys.argv[1:2]:
    if k.startswith('nuevo-'):
        base = RECETAS['principal' if k == 'nuevo-principal' else 'varianta']
        toma = sys.argv[2] if len(sys.argv) > 2 else '1'
        v3, tot, sl = cierre_nuevo(base, toma)
        nombre = ('g7-principal' if k == 'nuevo-principal' else 'g7-variante-a') + f'-cierre-nuevo-toma{toma}.mp4'
        build(k, v3, tot, sl, mus, OUT + nombre, estilo='A'); sys.exit(0)

for k in (sys.argv[1:] or ['principal-cierre', 'varianta-cierre']):
    if k.endswith('cierre'): build(k, vo2, T2, RECETAS[k], mus, OUT + NOMBRES[k], estilo='A')
    else: build(k, vo, TOTAL, RECETAS[k], mus, OUT + NOMBRES[k], estilo='A')

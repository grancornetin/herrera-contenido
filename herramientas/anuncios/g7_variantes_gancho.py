# G7 «3 infaltables»: 4 variantes de GANCHO para probar como trial reels (4-dic).
# Regla: solo cambia el arranque (los primeros ~2,7 s). Misma voz, mismos cortes del resto, mismo cierre hablado.
# Base = g7-principal con cierre nuevo toma 1. Sin precio. Música: disco-funk de la marca (musica-disco-funk.mp3), volumen 0,20, igual en las 4.
# Uso:  python3 g7_variantes_gancho.py        (hace A, B, C y D)   |   python3 g7_variantes_gancho.py B D
import sys, os, subprocess, csv
sys.path.insert(0, '/home/user/herrera-contenido/herramientas/anuncios')
from armar_anuncio import build, F
from PIL import ImageFont

R = '/home/user/herrera-contenido/'
OUT = R + 'piezas/semana-03/borradores/g7-ganchos/'
TMP = os.environ.get('G7_TMP', '/tmp/g7_tmp') + '/'
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
MAX_W = 780
mus = R + 'herramientas/anuncios/musica-disco-funk.mp3'

def fit(main, top=96):
    s = top
    while s > 50:
        f = ImageFont.truetype(F + 'sora-800.ttf', s)
        if max(f.getlength(l.replace('*', '')) for l in main.split('|')) <= MAX_W: return s
        s -= 2
    return s

def seg(t0, t1, clips, main, sup=None, sub=None, pop=False):
    d = {'size': fit(main) if main else 80}
    if sup: d['sup'] = sup
    if sub: d['sub'] = sub
    if pop: d['pop'] = True
    return (t0, t1, clips, main, d)

# Voz: la misma del G7 aprobado (hasta «…de tus invitados») + cierre nuevo toma 1
v3 = TMP + 'vo-g7-cierre-nuevo1.mp3'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', R + 'piezas/semana-02/aprobadas/g7-voz.mp3',
    '-i', R + 'piezas/semana-03/borradores/g7-cierre-toma1.mp3', '-filter_complex',
    '[0:a]atrim=0:15.75,asetpts=PTS-STARTPTS,afade=t=out:st=15.6:d=0.15,loudnorm=I=-16:TP=-1.5[a];'
    '[1:a]loudnorm=I=-16:TP=-1.5[b];anullsrc=r=44100:cl=mono,atrim=0:0.35[s];[a][s][b]concat=n=3:v=0:a=1[o]',
    '-map', '[o]', v3], check=True)
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v3]))
TOT = round(dur + 0.1, 2)

T = ['*3 infaltables*|para tu evento', 'La tercera es|la más *top*', '*Fotocabina*', '*Plataforma 360*', '*Selfie Mirror*']
Q = 16.1 + 1.75

def resto():
    """Todo lo que viene después del arranque: idéntico al G7 principal con cierre nuevo (no se toca)."""
    return [
      seg(2.66, 5.42, [('m12', 0.2), ('m39', 7.5)], T[1]),
      seg(5.42, 8.65, [('m11', 0.4), ('m19', 1.0)], T[2], sup='1 de 3', sub='risas impresas'),
      seg(8.65, 12.22, [('m26', 5.0), ('m24', 3.2)], T[3], sup='2 de 3', sub='siéntete protagonista'),
      seg(12.22, 16.1, [('m36', 8.2), ('m35', 1.2), ('m21', 1.0)], T[4], sup='3 de 3', sub='la más top'),
      seg(16.1, Q, [('m40', 2.0)], '¿Quieres tenerlos|en tu *evento*?'),
      seg(Q, TOT, [('m27', 4.0)], 'Escríbenos por|*WhatsApp*', sub='y cotiza tu fecha')]

ARRANQUES = {
 # A: un solo plano con movimiento (la 360 girando) y el título desde el primer cuadro
 'A': ('Movimiento primero', '*3 infaltables*|para tu evento',
       [seg(0, 2.66, [('m24', 3.2)], T[0], pop=True)]),
 # B: pregunta en pantalla (la voz sigue diciendo el guion de siempre)
 'B': ('Pregunta', '¿Qué no puede faltar en tu evento?',
       [seg(0, 2.66, [('m40', 0.6), ('m27', 2.3)], '¿Qué no puede|faltar en tu *evento*?', pop=True)]),
 # C: número + resultado para el invitado (sin promesas absolutas)
 'C': ('Número y recuerdo', '3 cosas que tus invitados van a recordar',
       [seg(0, 2.66, [('m40', 0.6), ('m27', 2.3)], '*3 cosas* que tus|invitados van a|*recordar*', pop=True)]),
 # D: el plano más llamativo SIN texto el primer segundo; el título entra al segundo 1
 'D': ('Imagen primero', '(sin texto 1 s) y luego: 3 infaltables para tu evento',
       [seg(0, 1.0, [('m24', 3.2)], ''),
        seg(1.0, 2.66, [('m27', 2.3)], T[0], pop=True)]),
 # E y F: alternativas a B pedidas por el dueño (6-dic), mismos clips que B
 'E': ('Afirmación', 'Esto no puede faltar en tu evento',
       [seg(0, 2.66, [('m40', 0.6), ('m27', 2.3)], 'Esto no puede|faltar en tu *evento*', pop=True)]),
 'F': ('Tres cosas', '3 cosas que no pueden faltar en tu evento',
       [seg(0, 2.66, [('m40', 0.6), ('m27', 2.3)], '*3 cosas* que no pueden|faltar en tu *evento*', pop=True)]),
}

if __name__ == '__main__':
    pedidos = [a.upper() for a in sys.argv[1:]] or [k for k in ARRANQUES if k in 'ABCD']
    filas = []
    for k in pedidos:
        nombre, texto, ini = ARRANQUES[k]
        out = OUT + f'g7-gancho-{k.lower()}.mp4'
        build(f'gancho-{k}', v3, TOT, ini + resto(), mus, out, estilo='A')
        subprocess.run(['rm', '-rf', out + '_tmp'])
    for k, (nombre, texto, _) in ARRANQUES.items():
        if os.path.exists(OUT + f'g7-gancho-{k.lower()}.mp4'):
            filas.append([f'g7-gancho-{k.lower()}.mp4', k, nombre, texto, '', '', '', '', '', ''])
    reg = OUT + 'registro.csv'
    cab = ['archivo', 'variante', 'nombre', 'texto_gancho', 'publicado_fecha_hora', 'vistas_24h',
           'saltos_%', 'tiempo_medio_s', 'compartidos', 'guardados']
    with open(reg, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f); w.writerow(cab); w.writerows(filas)
    print('Hecho:', pedidos, 'duracion', TOT)

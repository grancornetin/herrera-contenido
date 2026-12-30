#!/usr/bin/env python3
"""Arma el reel UGC de la Fotocabina (borrador). Uso: python3 armar_video.py"""
import glob, os, re, subprocess, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "../../../.."))
CLIPS = os.path.join(RAIZ, "medios/servicios/fotocabina")
FUENTES = os.path.join(RAIZ, "medios/marca/fuentes")
VOZ = os.path.join(AQUI, "voz-pia-final.mp3")
SALIDA = os.path.join(AQUI, "reel-fotocabina-ugc-v1.mp4")
TMP = tempfile.mkdtemp()
LENTO = 0.88  # las frases sobre clips reales van un poco más pausadas, como Amelia
ENCUADRE = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1"


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


def clip(prefijo):
    return glob.glob(os.path.join(CLIPS, prefijo + "-*.mp4"))[0]


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
                 "format=duration", "-of", "csv=p=0", f]))


def voz(desde, hasta, nombre):
    out = os.path.join(TMP, nombre + ".wav")
    run("-ss", str(desde), "-to", str(hasta), "-i", VOZ,
        "-af", f"atempo={LENTO},loudnorm=I=-16:TP=-1.5,aresample=48000", "-ac", "2", out)
    return out


def real(nombre, tomas, audio):
    """tomas: [(prefijo, inicio, peso)] ; la voz manda la duración."""
    total = dur(audio)
    peso = sum(t[2] for t in tomas)
    args, filtros = [], ""
    for i, (pref, ini, p) in enumerate(tomas):
        args += ["-ss", str(ini), "-t", f"{total * p / peso:.3f}", "-i", clip(pref)]
        filtros += f"[{i}:v]{ENCUADRE},setpts=PTS-STARTPTS[v{i}];"
    n = len(tomas)
    filtros += "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1[v]"
    out = os.path.join(TMP, nombre + ".mp4")
    run(*args, "-i", audio, "-filter_complex", filtros, "-map", "[v]", "-map", f"{n}:a",
        "-t", f"{total:.3f}", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast",
        "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-f", "mov", out)
    return out


def amelia(nombre, archivo, desde, hasta):
    out = os.path.join(TMP, nombre + ".mp4")
    run("-ss", str(desde), "-to", str(hasta), "-i", os.path.join(AQUI, archivo),
        "-vf", ENCUADRE, "-af", "loudnorm=I=-16:TP=-1.5,aresample=48000,apad", "-ac", "2",
        "-t", f"{hasta - desde:.3f}", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast",
        "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-f", "mov", out)
    return out


# (video, frase, voz empieza, voz termina — relativos al tramo, es Amelia)
partes = []


def agregar(video, texto, ini, fin, ia=False):
    partes.append((video, texto, ini, fin, ia))


a1 = voz(0.0, 3.1, "l1")
agregar(real("p1", [("m10", 5.6, 1.6), ("m19", 0.3, 1.6)], a1),
        "Esta es tu señal | para poner | una Fotocabina | en tu evento.", 0.05, dur(a1) - 0.1)
agregar(amelia("p2", "amelia-elegidos.mp4", 0.2, 4.0),
        "Es de nuestros | servicios más elegidos, | y se entiende | al tiro por qué.", 0.1, 3.55, True)
a3 = voz(6.55, 10.65, "l3")
agregar(real("p3", [("m39", 0.5, 1.6), ("m19", 2.5, 1.2), ("m12", 0.2, 1.8)], a3),
        "Entran en grupo, | se disfrazan, | posan, | y se largan a reír.", 0.05, dur(a3) - 0.1)
agregar(amelia("p4", "prueba-labios-tira.mp4", 0.22, 5.4),
        "Y en minutos, | cada uno que participa | tiene su tira impresa, | con el diseño | de tu evento.",
        0.14, 4.95, True)
a5 = voz(15.2, 19.0, "l5")
agregar(real("p5", [("m15", 13.6, 1.5), ("m16", 6.6, 2.0)], a5),
        "Va con cabina inflable | y, si el espacio no da, | instalamos | solo el tótem.", 0.1, dur(a5) - 0.1)
agregar(amelia("p6", "amelia-cierre.mp4", 0.0, 4.6),
        "Matrimonios, | cumpleaños, | empresas… | Escríbenos | por WhatsApp.", 0.05, 4.1, True)


def t(s):
    return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"


eventos, pos, lista = [], 0.0, []
for i, (video, texto, ini, fin, ia) in enumerate(partes):
    d = dur(video)
    trozos = [x.strip() for x in texto.split("|")]
    letras = sum(len(x) for x in trozos)
    c = pos + ini
    for x in trozos:
        largo = (fin - ini) * len(x) / letras
        eventos.append(f"Dialogue: 0,{t(c)},{t(c + largo)},Sub,,0,0,0,,{x}")
        c += largo
    if ia:
        eventos.append(f"Dialogue: 0,{t(pos)},{t(pos + d)},IA,,0,0,0,,Presentadora creada con IA")
    if i == 0:
        eventos.append(f"Dialogue: 0,{t(0)},{t(d)},Titulo,,0,0,0,,Tu señal:\\NFotocabina en tu evento")
    pos += d
    lista.append(video)

ass = os.path.join(TMP, "textos.ass")
with open(ass, "w", encoding="utf-8") as f:
    f.write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Sub,Sora,62,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,6,1,2,100,230,500,1
Style: Titulo,Sora,70,&H00101010,&H00101010,&H00FFFFFF,&H00FFFFFF,-1,0,0,0,100,100,0,0,3,18,0,8,90,90,270,1
Style: IA,Sora,44,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,3,0,7,50,50,240,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
""" + "\n".join(eventos) + "\n")

entradas, pares = [], ""
for i, v in enumerate(lista):
    entradas += ["-i", v]
    pares += f"[{i}:v][{i}:a]"
run(*entradas, "-filter_complex",
    f"{pares}concat=n={len(lista)}:v=1:a=1[v0][a];[v0]ass={ass}:fontsdir={FUENTES}[v]",
    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", SALIDA)
print(SALIDA, round(dur(SALIDA), 2), "s")

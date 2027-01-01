#!/usr/bin/env python3
"""Arma el reel UGC de la Fotocabina (borrador). Uso: python3 armar_video.py"""
import glob, os, re, subprocess, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "../../../.."))
CLIPS = os.path.join(RAIZ, "medios/servicios/fotocabina")
FUENTES = os.path.join(RAIZ, "medios/marca/fuentes")
VOZ = os.path.join(AQUI, "voz-pia-final.mp3")
MUSICA = os.path.join(RAIZ, "herramientas/anuncios/musica-disco-funk.mp3")
BASE = os.path.join(AQUI, "base-sin-textos.mp4")  # voz sola, sirve para sincronizar los textos
SALIDA = os.path.join(AQUI, "reel-fotocabina-ugc-v3.mp4")
TMP = tempfile.mkdtemp()
RITMO = 1.1  # las frases fuera de cámara van más rápidas, para que tengan ritmo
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
        "-af", f"atempo={RITMO},loudnorm=I=-16:TP=-1.5,aresample=48000", "-ac", "2", out)
    return out


def real(nombre, tomas, audio):
    """tomas: [(prefijo, inicio, peso, velocidad opcional)] ; la voz manda la duración."""
    total = dur(audio)
    peso = sum(t[2] for t in tomas)
    args, filtros = [], ""
    for i, (pref, ini, p, *vel) in enumerate(tomas):
        vel = vel[0] if vel else 1.0  # menos de 1 = cámara lenta
        args += ["-ss", str(ini), "-t", f"{total * p / peso * vel:.3f}", "-i", clip(pref)]
        filtros += f"[{i}:v]setpts=(PTS-STARTPTS)/{vel},{ENCUADRE}[v{i}];"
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


a3 = voz(6.55, 10.65, "l3")
a5 = voz(15.2, 19.0, "l5")
PARTES = [
    amelia("p1", "amelia-apertura-v3.mp4", 0.10, 7.30),  # abre ella, sin tira
    real("p3", [("m39", 0.5, 1.2), ("m19", 2.5, 1.0), ("m12", 0.2, 0.9), ("m39", 6.0, 1.0)], a3),
    amelia("p4", "prueba-labios-tira.mp4", 0.26, 5.35),  # aquí aparece la tira
    real("p5", [("m15", 13.6, 1.5), ("m14", 0.0, 2.0, 0.65)], a5),
    amelia("p6", "amelia-cierre-v3.mp4", 0.25, 6.20),
]

entradas, pares = [], ""
for i, v in enumerate(PARTES):
    entradas += ["-i", v]
    pares += f"[{i}:v][{i}:a]"
total = sum(dur(v) for v in PARTES)
run(*entradas, "-filter_complex", f"{pares}concat=n={len(PARTES)}:v=1:a=1[v][a]",
    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", BASE)

cortes = []
t = 0.0
for v in PARTES:
    cortes.append((t, t + dur(v)))
    t += dur(v)
print("base lista", round(total, 2), [(round(a, 2), round(b, 2)) for a, b in cortes])

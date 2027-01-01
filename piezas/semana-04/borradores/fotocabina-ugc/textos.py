#!/usr/bin/env python3
"""Pone subtítulos y música sobre base-sin-textos.mp4.
Uso: python3 textos.py palabras.json salida.mp4
palabras.json: [{"text": "Esta", "start": 0.1, "end": 0.3}, ...]"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "../../../.."))
FUENTES = os.path.join(RAIZ, "medios/marca/fuentes")
MUSICA = os.path.join(RAIZ, "herramientas/anuncios/musica-disco-funk.mp3")
BASE = os.path.join(AQUI, "base-sin-textos.mp4")
W, H, FPS = 1080, 1920, 30
CHAMPAGNE, ESPRESSO, MARFIL = (207, 175, 116), (27, 25, 24), (245, 240, 232)

palabras = json.load(open(sys.argv[1], encoding="utf-8"))
SALIDA = sys.argv[2]
DUR = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
            "format=duration", "-of", "csv=p=0", BASE]))


def letra(peso, tam):
    return ImageFont.truetype(os.path.join(FUENTES, f"sora-{peso}.ttf"), tam)


# grupos de hasta 3 palabras; se corta en la puntuación y en las pausas
grupos, g = [], []
for i, p in enumerate(palabras):
    g.append(p)
    sig = palabras[i + 1] if i + 1 < len(palabras) else None
    largo = sum(len(x["text"]) + 1 for x in g)
    if (sig is None or len(g) == 3 or p["text"][-1] in ",.…?!" or sig["start"] - p["end"] > 0.3
            or largo + len(sig["text"]) > 20):
        grupos.append(g)
        g = []


def sombra(capa, fuerza, desf, radio):
    a = capa.getchannel("A").point(lambda v: min(255, int(v * fuerza)))
    s = Image.new("RGBA", capa.size, (0, 0, 0, 0))
    s.paste((0, 0, 0, 255), (0, desf), a)
    return s.filter(ImageFilter.GaussianBlur(radio))


def subtitulo(grupo, activa):
    """Estilo «Limpio» (elegido el 1-ene): una línea corta, sin caja; la palabra que suena en champagne."""
    f = letra(600, 50)
    textos = [p["text"].strip(",.…") for p in grupo]
    linea = " ".join(textos)
    capa = Image.new("RGBA", (int(f.getlength(linea)) + 80, 140), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    for i, t in enumerate(textos):
        x = 40 + f.getlength("".join(q + " " for q in textos[:i]))
        d.text((x, 70), t, font=f, fill=CHAMPAGNE if i == activa else (255, 255, 255), anchor="lm")
    # halo cerrado + sombra suave, para que el champagne se lea también sobre fondos claros
    final = sombra(capa, 1.1, 2, 3)
    final.alpha_composite(sombra(capa, 0.8, 4, 10))
    final.alpha_composite(capa)
    return final


def poner(cuadro, capa, cx, cy, alfa):
    if alfa < 1:
        capa = capa.copy()
        capa.putalpha(capa.getchannel("A").point(lambda v: int(v * max(alfa, 0))))
    cuadro.alpha_composite(capa, (int(cx - capa.width / 2), int(cy - capa.height / 2)))


cache = {}
overlay = subprocess.Popen(
    ["ffmpeg", "-v", "error", "-y", "-i", BASE, "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
     "-r", str(FPS), "-i", "-", "-stream_loop", "-1", "-i", MUSICA, "-filter_complex",
     "[0:v][1:v]overlay=0:0:shortest=0[v];"
     "[0:a]asplit=2[voz][llave];"
     f"[2:a]atrim=0:{DUR},volume=0.30,afade=t=in:d=0.25,afade=t=out:st={DUR - 0.9}:d=0.9[m];"
     "[m][llave]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=250[md];"
     "[voz][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]",
     "-map", "[v]", "-map", "[a]", "-t", str(DUR), "-c:v", "libx264", "-crf", "20", "-preset", "medium",
     "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", SALIDA],
    stdin=subprocess.PIPE)

for n in range(int(DUR * FPS) + 1):
    t = n / FPS
    cuadro = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for gi, grupo in enumerate(grupos):
        ini = grupo[0]["start"]
        fin = grupo[-1]["end"] + 0.25
        if gi + 1 < len(grupos):
            fin = min(fin, grupos[gi + 1][0]["start"])
        if ini <= t < fin:
            activa = max((i for i, p in enumerate(grupo) if p["start"] <= t), default=0)
            if (gi, activa) not in cache:
                cache[(gi, activa)] = subtitulo(grupo, activa)
            poner(cuadro, cache[(gi, activa)], 540, 1470, min(1.0, 0.35 + (t - ini) / 0.12))
    overlay.stdin.write(cuadro.tobytes())
overlay.stdin.close()
if overlay.wait():
    sys.exit("ffmpeg falló")
print(SALIDA, round(DUR, 2), "s")

#!/usr/bin/env python3
"""Pone título, subtítulos animados y música sobre base-sin-textos.mp4.
Uso: python3 textos.py palabras.json salida.mp4
palabras.json: [{"text": "Esta", "start": 0.1, "end": 0.3}, ...]"""
import json, math, os, subprocess, sys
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


def rebote(x):
    """0..1 con un pequeño sobrepaso, para que la entrada 'salte'."""
    x = min(max(x, 0.0), 1.0)
    return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2


def con_sombra(capa, fuerza=0.55):
    a = capa.getchannel("A").point(lambda v: int(v * fuerza))
    s = Image.new("RGBA", capa.size, (0, 0, 0, 0))
    s.paste((0, 0, 0, 255), (0, 8), a)
    s = s.filter(ImageFilter.GaussianBlur(12))
    s.alpha_composite(capa)
    return s


def subtitulo(grupo, activa):
    f = letra(800, 60)
    textos = [p["text"].upper().strip(",.…") for p in grupo]
    esp, pad = 22, 22
    anchos = [f.getlength(x) for x in textos]
    lineas, lin, ancho = [], [], 0
    for i, a in enumerate(anchos):
        if lin and ancho + a + esp + 2 * pad > 900:
            lineas.append(lin)
            lin, ancho = [], 0
        lin.append(i)
        ancho += a + esp + pad
    lineas.append(lin)
    capa = Image.new("RGBA", (960, 130 * len(lineas) + 80), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    y = 40
    for lin in lineas:
        total = sum(anchos[i] for i in lin) + (esp + pad) * (len(lin) - 1)
        x = (960 - total) / 2
        for i in lin:
            if i == activa:
                d.rounded_rectangle([x - pad, y - 4, x + anchos[i] + pad, y + 100], 26, fill=CHAMPAGNE)
                d.text((x, y + 48), textos[i], font=f, fill=ESPRESSO, anchor="lm")
            else:
                d.text((x, y + 48), textos[i], font=f, fill=MARFIL, anchor="lm",
                       stroke_width=3, stroke_fill=ESPRESSO)
            x += anchos[i] + esp + pad
        y += 130
    return con_sombra(capa)


def espaciado(d, texto, f, cx, cy, sep, color):
    anchos = [f.getlength(c) for c in texto]
    x = cx - (sum(anchos) + sep * (len(texto) - 1)) / 2
    for c, a in zip(texto, anchos):
        d.text((x, cy), c, font=f, fill=color, anchor="lm")
        x += a + sep
    return sum(anchos) + sep * (len(texto) - 1)


def titulo():
    capa = Image.new("RGBA", (W, 520), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    d.rounded_rectangle([90, 40, 990, 430], 44, fill=ESPRESSO + (225,))
    d.rounded_rectangle([108, 58, 972, 412], 30, outline=CHAMPAGNE, width=2)
    ancho = espaciado(d, "TU SEÑAL", letra(600, 38), 540, 118, 14, CHAMPAGNE)
    for lado in (-1, 1):
        x = 540 + lado * (ancho / 2 + 34)
        d.line([x, 118, x + lado * 90, 118], fill=CHAMPAGNE, width=3)
    f = letra(800, 104)
    d.text((540, 228), "Fotocabina", font=f, fill=MARFIL, anchor="mm")
    d.text((540, 340), "en tu evento", font=letra(600, 68), fill=CHAMPAGNE, anchor="mm")
    return con_sombra(capa, 0.4)


def poner(cuadro, capa, cx, cy, escala, alfa):
    if escala != 1:
        capa = capa.resize((max(1, int(capa.width * escala)), max(1, int(capa.height * escala))), Image.LANCZOS)
    if alfa < 1:
        capa = capa.copy()
        capa.putalpha(capa.getchannel("A").point(lambda v: int(v * max(alfa, 0))))
    cuadro.alpha_composite(capa, (int(cx - capa.width / 2), int(cy - capa.height / 2)))


TIT = titulo()
fin_titulo = next((p["end"] for p in palabras if p["text"].lower().startswith("evento")), 3.0) + 0.15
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
    if t < fin_titulo:
        e = rebote(t / 0.35 + 0.35)
        poner(cuadro, TIT, W / 2, 500, 0.82 + 0.18 * e, min(1, (fin_titulo - t) / 0.2))
    for gi, grupo in enumerate(grupos):
        ini = grupo[0]["start"]
        fin = grupo[-1]["end"] + 0.25
        if gi + 1 < len(grupos):
            fin = min(fin, grupos[gi + 1][0]["start"])
        if ini <= t < fin:
            activa = max((i for i, p in enumerate(grupo) if p["start"] <= t), default=0)
            if (gi, activa) not in cache:
                cache[(gi, activa)] = subtitulo(grupo, activa)
            poner(cuadro, cache[(gi, activa)], 480, 1430, 0.8 + 0.2 * rebote((t - ini) / 0.18), 1)
    overlay.stdin.write(cuadro.tobytes())
overlay.stdin.close()
if overlay.wait():
    sys.exit("ffmpeg falló")
print(SALIDA, round(DUR, 2), "s")

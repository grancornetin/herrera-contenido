#!/usr/bin/env python3
"""Subtítulos vivos con HyperFrames (capa transparente) sobre el video sin subtítulos. Único extra: botón de WhatsApp al final.
Uso: python3 motion.py CARPETA_TEMPORAL A|B|C   (A rebote · B marcador · C ola de letras)   (esa carpeta debe tener instalados los paquetes npm hyperframes y gsap)"""
import json, os, shutil, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "../../../.."))
HF = os.path.abspath(sys.argv[1])
ESTILO = sys.argv[2].upper()
PROY = os.path.join(HF, "reel")
LIMPIO = os.path.join(AQUI, "reel-fotocabina-ugc-v3-sin-subtitulos.mp4")
SALIDA = os.path.join(AQUI, f"reel-fotocabina-ugc-v6-{ESTILO}.mp4")
DUR = 25.5
os.makedirs(PROY, exist_ok=True)
for peso in ("600", "700"):
    shutil.copy(os.path.join(RAIZ, f"medios/marca/fuentes/sora-{peso}.ttf"), PROY)
shutil.copy(os.path.join(HF, "node_modules/gsap/dist/gsap.min.js"), PROY)

palabras = json.load(open(os.path.join(AQUI, "palabras.json"), encoding="utf-8"))
grupos, g = [], []
for i, p in enumerate(palabras):
    g.append(p)
    sig = palabras[i + 1] if i + 1 < len(palabras) else None
    largo = sum(len(x["text"]) + 1 for x in g)
    if (sig is None or len(g) == 3 or p["text"][-1] in ",.…?!" or sig["start"] - p["end"] > 0.3
            or largo + len(sig["text"]) > 20):
        grupos.append(g)
        g = []
html, js = [], []


def desde(sel, de, a, t):
    js.append(f'tl.fromTo("{sel}",{json.dumps(de)},{{...{json.dumps(a)},immediateRender:false}},{t:.3f});')


def pon(sel, props, t):
    js.append(f'tl.set("{sel}",{json.dumps(props)},{t:.3f});')


for n, gr in enumerate(grupos):
    ini = gr[0]["start"]
    fin = gr[-1]["end"] + 0.25
    if n + 1 < len(grupos):
        fin = min(fin, grupos[n + 1][0]["start"])
    spans = []
    for k, p in enumerate(gr):
        texto = p["text"].strip(",.…")
        w = f"#w{n}_{k}"
        s = max(p["start"] - 0.04, ini)
        sig = max(gr[k + 1]["start"] - 0.04, s + 0.01) if k + 1 < len(gr) else None
        entra = ini + 0.05 * k
        activa = max(s, entra + 0.18)
        cuerpo_w = texto
        if ESTILO == "A":  # rebote elástico: cada palabra cae girada y la que suena crece
            giro = (-7, 6, -4)[k % 3]
            desde(w, {"opacity": 0, "scale": 0.3, "y": 45, "rotation": giro * 2},
                  {"opacity": 1, "scale": 1, "y": 0, "rotation": 0, "duration": 0.3, "ease": "elastic.out(1,0.6)"}, entra)
            js.append(f'tl.to("{w}",{{scale:1.08,rotation:{giro * 0.5},color:"#CFAF74",duration:0.14,ease:"back.out(3)"}},{max(s, entra + 0.31):.3f});')
            if sig:
                js.append(f'tl.to("{w}",{{scale:1,rotation:0,color:"#FFFFFF",duration:0.1}},{max(sig, max(s, entra + 0.31) + 0.14):.3f});')
        elif ESTILO == "B":  # marcador champagne que se desliza detrás de la palabra que suena
            cuerpo_w = f'<u></u><em>{texto}</em>'
            desde(w, {"opacity": 0, "y": 34, "skewY": 7},
                  {"opacity": 1, "y": 0, "skewY": 0, "duration": 0.26, "ease": "power4.out"}, entra)
            desde(w + " u", {"scaleX": 0, "transformOrigin": "left center"},
                  {"scaleX": 1, "duration": 0.16, "ease": "power3.out"}, activa)
            pon(w + " em", {"color": "#1B1918", "webkitTextStrokeColor": "rgba(0,0,0,0)", "textShadow": "none"}, activa + 0.05)
            if sig:
                sale = max(sig, activa + 0.12)
                desde(w + " u", {"scaleX": 1, "transformOrigin": "right center"},
                      {"scaleX": 0, "duration": 0.12, "ease": "power2.in"}, sale)
                pon(w + " em", {"color": "#FFFFFF", "webkitTextStrokeColor": "rgba(27,25,24,.75)",
                                "textShadow": "0 4px 16px rgba(0,0,0,.55)"}, sale + 0.04)
        else:  # C: las letras entran en ola y la palabra que suena vuelve a ondular
            cuerpo_w = "".join(f"<s>{c}</s>" for c in texto)
            desde(w + " s", {"opacity": 0, "y": 30, "scaleY": 1.6},
                  {"opacity": 1, "y": 0, "scaleY": 1, "duration": 0.28, "ease": "back.out(3)", "stagger": 0.018}, ini + 0.07 * k)
            pon(w + " s", {"color": "#CFAF74"}, s)
            js.append(f'tl.to("{w} s",{{y:-14,duration:0.09,yoyo:true,repeat:1,stagger:0.022,ease:"sine.inOut"}},{max(s, ini + 0.07 * k + 0.5):.3f});')
            if sig:
                pon(w + " s", {"color": "#FFFFFF"}, sig)
        spans.append(f'<span id="w{n}_{k}" class="p">{cuerpo_w}</span>')
    html.append(f'<div class="g" id="g{n}">{"".join(spans)}</div>')
    pon(f"#g{n}", {"visibility": "visible"}, ini)
    js.append(f'tl.to("#g{n}",{{autoAlpha:0,y:-18,duration:0.08}},{max(ini, fin - 0.08):.3f});')

WA = ('<svg viewBox="0 0 32 32" width="46" height="46" fill="none" stroke="#1B1918" stroke-width="2.4">'
      '<path d="M16 4a12 12 0 0 0-10.3 18L4 28l6.200-1.600A12 12 0 1 0 16 4z"/>'
      '<path d="M11.500 11c.3-.8 1.500-1 2-.2l1.200 2.700-1 1.400c1 2 2.600 3.500 4.600 4.400l1.200-1.200 2.700 1.300c0 1.700-1.700 2.600-3.200 2.300-4.300-.8-8.300-5-8.500-8.700 0-.800.3-1.500 1-2z" fill="#1B1918" stroke="none"/></svg>')
desde("#cta", {"autoAlpha": 0, "y": 60, "scale": 0.9}, {"autoAlpha": 1, "y": 0, "scale": 1, "duration": 0.45, "ease": "back.out(1.7)"}, 22.5)
js.append('tl.to("#cta",{scale:1.05,duration:0.28,yoyo:true,repeat:3,ease:"sine.inOut"},23.6);')

doc = f'''<!doctype html>
<html lang="es"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="gsap.min.js"></script>
<style>
@font-face{{font-family:S6;src:url(sora-600.ttf)}}
@font-face{{font-family:S7;src:url(sora-700.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:transparent}}
#root{{position:relative;width:1080px;height:1920px}}
.g{{position:absolute;left:0;top:1420px;width:1080px;height:110px;display:flex;justify-content:center;align-items:center;gap:{26 if ESTILO == "B" else 34 if ESTILO == "A" else 22}px;visibility:hidden}}
.p{{position:relative;display:inline-block;font:{54 if ESTILO == "B" else 56}px S7;color:#fff;white-space:nowrap;-webkit-text-stroke:7px rgba(27,25,24,.75);paint-order:stroke fill;text-shadow:0 4px 16px rgba(0,0,0,.55)}}
.p s{{display:inline-block;text-decoration:none;position:relative}}
.p em{{position:relative;font-style:normal}}
.p u{{position:absolute;left:-12px;right:-12px;top:-2px;bottom:-4px;border-radius:12px;background:#CFAF74;transform:scaleX(0)}}
#cta{{position:absolute;top:1560px;left:0;width:1080px;display:flex;justify-content:center;visibility:hidden}}
#cta span{{display:flex;align-items:center;gap:18px;font:38px S7;color:#1B1918;background:#CFAF74;border-radius:60px;padding:24px 42px;box-shadow:0 10px 30px rgba(0,0,0,.35)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{"".join(html)}
<div id="cta"><span>{WA}Escríbenos por WhatsApp</span></div>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
tl.set({{}}, {{}}, {DUR});
window.__timelines["main"] = tl;
</script></body></html>'''
open(os.path.join(PROY, "index.html"), "w", encoding="utf-8").write(doc)

capa = os.path.join(HF, "capa.mov")
env = dict(os.environ, HYPERFRAMES_NO_TELEMETRY="1", DO_NOT_TRACK="1")
env.setdefault("HYPERFRAMES_BROWSER_PATH", "/opt/pw-browsers/chromium_headless_shell")
subprocess.run(["npx", "hyperframes", "render", PROY, "--format", "mov", "--fps", "30", "-o", capa],
               cwd=HF, env=env, check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", LIMPIO, "-i", capa, "-filter_complex",
                "[0:v][1:v]overlay=0:0:eof_action=pass[v]", "-map", "[v]", "-map", "0:a", "-c:v", "libx264",
                "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy",
                "-movflags", "+faststart", SALIDA], check=True)
print(SALIDA)

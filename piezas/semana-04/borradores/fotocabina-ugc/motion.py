#!/usr/bin/env python3
"""Subtítulos cinéticos y motion graphics con HyperFrames (capa transparente) sobre el video sin subtítulos.
Uso: python3 motion.py CARPETA_TEMPORAL   (esa carpeta debe tener instalados los paquetes npm hyperframes y gsap)"""
import json, os, shutil, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "../../../.."))
HF = os.path.abspath(sys.argv[1])
PROY = os.path.join(HF, "reel")
LIMPIO = os.path.join(AQUI, "reel-fotocabina-ugc-v3-sin-subtitulos.mp4")
SALIDA = os.path.join(AQUI, "reel-fotocabina-ugc-v5-motion.mp4")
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
CLAVE = {"fotocabina", "disfrazan", "reír", "impresa", "tótem", "whatsapp"}  # estas crecen

html, js = [], []
for n, gr in enumerate(grupos):
    ini = gr[0]["start"]
    fin = gr[-1]["end"] + 0.25
    if n + 1 < len(grupos):
        fin = min(fin, grupos[n + 1][0]["start"])
    spans = []
    for k, p in enumerate(gr):
        texto = p["text"].strip(",.…")
        clave = texto.lower() in CLAVE
        spans.append(f'<span id="w{n}_{k}" class="p{" k" if clave else ""}">{texto}</span>')
        s = max(p["start"] - 0.04, ini)
        entra = ini + 0.05 * k  # la frase entra completa (queda centrada), palabra tras palabra
        js.append(f'tl.fromTo("#w{n}_{k}",{{autoAlpha:0,y:30,scale:0.8,filter:"blur(8px)"}},'
                  f'{{autoAlpha:1,y:0,scale:1,filter:"blur(0px)",duration:0.2,ease:"back.out(2.2)"}},{entra:.3f});')
        js.append(f'tl.fromTo("#w{n}_{k}",{{y:0}},{{y:-10,duration:0.09,yoyo:true,repeat:1,immediateRender:false}},{max(s, entra + 0.2):.3f});')
        js.append(f'tl.set("#w{n}_{k}",{{color:"#CFAF74"}},{s:.3f});')
        if k + 1 < len(gr):
            js.append(f'tl.set("#w{n}_{k}",{{color:"#FFFFFF"}},{max(gr[k + 1]["start"] - 0.04, s + 0.01):.3f});')
    html.append(f'<div class="g" id="g{n}">{"".join(spans)}</div>')
    js.append(f'tl.set("#g{n}",{{autoAlpha:1,y:0}},{ini:.3f});')
    js.append(f'tl.to("#g{n}",{{autoAlpha:0,y:-16,duration:0.08}},{max(ini, fin - 0.08):.3f});')

# flash de cámara en los cortes a clips reales
for t in (7.2, 8.30, 9.22, 10.05, 16.07, 17.55):
    js.append(f'tl.fromTo("#flash",{{opacity:0.75}},{{opacity:0,duration:0.22,ease:"power2.out",immediateRender:false}},{t});')
# marco de visor sobre los clips reales
for a, b in ((7.2, 10.97), (16.07, 19.53)):
    js.append(f'tl.fromTo("#visor",{{autoAlpha:0,scale:1.08}},{{autoAlpha:1,scale:1,duration:0.35,ease:"power3.out",immediateRender:false}},{a + 0.05});')
    js.append(f'tl.to("#visor",{{autoAlpha:0,duration:0.15}},{b - 0.15});')


def etiqueta(ident, a, b):
    js.append(f'tl.fromTo("#{ident}",{{autoAlpha:0,y:-30}},{{autoAlpha:1,y:0,duration:0.35,ease:"back.out(1.8)",immediateRender:false}},{a});')
    js.append(f'tl.fromTo("#{ident} i",{{scaleX:0}},{{scaleX:1,duration:0.4,ease:"power3.out",immediateRender:false}},{a + 0.2});')
    js.append(f'tl.to("#{ident}",{{autoAlpha:0,y:-20,duration:0.15}},{b - 0.15});')


etiqueta("e1", 16.15, 17.55)
etiqueta("e2", 17.65, 19.50)
js.append('tl.fromTo("#cta",{autoAlpha:0,y:60,scale:0.9},{autoAlpha:1,y:0,scale:1,duration:0.45,ease:"back.out(1.7)",immediateRender:false},22.5);')
js.append('tl.to("#cta",{scale:1.05,duration:0.28,yoyo:true,repeat:3,ease:"sine.inOut"},23.6);')

WA = ('<svg viewBox="0 0 32 32" width="46" height="46" fill="none" stroke="#1B1918" stroke-width="2.4">'
      '<path d="M16 4a12 12 0 0 0-10.3 18L4 28l6.200-1.600A12 12 0 1 0 16 4z"/>'
      '<path d="M11.500 11c.3-.8 1.500-1 2-.2l1.200 2.700-1 1.400c1 2 2.600 3.500 4.600 4.400l1.200-1.200 2.700 1.300c0 1.700-1.700 2.600-3.200 2.300-4.300-.8-8.300-5-8.500-8.700 0-.800.3-1.500 1-2z" fill="#1B1918" stroke="none"/></svg>')

doc = f'''<!doctype html>
<html lang="es"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="gsap.min.js"></script>
<style>
@font-face{{font-family:S6;src:url(sora-600.ttf)}}
@font-face{{font-family:S7;src:url(sora-700.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:transparent}}
#root{{position:relative;width:1080px;height:1920px}}
.g{{position:absolute;left:0;top:1420px;width:1080px;height:110px;display:flex;justify-content:center;align-items:center;gap:20px;visibility:hidden}}
.p{{font:52px S6;color:#fff;visibility:hidden;white-space:nowrap;-webkit-text-stroke:7px rgba(27,25,24,.75);paint-order:stroke fill;text-shadow:0 4px 16px rgba(0,0,0,.55)}}
.p.k{{font:66px S7}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0}}
#visor{{position:absolute;left:56px;top:230px;width:968px;height:1340px;visibility:hidden}}
#visor b{{position:absolute;width:86px;height:86px;border:0 solid #CFAF74}}
#visor b:nth-child(1){{left:0;top:0;border-left-width:7px;border-top-width:7px}}
#visor b:nth-child(2){{right:0;top:0;border-right-width:7px;border-top-width:7px}}
#visor b:nth-child(3){{left:0;bottom:0;border-left-width:7px;border-bottom-width:7px}}
#visor b:nth-child(4){{right:0;bottom:0;border-right-width:7px;border-bottom-width:7px}}
.e{{position:absolute;top:290px;left:0;width:1080px;display:flex;justify-content:center;visibility:hidden}}
.e span{{position:relative;font:44px S7;color:#1B1918;background:#F5F0E8;border-radius:18px;padding:22px 38px 28px;box-shadow:0 10px 30px rgba(0,0,0,.3)}}
.e i{{position:absolute;left:38px;right:38px;bottom:14px;height:6px;border-radius:3px;background:#CFAF74;transform-origin:left}}
#cta{{position:absolute;top:1560px;left:0;width:1080px;display:flex;justify-content:center;visibility:hidden}}
#cta span{{display:flex;align-items:center;gap:18px;font:38px S7;color:#1B1918;background:#CFAF74;border-radius:60px;padding:24px 42px;box-shadow:0 10px 30px rgba(0,0,0,.35)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
<div id="visor"><b></b><b></b><b></b><b></b></div>
{"".join(html)}
<div class="e" id="e1"><span>Cabina inflable<i></i></span></div>
<div class="e" id="e2"><span>o solo el tótem<i></i></span></div>
<div id="cta"><span>{WA}Escríbenos por WhatsApp</span></div>
<div id="flash"></div>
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

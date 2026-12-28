"""Opciones 1 y 4 (cara del Soul): repone la tira original y el logo correcto. Correr desde la raíz del repo."""
import runpy
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

D = 'piezas/semana-04/borradores/fotocabina-ugc'
tira = runpy.run_path(f'{D}/armar_tira.py')['a']
logo = Image.open(f'{D}/amelia-foto-a.jpg').convert('RGB').crop((995, 1512, 1140, 1650))

def coefs(dst, src):
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        b += [u, v]
    return list(np.linalg.solve(A, b))

def armar(n, esquinas, dedos, origen, caja_hp, centro, escala):
    base = Image.open(f'{D}/amelia-op{n}-base.jpg').convert('RGB')
    k = base.width / 864
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    Z = lambda pts: P([(origen[0] + x / 4, origen[1] + y / 4) for x, y in pts])  # medidas sobre el acercamiento x4
    # logo de la polera: borrar el incompleto y pegar el logo completo
    a = np.array(base)
    hp = np.zeros(a.shape[:2], np.uint8)
    x0, y0, x1, y1 = (int(v * k) for v in caja_hp)
    z = a[y0:y1, x0:x1].astype(int)
    hp[y0:y1, x0:x1] = (((z[..., 0] > 80) & (z[..., 0] - z[..., 2] > 40)) * 255).astype(np.uint8)
    hp = cv2.dilate(hp, np.ones((11, 11), np.uint8))
    # que el relleno no arrastre el blanco de la tira: se tapa con el color de la polera solo para calcularlo
    cerca = Image.new('L', base.size, 0)
    ImageDraw.Draw(cerca).polygon(Z(esquinas), fill=255)
    cerca = np.array(cerca.filter(ImageFilter.MaxFilter(15))) > 0
    tela = np.median(a[y0:y1, x0:x1][hp[y0:y1, x0:x1] == 0], axis=0)
    copia = a.copy()
    copia[cerca] = tela
    limpio = cv2.inpaint(copia, hp, 7, cv2.INPAINT_TELEA)
    a[hp > 0] = limpio[hp > 0]
    base = Image.fromarray(a)
    lg = logo.resize((round(logo.width * escala), round(logo.height * escala)), Image.LANCZOS)
    m = lg.convert('L').point(lambda v: 255 if v > 55 else 0).filter(ImageFilter.GaussianBlur(0.8))
    base.paste(lg, (round(centro[0] * k - lg.width / 2), round(centro[1] * k - lg.height / 2)), m)
    # tira original
    s = ImageChops.multiply(tira, Image.new('RGB', tira.size, (244, 240, 236)))
    quad = Z(esquinas)
    w, h = s.size
    warp = s.transform(base.size, Image.PERSPECTIVE, coefs(quad, [(0, 0), (w, 0), (w, h), (0, h)]),
                       Image.BICUBIC, fillcolor=(244, 240, 236)).filter(ImageFilter.GaussianBlur(0.6))
    mask = Image.new('L', base.size, 0)
    d = ImageDraw.Draw(mask)
    d.polygon(quad, fill=255)
    for dedo in dedos:
        d.polygon(Z(dedo), fill=0)
    base.paste(warp, (0, 0), mask.filter(ImageFilter.GaussianBlur(0.8)))
    base.save(f'{D}/amelia-op{n}.jpg', quality=95, subsampling=0)

armar(4, [(243, 175), (628, 205), (524, 1169), (156, 1131)],
      [[(452, 172), (482, 142), (560, 100), (760, 60), (760, 520), (660, 470), (615, 440), (584, 428), (578, 390),
        (602, 325), (555, 338), (505, 336), (490, 303), (510, 258), (552, 208), (500, 196), (462, 188)]],
      (450, 460), (540, 740, 620, 820), (562, 792), 0.95)
armar(1, [(1210, 52), (1562, 347), (783, 1289), (436, 1005)],
      [[(560, 470), (715, 550), (775, 580), (812, 618), (812, 638), (785, 648), (720, 640), (640, 600), (560, 530)],
       [(430, 640), (545, 835), (572, 880), (572, 930), (545, 935), (512, 912), (488, 850), (430, 760)]],
      (270, 390), (280, 690, 350, 760), (316, 730), 0.8)

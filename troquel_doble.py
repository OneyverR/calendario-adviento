"""
Troquel de PARED DOBLE autotrabable (fiel al dibujo a mano v2).

Estructura:
  - BASE al centro.
  - 4 LADOS-A (paredes verticales), todos del mismo alto H.
  - Cada lado-A lleva un LADO-B (pestana) que se dobla HACIA ADENTRO -> pared doble.
  - LADO 1-B y LADO 3-B: 3 pestanas pequenas (izq, der y borde exterior "pestana
    doble"), dobladas hacia adentro. Las de los costados ENCAJAN en las ranuras.
  - LADO 2-B y LADO 4-B: 2 RANURAS (cortes) en sus costados que reciben esas pestanas.
  - 4 ESQUINAS: gusset con DOBLEZ DIAGONAL 45 y CHAFLAN ("corte en triangulo"),
    se dobla hacia adentro y permite trabar.

Lineas: NEGRO = corte | AZUL punteado = doblez/hendido | DORADO = referencia.
Imprimir al 100% (mm).
"""

import os

C_CUT = "#111111"; C_FOLD = "#1C6FB0"; C_HATCH = "#C9A24B"
C_DIM = "#9a8c73"; C_TEXT = "#333333"
SW_CUT = 0.6; SW_FOLD = 0.5; SW_HATCH = 0.25; SW_DIM = 0.25
PAD = 26.0; TOP = 36.0; BOT = 30.0; FS = 5.0

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plantillas")


def _ln(a, b, c, d, color, sw, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{a:.2f}" y1="{b:.2f}" x2="{c:.2f}" y2="{d:.2f}" '
            f'stroke="{color}" stroke-width="{sw}" stroke-linecap="round"{da}/>')


def _txt(x, y, s, size=FS, color=C_TEXT, anchor="middle", rot=None, weight="normal"):
    tr = f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot is not None else ""
    return (f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" font-family="sans-serif"{tr}>{s}</text>')


def _rect_cuts(x0, y0, x1, y1, skip=()):
    """4 lados de un rectangulo como cortes, saltando los indicados ('T','B','L','R')."""
    seg = {'T': (x0, y0, x1, y0), 'B': (x0, y1, x1, y1),
           'L': (x0, y0, x0, y1), 'R': (x1, y0, x1, y1)}
    return [v for k, v in seg.items() if k not in skip]


def _hatch(x0, y0, x1, y1, n=4):
    out = []
    for i in range(1, n + 1):
        t = i / (n + 1)
        out.append(_ln(x0, y0 + (y1 - y0) * t, x1, y0 + (y1 - y0) * t, C_HATCH, SW_HATCH))
    return out


def build(W, D, H, Hb=None, pd=12.0, ch=16.0, titulo="Caja ejemplo",
          bg_fill=None, top_image=None, top_svg=None, top_rotate=90, bleed=3.0, print_mode=False):
    if Hb is None:
        Hb = round(0.9 * H, 1)                 # alto de la pestana B (pared interior)
    tabLen = round(min(0.5 * Hb, 0.32 * min(W, D)), 1)   # pestana: nunca mayor que el flap
    tabOut = round(min(16.0, 0.16 * H), 1)               # cuanto sobresale
    slotLen = round(min(tabLen + 4, Hb - 10), 1)         # ranura: siempre dentro del flap
    slotD = 4.0                                          # grosor de ranura
    slotIn = round(min(14.0, 0.12 * min(W, D)), 1)       # separacion desde el borde

    # lineas de la cruz
    x0, x1, x2, x3, x4, x5 = 0.0, Hb, Hb + H, Hb + H + W, Hb + 2 * H + W, 2 * Hb + 2 * H + W
    y0, y1, y2, y3 = 0.0, pd, pd + Hb, pd + Hb + H
    y4, y5, y6, y7 = y3 + D, y3 + D + H, y3 + D + H + Hb, y3 + D + H + Hb + pd

    cuts, folds, hatch, labels, dims = [], [], [], [], []

    # ===================== DOBLECES (azul) =====================
    folds += [(x2, y3, x3, y3), (x2, y4, x3, y4), (x2, y3, x2, y4), (x3, y3, x3, y4)]  # base<->lados A
    folds += [(x2, y2, x3, y2), (x2, y5, x3, y5)]        # 3A<->3B , 1A<->1B
    folds += [(x1, y3, x1, y4), (x4, y3, x4, y4)]        # 4A<->4B , 2A<->2B
    folds += [(x2, y1, x3, y1), (x2, y6, x3, y6)]        # 3B<->pdoble , 1B<->pdoble
    # diagonales de gusset (45) en las 4 esquinas; terminan en el chaflan (no lo invaden)
    folds += [(x2, y3, x1 + ch / 2, y2 + ch / 2), (x3, y3, x4 - ch / 2, y2 + ch / 2),
              (x2, y4, x1 + ch / 2, y5 - ch / 2), (x3, y4, x4 - ch / 2, y5 - ch / 2)]
    # bisagra de la gusset con la pared horizontal (4A arriba/abajo, 2A arriba/abajo)
    folds += [(x1, y3, x2, y3), (x3, y3, x4, y3)]        # (comparten linea con base<->3A? no: y3 x[x1,x2] y x[x3,x4])
    folds += [(x1, y4, x2, y4), (x3, y4, x4, y4)]

    # bandas de pestana (tabs) en 3B y 1B
    tb0, tb1 = y1 + (Hb - tabLen) / 2, y1 + (Hb - tabLen) / 2 + tabLen
    cb0, cb1 = y5 + (Hb - tabLen) / 2, y5 + (Hb - tabLen) / 2 + tabLen
    folds += [(x2, tb0, x2, tb1), (x3, tb0, x3, tb1)]    # 3B orejas izq/der
    folds += [(x2, cb0, x2, cb1), (x3, cb0, x3, cb1)]    # 1B orejas izq/der

    # ===================== CORTES (negro) =====================
    # BASE: sin cortes (todo doblez)
    # --- Paredes A verticales (3A,1A): costados libres ---
    cuts += [(x2, y2, x2, y3), (x3, y2, x3, y3)]         # 3A izq/der
    cuts += [(x2, y4, x2, y5), (x3, y4, x3, y5)]         # 1A izq/der
    # --- 3B + pestana doble + 2 orejas ---
    cuts += _rect_cuts(x2, y0, x3, y1, skip=('B',))      # pdoble sup (menos doblez inferior)
    cuts += [(x2, y1, x2, tb0), (x2, tb1, x2, y2)]       # 3B costado izq (menos oreja)
    cuts += [(x3, y1, x3, tb0), (x3, tb1, x3, y2)]       # 3B costado der
    cuts += [(x2, tb0, x2 - tabOut, tb0), (x2 - tabOut, tb0, x2 - tabOut, tb1), (x2 - tabOut, tb1, x2, tb1)]
    cuts += [(x3, tb0, x3 + tabOut, tb0), (x3 + tabOut, tb0, x3 + tabOut, tb1), (x3 + tabOut, tb1, x3, tb1)]
    # --- 1B + pestana doble + 2 orejas ---
    cuts += _rect_cuts(x2, y6, x3, y7, skip=('T',))      # pdoble inf (menos doblez superior)
    cuts += [(x2, y5, x2, cb0), (x2, cb1, x2, y6)]
    cuts += [(x3, y5, x3, cb0), (x3, cb1, x3, y6)]
    cuts += [(x2, cb0, x2 - tabOut, cb0), (x2 - tabOut, cb0, x2 - tabOut, cb1), (x2 - tabOut, cb1, x2, cb1)]
    cuts += [(x3, cb0, x3 + tabOut, cb0), (x3 + tabOut, cb0, x3 + tabOut, cb1), (x3 + tabOut, cb1, x3, cb1)]
    # --- 4B (izq) y 2B (der): borde exterior + costados libres ---
    cuts += _rect_cuts(x0, y3, x1, y4, skip=('R',))      # 4B: T,B,L (R es doblez a 4A)
    cuts += _rect_cuts(x4, y3, x5, y4, skip=('L',))      # 2B: T,B,R
    # RANURAS (cortes) en 4B y 2B, en sus costados (arriba/abajo), reciben las orejas
    def slot(xa, ya):  # ranura horizontal: rectangulo fino
        return [(xa, ya, xa + slotLen, ya), (xa + slotLen, ya, xa + slotLen, ya + slotD),
                (xa + slotLen, ya + slotD, xa, ya + slotD), (xa, ya + slotD, xa, ya)]
    # 4B: ranura cerca de arriba y de abajo (centradas en el largo del tab)
    sx4 = x0 + (Hb - slotLen) / 2
    cuts += slot(sx4, y3 + slotIn); hatch += _hatch(sx4, y3 + slotIn, sx4 + slotLen, y3 + slotIn + slotD)
    cuts += slot(sx4, y4 - slotIn - slotD); hatch += _hatch(sx4, y4 - slotIn - slotD, sx4 + slotLen, y4 - slotIn)
    sx2 = x4 + (Hb - slotLen) / 2
    cuts += slot(sx2, y3 + slotIn); hatch += _hatch(sx2, y3 + slotIn, sx2 + slotLen, y3 + slotIn + slotD)
    cuts += slot(sx2, y4 - slotIn - slotD); hatch += _hatch(sx2, y4 - slotIn - slotD, sx2 + slotLen, y4 - slotIn)
    # --- Gussets de esquina: borde exterior + CHAFLAN ("corte en triangulo") ---
    # TL [x1,x2]x[y2,y3] unido a 4A (abajo y3) y a 3A por ranura (x2)
    cuts += [(x1 + ch, y2, x2, y2)]                      # borde sup
    cuts += [(x1, y2 + ch, x1, y3)]                      # borde izq
    cuts += [(x1, y2 + ch, x1 + ch, y2)]                 # chaflan
    # TR [x3,x4]x[y2,y3] unido a 2A
    cuts += [(x3, y2, x4 - ch, y2)]
    cuts += [(x4, y2 + ch, x4, y3)]
    cuts += [(x4 - ch, y2, x4, y2 + ch)]
    # BL [x1,x2]x[y4,y5] unido a 4A
    cuts += [(x1 + ch, y5, x2, y5)]
    cuts += [(x1, y5 - ch, x1, y4)]
    cuts += [(x1, y5 - ch, x1 + ch, y5)]
    # BR
    cuts += [(x3, y5, x4 - ch, y5)]
    cuts += [(x4, y5 - ch, x4, y4)]
    cuts += [(x4 - ch, y5, x4, y5 - ch)]

    # rayado de gussets: lineas paralelas a la diagonal (marca el triangulo que se pliega)
    def ghatch(ix, iy, ox, oy, n=3):   # (ix,iy)=vertice interior, (ox,oy)=exterior
        out = []
        for i in range(1, n + 1):
            t = i / (n + 1)
            out.append(_ln(ix + (ox - ix) * t, iy, ix, iy + (oy - iy) * t, C_HATCH, SW_HATCH))
        return out
    hatch += ghatch(x2, y3, x1, y2) + ghatch(x3, y3, x4, y2)
    hatch += ghatch(x2, y4, x1, y5) + ghatch(x3, y4, x4, y5)

    # ===================== ETIQUETAS =====================
    labels.append(_txt((x2 + x3) / 2, (y3 + y4) / 2 + 2, "BASE", FS + 3, weight="bold"))
    labels.append(_txt((x2 + x3) / 2, (y3 + y4) / 2 + 10, f"{W:.0f} x {D:.0f}", FS, C_DIM))
    labels.append(_txt((x2 + x3) / 2, (y2 + y3) / 2, "lado 3-A", FS))
    labels.append(_txt((x2 + x3) / 2, (y1 + y2) / 2, "lado 3-B", FS - 0.5))
    labels.append(_txt((x2 + x3) / 2, (y4 + y5) / 2, "lado 1-A", FS))
    labels.append(_txt((x2 + x3) / 2, (y5 + y6) / 2, "lado 1-B", FS - 0.5))
    labels.append(_txt((x1 + x2) / 2, (y3 + y4) / 2, "lado 4-A", FS, rot=90))
    labels.append(_txt((x0 + x1) / 2, (y3 + y4) / 2, "lado 4-B", FS - 0.5, rot=90))
    labels.append(_txt((x3 + x4) / 2, (y3 + y4) / 2, "lado 2-A", FS, rot=90))
    labels.append(_txt((x4 + x5) / 2, (y3 + y4) / 2, "lado 2-B", FS - 0.5, rot=90))

    # ===================== COTAS =====================
    def dim_h(xa, xb, y, t):
        dims.append(_ln(xa, y, xb, y, C_DIM, SW_DIM))
        dims.extend([_ln(xa, y - 2, xa, y + 2, C_DIM, SW_DIM), _ln(xb, y - 2, xb, y + 2, C_DIM, SW_DIM)])
        dims.append(_txt((xa + xb) / 2, y - 2, t, FS - 1.3, C_DIM))
    dim_h(x2, x3, y3 - 3, f"{W:.0f}")

    # ===================== SVG =====================
    net_w, net_h = x5, y7
    svg_w, svg_h = net_w + 2 * PAD, net_h + TOP + BOT

    # ----- MODO IMPRENTA: color a sangre + imagen en la base + solo corte/doblez -----
    if print_mode:
        defs = ""
        art = [f'<rect x="{-bleed:.2f}" y="{-bleed:.2f}" width="{net_w + 2 * bleed:.2f}" '
               f'height="{net_h + 2 * bleed:.2f}" fill="{bg_fill or "#ffffff"}"/>']
        if top_image or top_svg:
            defs = (f'<defs><clipPath id="bp"><rect x="{x2:.2f}" y="{y3:.2f}" '
                    f'width="{W:.2f}" height="{D:.2f}"/></clipPath></defs>')
        if top_svg:
            # arte VECTORIAL incrustado en el panel BASE (nitido, sin rasterizar).
            inner, aw, ah = top_svg
            art.append(f'<g clip-path="url(#bp)">'
                       f'<g transform="translate({x2:.2f},{y3:.2f}) scale({W / aw:.5f},{D / ah:.5f})">'
                       f'{inner}</g></g>')
        elif top_image:
            # imagen en el panel BASE (la cara superior). top_rotate=90 para imagen
            # retrato en panel apaisado (caja principal); 0 si ya viene orientada.
            if top_rotate == 90:
                art.append(f'<g clip-path="url(#bp)">'
                           f'<g transform="translate({x2:.2f},{y3:.2f}) translate({W:.2f},0) rotate(90)">'
                           f'<image x="0" y="0" width="{D:.2f}" height="{W:.2f}" '
                           f'preserveAspectRatio="xMidYMid slice" xlink:href="{top_image}"/></g></g>')
            else:
                art.append(f'<g clip-path="url(#bp)">'
                           f'<image x="{x2:.2f}" y="{y3:.2f}" width="{W:.2f}" height="{D:.2f}" '
                           f'preserveAspectRatio="xMidYMid slice" xlink:href="{top_image}"/></g>')
        elp = [f'<g transform="translate({PAD:.2f},{TOP:.2f})">']
        elp += art
        for s in folds:
            elp.append(_ln(*s, C_FOLD, SW_FOLD, dash="3 2"))
        for s in cuts:
            elp.append(_ln(*s, C_CUT, SW_CUT))
        elp.append('</g>')
        header = (_txt(PAD, 15, f"{titulo}", FS + 3, C_TEXT, "start", weight="bold") +
                  _txt(PAD, 24, "IMPRIMIR AL 100% (mm). Negro = CORTE (troquel) - Azul punteado = HENDIDO (doblez) "
                                f"- color a sangre {bleed:.0f} mm.", FS - 0.6, "#a33", "start"))
        ly = svg_h - 12
        legend = (_ln(PAD, ly, PAD + 12, ly, C_CUT, SW_CUT) + _txt(PAD + 15, ly + 1.6, "Corte", FS - .6, C_TEXT, "start") +
                  _ln(PAD + 48, ly, PAD + 60, ly, C_FOLD, SW_FOLD, "3 2") + _txt(PAD + 63, ly + 1.6, "Doblez (hendido)", FS - .6, C_TEXT, "start"))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
                f'width="{svg_w:.2f}mm" height="{svg_h:.2f}mm" viewBox="0 0 {svg_w:.2f} {svg_h:.2f}">'
                f'<rect width="{svg_w:.2f}" height="{svg_h:.2f}" fill="white"/>{defs}'
                f'{header}{"".join(elp)}{legend}</svg>')

    el = [f'<g transform="translate({PAD:.2f},{TOP:.2f})">']
    el += hatch + dims
    for s in folds:
        el.append(_ln(*s, C_FOLD, SW_FOLD, dash="3 2"))
    for s in cuts:
        el.append(_ln(*s, C_CUT, SW_CUT))
    el += labels
    el.append('</g>')

    header = (_txt(PAD, 15, f"{titulo} - troquel pared doble (imprenta / corte)", FS + 3, C_TEXT, "start", weight="bold") +
              _txt(PAD, 24, f"Base {W:.0f} x {D:.0f} - lados {H:.0f} - pared doble - sin pegamento", FS, C_TEXT, "start") +
              _txt(PAD, 31, "IMPRIMIR AL 100%. Negro = corte - Azul = doblez (al interior).", FS - 0.6, "#a33", "start"))
    ly = svg_h - 16
    legend = (_ln(PAD, ly, PAD + 50, ly, C_CUT, SW_CUT) +
              _ln(PAD, ly - 2, PAD, ly + 2, C_CUT, SW_CUT) + _ln(PAD + 50, ly - 2, PAD + 50, ly + 2, C_CUT, SW_CUT) +
              _txt(PAD + 25, ly - 3, "verifica 50 mm", FS - 1.3, C_DIM) +
              _ln(PAD + 120, ly, PAD + 130, ly, C_CUT, SW_CUT) + _txt(PAD + 133, ly + 1.6, "Corte", FS - .6, "start") +
              _ln(PAD + 165, ly, PAD + 175, ly, C_FOLD, SW_FOLD, "3 2") + _txt(PAD + 178, ly + 1.6, "Doblez", FS - .6, "start") +
              _txt(PAD, ly + 12, "Pestanas de 1B/3B encajan en las ranuras de 2B/4B. Chaflan de esquina = corte en triangulo.", FS - 1.3, C_DIM, "start"))

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_w:.2f}mm" height="{svg_h:.2f}mm" '
            f'viewBox="0 0 {svg_w:.2f} {svg_h:.2f}"><rect width="{svg_w:.2f}" height="{svg_h:.2f}" fill="white"/>'
            f'{header}{"".join(el)}{legend}</svg>')


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    svg = build(200, 200, 100, titulo="Caja 20x20x10 cm (pared doble)")
    path = os.path.join(OUT_DIR, "ejemplo_doble_20x20x10.svg")
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print("OK ->", path)


if __name__ == "__main__":
    main()

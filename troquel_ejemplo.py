"""
Troquel fiel al dibujo a mano (cruz autotrabable, sin pegamento).

Estructura (segun el dibujo):
  - BASE al centro.
  - 4 LADOS del MISMO alto H (doblez uniforme hacia el interior).
  - LADO 1 y LADO 3 (arriba/abajo) llevan una SOLAPA DE TRABA con 2 OREJAS
    (los dobleces pequenos, como adicion a esos lados).
  - LADO 2 y LADO 4 (izq/der) llevan en sus esquinas los GUSSETS: un cuadro
    con DOBLEZ DIAGONAL a 45 grados y CORTE EN ESQUINA, que se pliega adentro.

Lineas por color (para la imprenta / plotter de corte):
  - NEGRO solido  -> CORTE (corta de lado a lado)
  - AZUL punteado -> DOBLEZ / HENDIDO (se marca, no se corta)
  - DORADO fino   -> solo referencia del area de pliegue (NO es linea de maquina)

Imprimir SIEMPRE al 100% (sin escalar). Unidades en mm.
"""

import os

C_CUT = "#111111"
C_FOLD = "#1C6FB0"
C_HATCH = "#C9A24B"
C_DIM = "#9a8c73"
C_TEXT = "#333333"
SW_CUT = 0.6
SW_FOLD = 0.5
SW_HATCH = 0.25
SW_DIM = 0.25

PAD = 24.0
TOP = 34.0
BOT = 30.0
FS = 5.0

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plantillas")


def _ln(a, b, c, d, color, sw, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{a:.2f}" y1="{b:.2f}" x2="{c:.2f}" y2="{d:.2f}" '
            f'stroke="{color}" stroke-width="{sw}" stroke-linecap="round"{da}/>')


def _txt(x, y, s, size=FS, color=C_TEXT, anchor="middle", rot=None, weight="normal"):
    tr = f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot is not None else ""
    return (f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" '
            f'font-family="sans-serif"{tr}>{s}</text>')


def _hatch_tri(pA, pB, pC, n=5):
    """Rayado fino dentro del triangulo A-B-C (A es el vertice guia)."""
    out = []
    for i in range(1, n):
        t = i / n
        ax = pA[0] + (pB[0] - pA[0]) * t
        ay = pA[1] + (pB[1] - pA[1]) * t
        bx = pA[0] + (pC[0] - pA[0]) * t
        by = pA[1] + (pC[1] - pA[1]) * t
        out.append(_ln(ax, ay, bx, by, C_HATCH, SW_HATCH))
    return out


def build_troquel(W, D, H, Ht=None, earW=None, earH=None, chamfer=12.0,
                  titulo="Caja ejemplo"):
    """Genera el troquel de una bandeja W x D con lados de alto H."""
    if Ht is None:
        Ht = round(0.6 * H, 1)          # alto de la solapa de traba
    if earW is None:
        earW = round(0.22 * H, 1)       # ancho de oreja
    if earH is None:
        earH = round(0.44 * H, 1)       # alto de oreja
    ch = chamfer                         # corte de esquina (chaflan) del gusset

    # --- Lineas de referencia de la cruz ---
    xL0, xL1, xR1, xR0 = 0.0, H, H + W, 2 * H + W
    yT0, yT1 = 0.0, Ht
    y3 = Ht + H
    yB = Ht + H + D
    y1 = Ht + 2 * H + D
    yBot = 2 * Ht + 2 * H + D

    ey0, ey1 = (Ht - earH) / 2, (Ht - earH) / 2 + earH          # banda oreja sup
    by0, by1 = y1 + (Ht - earH) / 2, y1 + (Ht - earH) / 2 + earH  # banda oreja inf

    cuts, folds, hatch, dims, labels = [], [], [], [], []

    # ============ DOBLECES (azul) ============
    # base <-> lados
    folds += [(xL1, y3, xR1, y3), (xL1, yB, xR1, yB)]            # lado3 / lado1
    folds += [(xL1, y3, xL1, yB), (xR1, y3, xR1, yB)]            # lado2 / lado4
    # lado <-> traba
    folds += [(xL1, yT1, xR1, yT1), (xL1, y1, xR1, y1)]
    # lado lateral <-> gusset (4)
    folds += [(xL0, y3, xL1, y3), (xL0, yB, xL1, yB)]            # lado2: TL, BL
    folds += [(xR1, y3, xR0, y3), (xR1, yB, xR0, yB)]            # lado4: TR, BR
    # diagonales de gusset (45 grados), del vertice interior al exterior
    folds += [(xL1, y3, xL0, yT1)]                               # TL
    folds += [(xR1, y3, xR0, yT1)]                               # TR
    folds += [(xL1, yB, xL0, y1)]                                # BL
    folds += [(xR1, yB, xR0, y1)]                                # BR
    # bisagra de orejas
    folds += [(xL1, ey0, xL1, ey1), (xR1, ey0, xR1, ey1)]       # traba sup
    folds += [(xL1, by0, xL1, by1), (xR1, by0, xR1, by1)]       # traba inf

    # ============ CORTES (negro) ============
    # ---- Traba superior + orejas ----
    cuts += [(xL1, yT0, xR1, yT0)]                               # borde superior
    cuts += [(xL1, yT0, xL1, ey0), (xL1, ey1, xL1, yT1)]        # costado izq (menos oreja)
    cuts += [(xR1, yT0, xR1, ey0), (xR1, ey1, xR1, yT1)]        # costado der
    cuts += [(xL1, ey0, xL1 - earW, ey0), (xL1 - earW, ey0, xL1 - earW, ey1), (xL1 - earW, ey1, xL1, ey1)]
    cuts += [(xR1, ey0, xR1 + earW, ey0), (xR1 + earW, ey0, xR1 + earW, ey1), (xR1 + earW, ey1, xR1, ey1)]
    # ---- Traba inferior + orejas ----
    cuts += [(xL1, yBot, xR1, yBot)]
    cuts += [(xL1, y1, xL1, by0), (xL1, by1, xL1, yBot)]
    cuts += [(xR1, y1, xR1, by0), (xR1, by1, xR1, yBot)]
    cuts += [(xL1, by0, xL1 - earW, by0), (xL1 - earW, by0, xL1 - earW, by1), (xL1 - earW, by1, xL1, by1)]
    cuts += [(xR1, by0, xR1 + earW, by0), (xR1 + earW, by0, xR1 + earW, by1), (xR1 + earW, by1, xR1, by1)]
    # ---- Ranuras entre gusset y lado3/lado1 (bordes libres) ----
    cuts += [(xL1, yT1, xL1, y3), (xR1, yT1, xR1, y3)]           # lado3 izq/der
    cuts += [(xL1, yB, xL1, y1), (xR1, yB, xR1, y1)]            # lado1 izq/der
    # ---- Gusset TL (esquina sup-izq) con chaflan en (xL0,yT1) ----
    cuts += [(xL0 + ch, yT1, xL1, yT1)]                          # borde superior
    cuts += [(xL0, yT1 + ch, xL0, y3)]                           # borde izquierdo
    cuts += [(xL0, yT1 + ch, xL0 + ch, yT1)]                     # CHAFLAN (corte esquina)
    # ---- Gusset TR ----
    cuts += [(xR1, yT1, xR0 - ch, yT1)]
    cuts += [(xR0, yT1 + ch, xR0, y3)]
    cuts += [(xR0 - ch, yT1, xR0, yT1 + ch)]
    # ---- Gusset BL ----
    cuts += [(xL0 + ch, y1, xL1, y1)]
    cuts += [(xL0, y1 - ch, xL0, yB)]
    cuts += [(xL0, y1 - ch, xL0 + ch, y1)]
    # ---- Gusset BR ----
    cuts += [(xR1, y1, xR0 - ch, y1)]
    cuts += [(xR0, y1 - ch, xR0, yB)]
    cuts += [(xR0 - ch, y1, xR0, y1 - ch)]
    # ---- Bordes libres de lado2 / lado4 ----
    cuts += [(xL0, y3, xL0, yB), (xR0, y3, xR0, yB)]

    # ============ RAYADO de gussets (referencia) ============
    hatch += _hatch_tri((xL0, yT1), (xL1, yT1), (xL0, y3))       # TL
    hatch += _hatch_tri((xR0, yT1), (xR1, yT1), (xR0, y3))       # TR
    hatch += _hatch_tri((xL0, y1), (xL1, y1), (xL0, yB))         # BL
    hatch += _hatch_tri((xR0, y1), (xR1, y1), (xR0, yB))         # BR

    # ============ ETIQUETAS ============
    labels.append(_txt((xL1 + xR1) / 2, (y3 + yB) / 2 + 2, "BASE", FS + 3, C_TEXT, weight="bold"))
    labels.append(_txt((xL1 + xR1) / 2, (y3 + yB) / 2 + 10, f"{W:.0f} x {D:.0f} mm", FS, C_DIM))
    labels.append(_txt((xL1 + xR1) / 2, (yT1 + y3) / 2 + 2, "lado 3", FS))
    labels.append(_txt((xL1 + xR1) / 2, (yB + y1) / 2 + 2, "lado 1", FS))
    labels.append(_txt((xL0 + xL1) / 2, (y3 + yB) / 2, "lado 2", FS, rot=90))
    labels.append(_txt((xR1 + xR0) / 2, (y3 + yB) / 2, "lado 4", FS, rot=90))
    labels.append(_txt((xL1 + xR1) / 2, yT1 / 2 + 2, "Traba", FS - 0.5, C_TEXT))
    labels.append(_txt((xL1 + xR1) / 2, (y1 + yBot) / 2 + 2, "Traba", FS - 0.5, C_TEXT))

    # ============ COTAS (gris, solo referencia) ============
    def dim_h(x0, x1, y, txt):
        dims.append(_ln(x0, y, x1, y, C_DIM, SW_DIM))
        dims.append(_ln(x0, y - 2, x0, y + 2, C_DIM, SW_DIM))
        dims.append(_ln(x1, y - 2, x1, y + 2, C_DIM, SW_DIM))
        dims.append(_txt((x0 + x1) / 2, y - 2, txt, FS - 1, C_DIM))

    def dim_v(x, y0, y1, txt):
        dims.append(_ln(x, y0, x, y1, C_DIM, SW_DIM))
        dims.append(_ln(x - 2, y0, x + 2, y0, C_DIM, SW_DIM))
        dims.append(_ln(x - 2, y1, x + 2, y1, C_DIM, SW_DIM))
        dims.append(_txt(x, (y0 + y1) / 2, txt, FS - 1, C_DIM, rot=90))

    dim_h(xL1, xR1, y3 - 4, f"W = {W:.0f}")
    dim_v(xL1 - 4, y3, yB, f"D = {D:.0f}")
    dim_v(xR0 + 10, yT1, y3, f"H = {H:.0f}")

    # ============ ENSAMBLE SVG ============
    net_w, net_h = xR0, yBot
    svg_w, svg_h = net_w + 2 * PAD, net_h + TOP + BOT
    el = [f'<g transform="translate({PAD:.2f},{TOP:.2f})">']
    el += hatch
    el += dims
    for s in folds:
        el.append(_ln(*s, C_FOLD, SW_FOLD, dash="3 2"))
    for s in cuts:
        el.append(_ln(*s, C_CUT, SW_CUT))
    el += labels
    el.append('</g>')

    header = (_txt(PAD, 15, f"{titulo} - troquel para imprenta / corte", FS + 3, C_TEXT, "start", weight="bold") +
              _txt(PAD, 24, f"Base {W:.0f} x {D:.0f} mm - lados {H:.0f} mm - 4 lados iguales - sin pegamento", FS, C_TEXT, "start") +
              _txt(PAD, 31, "IMPRIMIR AL 100% (sin escalar). Negro = corte - Azul = doblez.", FS - 0.6, "#a33", "start"))

    ly = svg_h - 16
    # Regla de verificacion de 50 mm
    rx = PAD
    legend = (_ln(rx, ly, rx + 50, ly, C_CUT, SW_CUT) +
              _ln(rx, ly - 2, rx, ly + 2, C_CUT, SW_CUT) +
              _ln(rx + 50, ly - 2, rx + 50, ly + 2, C_CUT, SW_CUT) +
              _txt(rx + 25, ly - 3, "verifica 50 mm al imprimir", FS - 1, C_DIM) +
              _ln(rx + 120, ly, rx + 130, ly, C_CUT, SW_CUT) + _txt(rx + 133, ly + 1.6, "Corte", FS - .6, C_TEXT, "start") +
              _ln(rx + 170, ly, rx + 180, ly, C_FOLD, SW_FOLD, "3 2") + _txt(rx + 183, ly + 1.6, "Doblez (al interior)", FS - .6, C_TEXT, "start") +
              _txt(rx, ly + 12, "Doblez diagonal 45 y chaflan en esquina = \"corte en esquina para doblez\". Orejas = adicion a cada traba.", FS - 1.2, C_DIM, "start"))

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_w:.2f}mm" height="{svg_h:.2f}mm" '
            f'viewBox="0 0 {svg_w:.2f} {svg_h:.2f}"><rect width="{svg_w:.2f}" height="{svg_h:.2f}" fill="white"/>'
            f'{header}{"".join(el)}{legend}</svg>')


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    svg = build_troquel(200, 200, 100, titulo="Caja 20x20x10 cm")
    path = os.path.join(OUT_DIR, "ejemplo_caja_20x20x10.svg")
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print("OK ->", path)


if __name__ == "__main__":
    main()

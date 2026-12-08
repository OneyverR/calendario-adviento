"""
Generador de plantillas (dielines) para el Calendario de Adviento.

El troquel sigue el MISMO principio para la caja y para la tapa (solo cambia el
tamano): una cruz con la BASE al centro, 4 paredes (lado 1..4), dos SOLAPAS DE
TRABA (en lado 1 y lado 3) con orejas laterales, y GUSSETS en las esquinas con
corte diagonal. Todo se dobla hacia el INTERIOR y traba sin pegamento.

Lineas por color:
    - CORTE    (negro, solido)   -> se corta
    - DOBLEZ   (azul, punteado)  -> se marca y se dobla (no se corta)

Las MEDIDAS son PROVISIONALES y parametricas (seccion "Configuracion").

Uso:
    python generar_plantillas.py
"""

import os

# --------------------------------------------------------------------------
# Configuracion (PROVISIONAL)
# --------------------------------------------------------------------------
U = 45.0          # modulo base (mm)
H_INT = 40.0      # alto de paredes de cajas internas
H_BASE = 50.0     # alto base exterior
H_LID = 30.0      # alto tapa exterior
CLEARANCE = 3.0   # holgura tapa sobre base

# Estilo
C_CUT = "#111111"; C_FOLD = "#1C6FB0"; C_HATCH = "#C9A24B"; C_TEXT = "#333333"; C_GUIDE = "#B9A98C"
SW_CUT = 0.4; SW_FOLD = 0.3; SW_HATCH = 0.25
PAD = 16.0; TOP = 26.0; BOT = 20.0; FS = 4.6

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plantillas")


def _ln(a, b, c, d, color, sw, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{a:.2f}" y1="{b:.2f}" x2="{c:.2f}" y2="{d:.2f}" '
            f'stroke="{color}" stroke-width="{sw}" stroke-linecap="round"{da}/>')


def _txt(x, y, s, size=FS, color=C_TEXT, anchor="middle", rot=None):
    tr = f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot is not None else ""
    return (f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-size="{size}" '
            f'text-anchor="{anchor}" font-family="sans-serif"{tr}>{s}</text>')


def build_tray(titulo, subtitulo, W, D, H):
    """Troquel fiel al dibujo: base + 4 lados + 2 trabas con orejas + 4 gussets."""
    Hf = round(0.72 * H, 2)              # alto de la solapa de traba
    earW = max(10.0, round(0.30 * H, 2)) # ancho de oreja
    g = H                                # lado del gusset (esquina)

    x0, x1, x2, x3 = 0.0, H, H + W, 2 * H + W
    ya, yb, yc = 0.0, Hf, Hf + H
    yd, ye, yf = Hf + H + D, Hf + 2 * H + D, 2 * Hf + 2 * H + D

    cuts, folds, hatch, labels = [], [], [], []

    # ---- Orejas (en las solapas de traba): y de la oreja dentro de [ya,yb] y [ye,yf] ----
    def ear_band(y_top):
        return y_top + Hf * 0.20, y_top + Hf * 0.80

    tA, tB = ear_band(ya)     # oreja superior
    bA, bB = ear_band(ye)     # oreja inferior

    # ---- SOLAPA DE TRABA SUPERIOR (sobre lado 3) ----
    cuts += [(x1, ya, x2, ya)]                     # borde superior
    cuts += [(x1, ya, x1, tA), (x1, tB, x1, yb)]   # lado izq (menos oreja)
    cuts += [(x2, ya, x2, tA), (x2, tB, x2, yb)]   # lado der
    folds += [(x1, tA, x1, tB), (x2, tA, x2, tB)]  # bisagra de orejas
    # oreja izq/der superiores
    cuts += [(x1 - earW, tA, x1, tA), (x1 - earW, tA, x1 - earW, tB), (x1 - earW, tB, x1, tB)]
    cuts += [(x2 + earW, tA, x2, tA), (x2 + earW, tA, x2 + earW, tB), (x2 + earW, tB, x2, tB)]
    folds += [(x1, yb, x2, yb)]                    # traba <-> lado 3
    labels.append(_txt((x1 + x2) / 2, ya + Hf / 2 + 1.5, "Traba", FS - 0.4, C_TEXT))

    # ---- LADO 3 (pared superior) ----
    cuts += [(x1, yb, x1, yc), (x2, yb, x2, yc)]   # costados libres de los gussets
    folds += [(x1, yc, x2, yc)]                    # lado 3 <-> base
    labels.append(_txt((x1 + x2) / 2, yb + H / 2 + 1.5, "lado 3"))

    # ---- GUSSETS superiores (esquinas) ----
    # Sup-izq: cuadrado [x0,x1]x[yb,yc], unido a lado 2 (abajo), corte diagonal
    cuts += [(x0, yb, x1, yb), (x0, yb, x0, yc)]
    folds += [(x0, yc, x1, yc)]                    # gusset <-> lado 2
    folds += [(x1, yc, x0, yb)]                    # doblez diagonal
    hatch += _hatch_tri((x1, yc), (x0, yc), (x0, yb))
    labels.append(_txt((x0 + x1) / 2, yb + H * 0.42, "corte", FS - 1.6, C_HATCH))
    # Sup-der
    cuts += [(x2, yb, x3, yb), (x3, yb, x3, yc)]
    folds += [(x2, yc, x3, yc)]
    folds += [(x2, yc, x3, yb)]
    hatch += _hatch_tri((x2, yc), (x3, yc), (x3, yb))

    # ---- LADO 2 (izq) y LADO 4 (der) ----
    cuts += [(x0, yc, x0, yd)]                      # borde libre lado 2
    cuts += [(x3, yc, x3, yd)]                      # borde libre lado 4
    folds += [(x1, yc, x1, yd), (x2, yc, x2, yd)]   # lados <-> base
    labels.append(_txt(x0 + H / 2, yc + D / 2, "lado 2", FS, C_TEXT, rot=90))
    labels.append(_txt(x2 + H / 2, yc + D / 2, "lado 4", FS, C_TEXT, rot=90))

    # ---- BASE ----
    labels.append(_txt(x1 + W / 2, yc + D / 2 + 1.5, "Base", FS + 1))

    # ---- GUSSETS inferiores ----
    cuts += [(x0, ye, x1, ye), (x0, yd, x0, ye)]
    folds += [(x0, yd, x1, yd)]
    folds += [(x1, yd, x0, ye)]
    hatch += _hatch_tri((x1, yd), (x0, yd), (x0, ye))
    cuts += [(x2, ye, x3, ye), (x3, yd, x3, ye)]
    folds += [(x2, yd, x3, yd)]
    folds += [(x2, yd, x3, ye)]
    hatch += _hatch_tri((x2, yd), (x3, yd), (x3, ye))

    # ---- LADO 1 (pared inferior) ----
    cuts += [(x1, yd, x1, ye), (x2, yd, x2, ye)]
    folds += [(x1, yd, x2, yd)]                     # base <-> lado 1
    folds += [(x1, ye, x2, ye)]                     # lado 1 <-> traba
    labels.append(_txt((x1 + x2) / 2, yd + H / 2 + 1.5, "lado 1"))

    # ---- SOLAPA DE TRABA INFERIOR ----
    cuts += [(x1, yf, x2, yf)]
    cuts += [(x1, ye, x1, bA), (x1, bB, x1, yf)]
    cuts += [(x2, ye, x2, bA), (x2, bB, x2, yf)]
    folds += [(x1, bA, x1, bB), (x2, bA, x2, bB)]
    cuts += [(x1 - earW, bA, x1, bA), (x1 - earW, bA, x1 - earW, bB), (x1 - earW, bB, x1, bB)]
    cuts += [(x2 + earW, bA, x2, bA), (x2 + earW, bA, x2 + earW, bB), (x2 + earW, bB, x2, bB)]
    labels.append(_txt((x1 + x2) / 2, ye + Hf / 2 + 1.5, "Traba", FS - 0.4, C_TEXT))

    # ---- Ensamble SVG ----
    net_w, net_h = x3, yf
    svg_w, svg_h = net_w + 2 * PAD, net_h + TOP + BOT
    el = [f'<g transform="translate({PAD:.2f},{TOP:.2f})">']
    el += hatch
    for s in folds:
        el.append(_ln(*s, C_FOLD, SW_FOLD, dash="2.5 2"))
    for s in cuts:
        el.append(_ln(*s, C_CUT, SW_CUT))
    el += labels
    el.append('</g>')

    header = (_txt(PAD, 14, titulo, FS + 2.5, C_TEXT, "start") +
              _txt(PAD, 22, f"{subtitulo} · {W:.0f}x{D:.0f}x{H:.0f} mm", FS, C_TEXT, "start"))
    ly = svg_h - 7
    legend = (_ln(PAD, ly, PAD + 8, ly, C_CUT, SW_CUT) + _txt(PAD + 11, ly + 1.6, "Corte", FS - .6, C_TEXT, "start") +
              _ln(PAD + 42, ly, PAD + 50, ly, C_FOLD, SW_FOLD, "2.5 2") + _txt(PAD + 53, ly + 1.6, "Doblez (al interior)", FS - .6, C_TEXT, "start"))

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_w:.2f}mm" height="{svg_h:.2f}mm" '
            f'viewBox="0 0 {svg_w:.2f} {svg_h:.2f}"><rect width="{svg_w:.2f}" height="{svg_h:.2f}" fill="white"/>'
            f'{header}{"".join(el)}{legend}</svg>')


def _hatch_tri(p_corner, p_a, p_b):
    """Sombreado (rayado) dentro del triangulo gusset corner-a-b."""
    out = []
    for i in range(1, 5):
        t = i / 5.0
        ax = p_corner[0] + (p_a[0] - p_corner[0]) * t
        ay = p_corner[1] + (p_a[1] - p_corner[1]) * t
        bx = p_corner[0] + (p_b[0] - p_corner[0]) * t
        by = p_corner[1] + (p_b[1] - p_corner[1]) * t
        out.append(_ln(ax, ay, bx, by, C_HATCH, SW_HATCH))
    return out


def build_distribucion():
    """Plano de distribucion: las 6 cajas (distintos tamanos) dentro de la BASE 180x180."""
    base = 4 * U  # 180 mm

    # (nombre, dia, col, row, w_u, h_u, color)  col/row y tamanos en modulos (U)
    cajas = [
        ("Caja 1", 1, 0, 0, 2, 2, "#F2D9A6"),
        ("Caja 2", 2, 2, 0, 2, 1, "#E8B98A"),
        ("Caja 3", 3, 2, 1, 2, 1, "#D98E73"),
        ("Caja 4", 4, 0, 2, 1, 2, "#CBB07A"),
        ("Caja 5", 5, 1, 2, 3, 1, "#E6C7A3"),
        ("Caja 6", 6, 1, 3, 3, 1, "#CDB892"),
    ]

    svg_w, svg_h = base + 2 * PAD, base + TOP + BOT + 6
    el = [f'<g transform="translate({PAD:.2f},{TOP:.2f})">']

    # contorno de la base principal
    el.append(f'<rect x="0" y="0" width="{base:.2f}" height="{base:.2f}" fill="#FBF7EF" '
              f'stroke="{C_CUT}" stroke-width="{SW_CUT*2.2:.2f}"/>')

    # cada caja
    for nombre, dia, c, r, wu, hu, color in cajas:
        x, y = c * U, r * U
        w, h = wu * U, hu * U
        el.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" '
                  f'rx="2.5" fill="{color}" stroke="{C_CUT}" stroke-width="{SW_CUT*1.6:.2f}"/>')
        cx, cy = x + w / 2, y + h / 2
        el.append(_txt(cx, cy - 2.5, nombre, FS + 1.5, "#4a3a24"))
        el.append(_txt(cx, cy + 3.5, f"dia {dia} - {wu*45}x{hu*45} mm", FS - 0.8, "#6a5736"))

    # retícula de módulos (U) por encima, tenue
    for i in range(1, 4):
        el.append(_ln(i * U, 0, i * U, base, C_GUIDE, 0.2, dash="1.5 1.5"))
        el.append(_ln(0, i * U, base, i * U, C_GUIDE, 0.2, dash="1.5 1.5"))

    el.append('</g>')

    header = (_txt(PAD, 14, "Distribucion interna - 6 cajas en la base", FS + 2.5, C_TEXT, "start") +
              _txt(PAD, 22, f"Base {base:.0f}x{base:.0f} mm - modulo {U:.0f} mm (4x4 = 16 cuadros)", FS, C_TEXT, "start"))
    ly = svg_h - 7
    legend = (_txt(PAD, ly + 1.6, "Las 6 cajas teselan la base sin huecos ni solapes (4+2+2+2+3+3 = 16 modulos).",
                   FS - .6, C_TEXT, "start"))

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_w:.2f}mm" height="{svg_h:.2f}mm" '
            f'viewBox="0 0 {svg_w:.2f} {svg_h:.2f}"><rect width="{svg_w:.2f}" height="{svg_h:.2f}" fill="white"/>'
            f'{header}{"".join(el)}{legend}</svg>')


def build_card(titulo, W, D):
    svg_w, svg_h = W + 2 * PAD, D + TOP + BOT
    el = [f'<g transform="translate({PAD:.2f},{TOP:.2f})">']
    el.append(f'<rect x="0" y="0" width="{W:.2f}" height="{D:.2f}" rx="4" fill="none" stroke="{C_CUT}" stroke-width="{SW_CUT}"/>')
    qr = min(W, D) * 0.45
    el.append(f'<rect x="{W*0.08:.2f}" y="{(D-qr)/2:.2f}" width="{qr:.2f}" height="{qr:.2f}" rx="2" fill="none" stroke="{C_GUIDE}" stroke-width="0.3" stroke-dasharray="2 2"/>')
    el.append(_txt(W * 0.08 + qr / 2, D / 2 + 1.5, "QR", FS, C_GUIDE))
    el.append(_txt(W * 0.08 + qr + 6, D * 0.42, "mensaje / dia", FS, C_GUIDE, "start"))
    el.append('</g>')
    header = (_txt(PAD, 14, titulo, FS + 2.5, C_TEXT, "start") +
              _txt(PAD, 22, f"Tarjeta inserto · {W:.0f}x{D:.0f} mm", FS, C_TEXT, "start"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_w:.2f}mm" height="{svg_h:.2f}mm" '
            f'viewBox="0 0 {svg_w:.2f} {svg_h:.2f}"><rect width="{svg_w:.2f}" height="{svg_h:.2f}" fill="white"/>'
            f'{header}{"".join(el)}</svg>')


def guardar(nombre, svg):
    with open(os.path.join(OUT_DIR, nombre), "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"  OK  {nombre}")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    print("Generando plantillas en:", OUT_DIR)
    base_int = 4 * U
    guardar("ext_base.svg", build_tray("Estuche exterior - BASE", "Auto-trabable", base_int, base_int, H_BASE))
    lid = base_int + CLEARANCE
    guardar("ext_tapa.svg", build_tray("Estuche exterior - TAPA", "Mismo principio, calza sobre la base", lid, lid, H_LID))
    cajas = [
        ("caja_1", "Dia 1 - grande (2x2)", 2 * U, 2 * U),
        ("caja_2", "Dia 2 - ancha (2x1)", 2 * U, 1 * U),
        ("caja_3", "Dia 3 - ancha (2x1)", 2 * U, 1 * U),
        ("caja_4", "Dia 4 - alta (1x2)", 1 * U, 2 * U),
        ("caja_5", "Dia 5 - larga (3x1)", 3 * U, 1 * U),
        ("caja_6", "Dia 6 - larga (3x1)", 3 * U, 1 * U),
    ]
    for nombre, sub, w, d in cajas:
        guardar(f"{nombre}.svg", build_tray(f"Caja interna - {sub.split(' - ')[0]}", sub, w, d, H_INT))
    guardar("tarjeta.svg", build_card("Tarjeta", 2 * U, 1 * U))
    guardar("distribucion.svg", build_distribucion())
    print("Listo: 10 plantillas generadas.")


if __name__ == "__main__":
    main()

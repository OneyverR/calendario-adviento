"""
Generador de plantillas (dielines) para el Calendario de Adviento.

Cada plantilla es una caja AUTO-TRABABLE (sin pegamento): paredes que se
doblan y lenguetas que encajan en ranuras. Se exporta un SVG imprimible por
elemento, con tres tipos de linea diferenciados por color:

    - CORTE   (negro, solido)   -> se corta con tijera/bisturi
    - DOBLEZ  (azul, punteado)  -> se marca y se dobla (no se corta)
    - RANURA  (rojo, solido)    -> corte interno donde entra la lengueta

Las MEDIDAS son PROVISIONALES y parametricas: cambia la seccion de
"Configuracion" y vuelve a ejecutar el script para regenerar todo.

Uso:
    python generar_plantillas.py
"""

import os

# --------------------------------------------------------------------------
# Configuracion (PROVISIONAL - se afina despues)
# --------------------------------------------------------------------------
U = 45.0          # modulo base en mm (toda la rejilla es multiplo de esto)
H_INT = 40.0      # alto de las paredes de las cajas internas
H_BASE = 50.0     # alto de la base exterior
H_LID = 30.0      # alto de la tapa exterior
CLEARANCE = 3.0   # holgura para que la tapa calce sobre la base

# --- Estilo de dibujo ---
C_CUT = "#111111"     # corte
C_FOLD = "#1C6FB0"    # doblez
C_SLIT = "#D1452B"    # ranura
C_GUIDE = "#C7B89C"   # guia del fondo (no se corta)
C_TEXT = "#333333"

SW_CUT = 0.4
SW_FOLD = 0.3
SW_SLIT = 0.5

PAD = 14.0        # margen alrededor de la pieza
TOP = 28.0        # espacio arriba para el titulo
BOT = 20.0        # espacio abajo para la leyenda
FS = 4.6          # tamano de fuente en mm

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plantillas")


# --------------------------------------------------------------------------
# Utilidades de dibujo
# --------------------------------------------------------------------------
def _line(x1, y1, x2, y2, color, sw, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke="{color}" stroke-width="{sw}" stroke-linecap="round"{d}/>')


def build_tray(titulo, subtitulo, W, D, H):
    """Devuelve el SVG (texto) de una bandeja auto-trabable W x D x H (mm)."""
    # Lenguetas de traba
    tw = max(min(0.40 * H, 0.35 * min(W, D)), 8.0)   # ancho de lengueta
    td = max(min(0.45 * H, 11.0), 6.0)               # vuelo de lengueta

    # Coordenadas clave de la cruz (fondo + 4 paredes)
    x0, x1, x2, x3 = 0.0, H, H + W, 2 * H + W
    y0, y1, y2, y3 = 0.0, H, H + D, 2 * H + D
    net_w, net_h = x3, y3

    cuts, folds, slits = [], [], []

    # Pared trasera
    cuts += [(x1, y0, x2, y0), (x1, y0, x1, y1), (x2, y0, x2, y1)]
    # Pared frontal
    cuts += [(x1, y3, x2, y3), (x1, y2, x1, y3), (x2, y2, x2, y3)]
    # Pared izquierda (deja hueco para las lenguetas)
    cuts += [(x0, y1, x0, y2), (x0, y1, x1 - tw, y1), (x0, y2, x1 - tw, y2)]
    # Pared derecha
    cuts += [(x3, y1, x3, y2), (x2 + tw, y1, x3, y1), (x2 + tw, y2, x3, y2)]

    # Lenguetas (4 esquinas). Cada una: 3 cortes + 1 doblez (bisagra)
    # Superior-izquierda
    cuts += [(x1 - tw, y1 - td, x1 - tw, y1), (x1 - tw, y1 - td, x1, y1 - td),
             (x1, y1 - td, x1, y1)]
    folds += [(x1 - tw, y1, x1, y1)]
    # Inferior-izquierda
    cuts += [(x1 - tw, y2, x1 - tw, y2 + td), (x1 - tw, y2 + td, x1, y2 + td),
             (x1, y2, x1, y2 + td)]
    folds += [(x1 - tw, y2, x1, y2)]
    # Superior-derecha
    cuts += [(x2 + tw, y1 - td, x2 + tw, y1), (x2, y1 - td, x2 + tw, y1 - td),
             (x2, y1 - td, x2, y1)]
    folds += [(x2, y1, x2 + tw, y1)]
    # Inferior-derecha
    cuts += [(x2 + tw, y2, x2 + tw, y2 + td), (x2, y2 + td, x2 + tw, y2 + td),
             (x2, y2, x2, y2 + td)]
    folds += [(x2, y2, x2 + tw, y2)]

    # Bisagras de las 4 paredes
    folds += [(x1, y1, x2, y1), (x1, y2, x2, y2),
              (x1, y1, x1, y2), (x2, y1, x2, y2)]

    # Ranuras donde entran las lenguetas (en paredes trasera y frontal)
    yb = y1 - td * 0.6
    yf = y2 + td * 0.6
    slits += [(x1 + 2, yb, x1 + 2 + tw, yb), (x2 - 2 - tw, yb, x2 - 2, yb),
              (x1 + 2, yf, x1 + 2 + tw, yf), (x2 - 2 - tw, yf, x2 - 2, yf)]

    # ---- Ensamblar SVG ----
    svg_w = net_w + 2 * PAD
    svg_h = net_h + TOP + BOT
    el = [f'<g transform="translate({PAD:.2f},{TOP:.2f})">']

    # Guia del fondo (rectangulo tenue, NO se corta)
    el.append(f'<rect x="{x1:.2f}" y="{y1:.2f}" width="{W:.2f}" height="{D:.2f}" '
              f'fill="none" stroke="{C_GUIDE}" stroke-width="0.25" '
              f'stroke-dasharray="1 2"/>')

    for (a, b, c, d) in folds:
        el.append(_line(a, b, c, d, C_FOLD, SW_FOLD, dash="2.5 2"))
    for (a, b, c, d) in slits:
        el.append(_line(a, b, c, d, C_SLIT, SW_SLIT))
    for (a, b, c, d) in cuts:
        el.append(_line(a, b, c, d, C_CUT, SW_CUT))

    # Etiqueta del fondo
    el.append(f'<text x="{x1 + W/2:.2f}" y="{y1 + D/2:.2f}" fill="{C_GUIDE}" '
              f'font-size="{FS}" text-anchor="middle" '
              f'font-family="sans-serif">FONDO</text>')
    el.append('</g>')

    # Titulo + subtitulo
    header = (f'<text x="{PAD:.2f}" y="14" fill="{C_TEXT}" font-size="{FS+2.5:.1f}" '
              f'font-family="sans-serif" font-weight="bold">{titulo}</text>'
              f'<text x="{PAD:.2f}" y="22" fill="{C_TEXT}" font-size="{FS:.1f}" '
              f'font-family="sans-serif">{subtitulo}  ·  {W:.0f} x {D:.0f} x {H:.0f} mm</text>')

    # Leyenda
    ly = svg_h - 7
    legend = (
        f'<line x1="{PAD:.2f}" y1="{ly:.2f}" x2="{PAD+8:.2f}" y2="{ly:.2f}" stroke="{C_CUT}" stroke-width="{SW_CUT}"/>'
        f'<text x="{PAD+11:.2f}" y="{ly+1.6:.2f}" fill="{C_TEXT}" font-size="{FS-0.6:.1f}" font-family="sans-serif">Corte</text>'
        f'<line x1="{PAD+42:.2f}" y1="{ly:.2f}" x2="{PAD+50:.2f}" y2="{ly:.2f}" stroke="{C_FOLD}" stroke-width="{SW_FOLD}" stroke-dasharray="2.5 2"/>'
        f'<text x="{PAD+53:.2f}" y="{ly+1.6:.2f}" fill="{C_TEXT}" font-size="{FS-0.6:.1f}" font-family="sans-serif">Doblez</text>'
        f'<line x1="{PAD+90:.2f}" y1="{ly:.2f}" x2="{PAD+98:.2f}" y2="{ly:.2f}" stroke="{C_SLIT}" stroke-width="{SW_SLIT}"/>'
        f'<text x="{PAD+101:.2f}" y="{ly+1.6:.2f}" fill="{C_TEXT}" font-size="{FS-0.6:.1f}" font-family="sans-serif">Ranura</text>'
    )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_w:.2f}mm" '
        f'height="{svg_h:.2f}mm" viewBox="0 0 {svg_w:.2f} {svg_h:.2f}">'
        f'<rect width="{svg_w:.2f}" height="{svg_h:.2f}" fill="white"/>'
        f'{header}{"".join(el)}{legend}</svg>'
    )


def build_card(titulo, W, D):
    """Tarjeta plana simple (inserto). El diseno visual va despues."""
    svg_w = W + 2 * PAD
    svg_h = D + TOP + BOT
    el = [f'<g transform="translate({PAD:.2f},{TOP:.2f})">']
    el.append(f'<rect x="0" y="0" width="{W:.2f}" height="{D:.2f}" rx="4" '
              f'fill="none" stroke="{C_CUT}" stroke-width="{SW_CUT}"/>')
    # Zona QR (guia) + linea para mensaje
    qr = min(W, D) * 0.45
    el.append(f'<rect x="{W*0.08:.2f}" y="{(D-qr)/2:.2f}" width="{qr:.2f}" '
              f'height="{qr:.2f}" rx="2" fill="none" stroke="{C_GUIDE}" '
              f'stroke-width="0.3" stroke-dasharray="2 2"/>')
    el.append(f'<text x="{W*0.08 + qr/2:.2f}" y="{D/2+1.5:.2f}" fill="{C_GUIDE}" '
              f'font-size="{FS}" text-anchor="middle" font-family="sans-serif">QR</text>')
    el.append(f'<text x="{W*0.08 + qr + 6:.2f}" y="{D*0.42:.2f}" fill="{C_GUIDE}" '
              f'font-size="{FS}" font-family="sans-serif">mensaje / dia</text>')
    el.append('</g>')
    header = (f'<text x="{PAD:.2f}" y="14" fill="{C_TEXT}" font-size="{FS+2.5:.1f}" '
              f'font-family="sans-serif" font-weight="bold">{titulo}</text>'
              f'<text x="{PAD:.2f}" y="22" fill="{C_TEXT}" font-size="{FS:.1f}" '
              f'font-family="sans-serif">Tarjeta inserto  ·  {W:.0f} x {D:.0f} mm</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_w:.2f}mm" '
            f'height="{svg_h:.2f}mm" viewBox="0 0 {svg_w:.2f} {svg_h:.2f}">'
            f'<rect width="{svg_w:.2f}" height="{svg_h:.2f}" fill="white"/>'
            f'{header}{"".join(el)}</svg>')


def guardar(nombre, svg):
    ruta = os.path.join(OUT_DIR, nombre)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"  OK  {nombre}")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    print("Generando plantillas en:", OUT_DIR)

    # --- Estuche exterior ---
    base_int = 4 * U
    guardar("ext_base.svg",
            build_tray("Estuche exterior - BASE", "Auto-trabable",
                       base_int, base_int, H_BASE))
    lid = base_int + CLEARANCE
    guardar("ext_tapa.svg",
            build_tray("Estuche exterior - TAPA", "Calza sobre la base",
                       lid, lid, H_LID))

    # --- 6 cajas internas (segun el teselado 4x4) ---
    cajas = [
        ("caja_1", "Dia 1 - grande (2x2)", 2 * U, 2 * U),
        ("caja_2", "Dia 2 - ancha (2x1)", 2 * U, 1 * U),
        ("caja_3", "Dia 3 - ancha (2x1)", 2 * U, 1 * U),
        ("caja_4", "Dia 4 - alta (1x2)", 1 * U, 2 * U),
        ("caja_5", "Dia 5 - larga (3x1)", 3 * U, 1 * U),
        ("caja_6", "Dia 6 - larga (3x1)", 3 * U, 1 * U),
    ]
    for nombre, sub, w, d in cajas:
        guardar(f"{nombre}.svg",
                build_tray(f"Caja interna - {sub.split(' - ')[0]}", sub, w, d, H_INT))

    # --- Tarjeta ---
    guardar("tarjeta.svg", build_card("Tarjeta", 2 * U, 1 * U))

    print("Listo: 9 plantillas generadas.")


if __name__ == "__main__":
    main()

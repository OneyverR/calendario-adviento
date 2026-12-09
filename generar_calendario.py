"""
Generador del Calendario de Adviento (medidas definidas).

Caja principal: 400 x 300 x 100 mm (Lado1 x Lado2 x Alto).
6 cajas internas de distintos tamanos que teselan la base (modulo 50 mm, 8x6).
Todas con el troquel de PARED DOBLE autotrabable (troquel_doble.build).

Genera en plantillas/:
  - caja_principal.svg   (400x300x100)
  - tapa.svg             (406x306x40, calza sobre la base)
  - interna_1..6.svg     (segun distribucion)
  - distribucion.svg     (plano de las 6 cajas en la base)
"""

import os
from troquel_doble import build, _ln, _txt, C_CUT, C_TEXT, C_DIM, SW_CUT, PAD, TOP, BOT, FS

U = 50.0            # modulo (mm)
H_MAIN = 100.0      # alto caja principal
H_LID = 40.0        # alto tapa principal
H_INT = 85.0        # alto cuerpo caja interna
H_INT_LID = 30.0    # alto tapa caja interna
CLR = 3.0           # holgura tapa principal sobre la base
BODY_MARGIN = 10.0  # cuerpo interno = celda - 10 (5 mm por lado) -> entra holgado
LID_OVER = 4.0      # tapa interna = cuerpo + 4 (calza por encima, 2 mm por lado)

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plantillas")

# (nombre, dia, col, row, wC, hR, color)   col/row/size en modulos de 50 mm
DISTRIB = [
    ("interna_1", 1, 0, 0, 4, 4, "#F2D9A6"),
    ("interna_2", 2, 4, 0, 4, 2, "#E8B98A"),
    ("interna_3", 3, 4, 2, 4, 2, "#D98E73"),
    ("interna_4", 4, 0, 4, 3, 2, "#CBB07A"),
    ("interna_5", 5, 3, 4, 3, 2, "#E6C7A3"),
    ("interna_6", 6, 6, 4, 2, 2, "#CDB892"),
]


def guardar(nombre, svg):
    with open(os.path.join(OUT_DIR, nombre), "w", encoding="utf-8") as f:
        f.write(svg)
    print("  OK ", nombre)


def build_distribucion():
    W, D = 8 * U, 6 * U     # 400 x 300
    svg_w, svg_h = W + 2 * PAD, D + TOP + BOT + 6
    el = [f'<g transform="translate({PAD:.2f},{TOP:.2f})">']
    el.append(f'<rect x="0" y="0" width="{W:.2f}" height="{D:.2f}" fill="#FBF7EF" '
              f'stroke="{C_CUT}" stroke-width="{SW_CUT*2.2:.2f}"/>')
    for nombre, dia, c, r, wu, hu, color in DISTRIB:
        x, y = c * U, r * U
        w, h = wu * U, hu * U
        # celda nominal (contorno gris claro)
        el.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" '
                  f'fill="none" stroke="{C_DIM}" stroke-width="0.3" stroke-dasharray="2 2"/>')
        # cuerpo reducido (celda - BODY_MARGIN), centrado en la celda -> deja holgura visible
        bw, bh = w - BODY_MARGIN, h - BODY_MARGIN
        bx, by = x + BODY_MARGIN / 2, y + BODY_MARGIN / 2
        el.append(f'<rect x="{bx:.2f}" y="{by:.2f}" width="{bw:.2f}" height="{bh:.2f}" '
                  f'rx="3" fill="{color}" stroke="{C_CUT}" stroke-width="{SW_CUT*1.6:.2f}"/>')
        cx, cy = x + w / 2, y + h / 2
        el.append(_txt(cx, cy - 3, f"Caja {dia}", FS + 2, "#4a3a24", weight="bold"))
        el.append(_txt(cx, cy + 6, f"cuerpo {int(bw)}x{int(bh)} mm", FS - 0.6, "#6a5736"))
    # reticula de modulos
    for i in range(1, 8):
        el.append(_ln(i * U, 0, i * U, D, C_DIM, 0.2, dash="1.5 1.5"))
    for j in range(1, 6):
        el.append(_ln(0, j * U, W, j * U, C_DIM, 0.2, dash="1.5 1.5"))
    el.append('</g>')
    header = (_txt(PAD, 15, "Distribucion interna - 6 cajas en la base 400x300", FS + 3, C_TEXT, "start", weight="bold") +
              _txt(PAD, 24, f"Modulo {U:.0f} mm (8x6 = 48 cuadros). Celda a trazos; cuerpo = celda - {BODY_MARGIN:.0f} mm (5 mm por lado)", FS, C_TEXT, "start"))
    legend = _txt(PAD, svg_h - 10,
                  f"Altura: principal 100 mm / cuerpo interno {H_INT:.0f} mm + tapa {H_INT_LID:.0f} mm. Cada caja interna lleva su tapa y entra con holgura.",
                  FS - 0.6, C_DIM, "start")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_w:.2f}mm" height="{svg_h:.2f}mm" '
            f'viewBox="0 0 {svg_w:.2f} {svg_h:.2f}"><rect width="{svg_w:.2f}" height="{svg_h:.2f}" fill="white"/>'
            f'{header}{"".join(el)}{legend}</svg>')


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    print("Generando calendario en:", OUT_DIR)
    # --- Caja principal + su tapa ---
    guardar("caja_principal.svg", build(400, 300, H_MAIN, titulo="Caja principal - cuerpo 40x30x10 cm"))
    guardar("caja_principal_tapa.svg", build(400 + CLR, 300 + CLR, H_LID, titulo="Caja principal - tapa (calza sobre la base)"))
    # --- 6 cajas internas: cuerpo reducido + su tapa ---
    for nombre, dia, c, r, wu, hu, color in DISTRIB:
        cw, cd = wu * U, hu * U                          # celda de la distribucion
        bw, bd = cw - BODY_MARGIN, cd - BODY_MARGIN      # cuerpo reducido (5 mm por lado)
        guardar(f"{nombre}.svg",
                build(bw, bd, H_INT, titulo=f"Caja {dia} - cuerpo {int(bw)}x{int(bd)}x{int(H_INT)} mm"))
        guardar(f"{nombre}_tapa.svg",
                build(bw + LID_OVER, bd + LID_OVER, H_INT_LID,
                      titulo=f"Caja {dia} - tapa {int(bw+LID_OVER)}x{int(bd+LID_OVER)}x{int(H_INT_LID)} mm"))
    guardar("distribucion.svg", build_distribucion())
    print("Listo: principal+tapa, 6 cuerpos + 6 tapas, distribucion (15 archivos).")


if __name__ == "__main__":
    main()

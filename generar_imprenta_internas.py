# -*- coding: utf-8 -*-
"""
Elementos de IMPRENTA de las 6 cajas internas, con el diseno base entregado
(cada tapa lleva su numero recortado de la imagen; cuerpo del color de la caja).
  - Verde #123F2A, Rojo #A0292A (muestreados del diseno).
  - Cuerpo reducido = celda - 10 mm; tapa = cuerpo + 4 mm (calza encima).
Salidas en imprenta/  (interna_N_cuerpo.svg, interna_N_tapa.svg).
"""
import base64
import os
from troquel_doble import build

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "imprenta")
ARTE = os.path.join(BASE, "arte")

VERDE = "#123F2A"
ROJO = "#A0292A"
H_BODY = 85.0
H_LID = 30.0
BODY_MARGIN = 10.0
LID_OVER = 4.0

# dia: (celda_w, celda_h, color)
CAJAS = {
    1: (200, 200, VERDE),
    2: (200, 100, ROJO),
    3: (200, 100, VERDE),
    4: (150, 100, ROJO),
    5: (150, 100, VERDE),
    6: (100, 100, ROJO),
}


def datauri(path):
    with open(path, "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")


def guardar(nombre, contenido):
    with open(os.path.join(OUT, nombre), "w", encoding="utf-8") as f:
        f.write(contenido)
    print("  OK ", nombre)


def main():
    os.makedirs(OUT, exist_ok=True)
    print("Generando imprenta (cajas internas) en:", OUT)
    for d, (cw, ch, color) in CAJAS.items():
        bw, bh = cw - BODY_MARGIN, ch - BODY_MARGIN          # cuerpo
        lw, lh = bw + LID_OVER, bh + LID_OVER                # tapa
        uri = datauri(os.path.join(ARTE, f"caja{d}_tapa.jpg"))
        guardar(f"interna_{d}_cuerpo.svg",
                build(bw, bh, H_BODY, bg_fill=color, print_mode=True,
                      titulo=f"CAJA {d} - CUERPO ({int(bw)}x{int(bh)}x{int(H_BODY)} mm)"))
        guardar(f"interna_{d}_tapa.svg",
                build(lw, lh, H_LID, bg_fill=color, top_image=uri, top_rotate=0, print_mode=True,
                      titulo=f"CAJA {d} - TAPA (numero {d})"))
    print("Listo: 6 cuerpos + 6 tapas internas.")


if __name__ == "__main__":
    main()

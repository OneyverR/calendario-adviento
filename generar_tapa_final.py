# -*- coding: utf-8 -*-
"""
Arte final de la tapa principal usando la imagen entregada por el usuario.
La imagen es retrato 3:4 (1500x2000) y la cara de la tapa es 40x30 cm, es decir
30 cm (ancho) x 40 cm (alto): calza exacta sin recorte ni deformacion.
Salida: plantillas/tapa_principal_arte.svg  (300 x 400 mm, imagen embebida, lista para imprenta)
"""
import base64
import os

BASE = os.path.dirname(__file__)
IMG = os.path.join(BASE, "arte", "tapa_principal_imagen.jpg")
OUT = os.path.join(BASE, "plantillas", "tapa_principal_arte.svg")

Wmm, Hmm_ = 300.0, 400.0   # 30 cm x 40 cm (la imagen manda la orientacion)


def main():
    with open(IMG, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    uri = "data:image/jpeg;base64," + b64
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{Wmm}mm" height="{Hmm_}mm" viewBox="0 0 {Wmm} {Hmm_}">'
        f'<image x="0" y="0" width="{Wmm}" height="{Hmm_}" '
        f'preserveAspectRatio="xMidYMid slice" xlink:href="{uri}"/>'
        f'</svg>'
    )
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    print("OK ->", OUT, "  (", round(len(svg) / 1024), "KB )")


if __name__ == "__main__":
    main()

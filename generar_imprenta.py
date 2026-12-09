# -*- coding: utf-8 -*-
"""
Elementos de IMPRENTA de la caja principal, con el diseno final:
  - CUERPO: verde #123F2A a sangre + troquel (corte/doblez).
  - TAPA  : imagen navidena en el panel superior + faldon verde + troquel.
Cada pieza se imprime al 100% (mm) con 3 mm de sangrado.
Salidas en imprenta/.
"""
import base64
import os
from troquel_doble import build

BASE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(BASE, "arte", "tapa_principal_imagen.jpg")
OUT = os.path.join(BASE, "imprenta")

VERDE = "#123F2A"     # mismo verde de la tapa / cuerpo
CLR = 3.0             # holgura de la tapa sobre la base


def guardar(nombre, contenido):
    with open(os.path.join(OUT, nombre), "w", encoding="utf-8") as f:
        f.write(contenido)
    print("  OK ", nombre)


ESPECIFICACIONES = """# Caja principal - Especificaciones de imprenta

Proyecto: Calendario de Adviento (caja principal)
Escala: imprimir **al 100%** (unidades en milimetros). No ajustar a pagina.

## Piezas
1. **caja_principal_cuerpo.svg** - cuerpo (bandeja) 400 x 300 x 100 mm.
2. **caja_principal_tapa.svg** - tapa que calza sobre el cuerpo, 403 x 303 x 40 mm
   (403 = 400 + 3 de holgura).

## Colores
- Verde caja: **{verde}** (cuerpo completo y faldon de la tapa).
- Tapa (cara superior): imagen entregada (patron navideno rojo/verde/dorado),
  a sangre sobre el panel superior.
- Dorado/rojo: los de la propia imagen.

## Lineas del troquel
- **Negro solido = CORTE** (linea de troquel).
- **Azul punteado = HENDIDO / doblez** (todos los dobleces van hacia el interior).

## Produccion
- Sangrado: **3 mm** alrededor del corte (el color ya sale a sangre).
- Material sugerido: carton/cartulina de 300-350 g/m2 (o microcorrugado para mas cuerpo).
- Imprimir el color por la **cara exterior**; hender por la cara interior.
- Acabado sugerido: mate o softtouch; el dorado de la imagen admite estampado/hotstamping si se desea.
- Sin pegamento: la pieza es autotrabable (pestanas de 1B/3B encajan en ranuras de 2B/4B;
  chaflan de esquina = corte en triangulo).

## Orientacion de la imagen (tapa)
La imagen es retrato 3:4 y la cara de la tapa es 40 x 30 cm; la imagen se coloca
gestionando esa correspondencia (su lado de 40 cm sobre el lado de 40 cm de la tapa),
de modo que calza exacta, sin recorte ni deformacion.
""".format(verde=VERDE)


def main():
    os.makedirs(OUT, exist_ok=True)
    print("Generando imprenta en:", OUT)
    with open(IMG, "rb") as f:
        uri = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")

    # CUERPO: verde a sangre + troquel
    guardar("caja_principal_cuerpo.svg",
            build(400, 300, 100, titulo="CAJA PRINCIPAL - CUERPO (40x30x10 cm)",
                  bg_fill=VERDE, print_mode=True))

    # TAPA: imagen en el panel superior + faldon verde + troquel
    guardar("caja_principal_tapa.svg",
            build(400 + CLR, 300 + CLR, 40, titulo="CAJA PRINCIPAL - TAPA (calza sobre la base)",
                  bg_fill=VERDE, top_image=uri, print_mode=True))

    guardar("ESPECIFICACIONES.md", ESPECIFICACIONES)
    print("Listo: cuerpo + tapa + especificaciones.")


if __name__ == "__main__":
    main()

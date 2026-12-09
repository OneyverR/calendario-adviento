# Caja principal - Especificaciones de imprenta

Proyecto: Calendario de Adviento (caja principal)
Escala: imprimir **al 100%** (unidades en milimetros). No ajustar a pagina.

## Piezas
1. **caja_principal_cuerpo.svg** - cuerpo (bandeja) 400 x 300 x 100 mm.
2. **caja_principal_tapa.svg** - tapa que calza sobre el cuerpo, 403 x 303 x 40 mm
   (403 = 400 + 3 de holgura).

## Colores
- Verde caja: **#123F2A** (cuerpo completo y faldon de la tapa).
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

## Cajas internas (6)
- Cada tapa lleva su **numero centrado** con arte vectorial uniforme (marco doble, ramas en las esquinas, copos y destellos), en la familia del diseno base (arte/cajas_internas_base.jpg). Generado por generar_arte_internas.py.
- Colores (cuerpo y faldon): cajas **1, 3, 5 = verde #123F2A** ; cajas **2, 4, 6 = rojo #A0292A**.
- Archivos: imprenta/interna_N_cuerpo.svg y imprenta/interna_N_tapa.svg (N = 1..6).
- Medidas (cuerpo / tapa, mm):
  - Caja 1: 190x190x85 / 194x194x30
  - Cajas 2 y 3: 190x90x85 / 194x94x30
  - Cajas 4 y 5: 140x90x85 / 144x94x30
  - Caja 6: 90x90x85 / 94x94x30
- Mismas indicaciones de corte/doblez, sangrado 3 mm e impresion al 100% que la caja principal.

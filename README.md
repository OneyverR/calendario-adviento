# Calendario de Adviento — Proyecto personal

Calendario de adviento físico con **6 cajas internas** dentro de un **estuche
exterior (base + tapa)**, todo **armable sin pegamento**. Dentro de cada caja
va un **código QR** que lleva a una página web con contenido de nuestra
historia.

> Fase actual: **1 — Diseño estructural** (las plantillas armables).
> El diseño visual (colores, flor dorada, íconos, títulos) y las medidas
> finales se definen en fases siguientes.

## Estructura

```
proyecto-calendario-adviento/
├── generar_plantillas.py   # genera todas las plantillas (parametrico)
├── plantillas/             # SVG imprimibles (salida del script)
└── README.md
```

## Las plantillas (dielines)

Son **cajas auto-trabables**: se doblan las paredes y las lengüetas encajan en
ranuras, sin pegamento. Cada SVG usa 3 tipos de línea:

| Color | Significado |
|-------|-------------|
| ⬛ Negro sólido | **Corte** (tijera/bisturí) |
| 🟦 Azul punteado | **Doblez** (solo marcar y doblar) |
| 🟥 Rojo sólido | **Ranura** (corte interno donde entra la lengüeta) |

Elementos generados (9):

| Archivo | Elemento | Medida (prov.) |
|---------|----------|----------------|
| `ext_base.svg` | Estuche exterior — base | 180×180×50 mm |
| `ext_tapa.svg` | Estuche exterior — tapa | 183×183×30 mm |
| `caja_1.svg` | Caja interna grande (2×2) | 90×90×40 mm |
| `caja_2.svg`, `caja_3.svg` | Cajas anchas (2×1) | 90×45×40 mm |
| `caja_4.svg` | Caja alta (1×2) | 45×90×40 mm |
| `caja_5.svg`, `caja_6.svg` | Cajas largas (3×1) | 135×45×40 mm |
| `tarjeta.svg` | Tarjeta inserto | 90×45 mm |

Las 6 cajas internas **teselan** el fondo del estuche (rejilla de módulo 4×4),
así que encajan sin huecos.

## Cómo generar / cambiar medidas

Las medidas están en la sección **Configuración** de `generar_plantillas.py`
(módulo `U`, alturas, holgura). Cambia lo que quieras y ejecuta:

```powershell
python generar_plantillas.py
```

## Cómo imprimir y armar

1. Abre el SVG e imprime **al 100% (sin escalar)** — las medidas están en mm.
2. Corta el contorno negro. Marca y dobla las líneas azules. Corta las ranuras rojas.
3. Dobla las 4 paredes hacia arriba y mete cada lengüeta en su ranura.

> ⚠️ **Nota de prototipo:** esta es la versión 1 de las plantillas. Lo normal
> en packaging es hacer una **prueba de impresión** para afinar la tolerancia
> lengüeta/ranura (±1 mm) según el grosor de la cartulina. El estuche exterior
> (180 mm) **no cabe en una sola hoja A4/Carta**: para esa pieza conviene
> cartón o imprimir la plantilla en partes (lo resolvemos al definir medidas).

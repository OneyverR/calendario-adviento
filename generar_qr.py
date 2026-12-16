# -*- coding: utf-8 -*-
"""
Genera los 6 codigos QR (uno por caja) que apuntan a las subpaginas de la web,
y una TARJETA imprimible por caja (QR + numero + "Escaneame") para meter dentro.

Cambia BASE_URL si eliges otro hosting y vuelve a ejecutar:
    python generar_qr.py

Salida en qr/:  cajaN.svg, cajaN.png (QR solo) y tarjeta_N.svg (para imprimir).
"""
import os
import segno

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "qr")

# URL base de la web publicada. Cada caja -> BASE_URL + "?c=N" (entra por la
# portada, que luego avanza sola a la caja). GitHub Pages (OneyverR/calendario-adviento):
BASE_URL = "https://oneyverr.github.io/calendario-adviento/"

VERDE = "#123f2a"
ROJO = "#a0292a"
OROC = "#e4cc86"
COLOR = {1: VERDE, 2: ROJO, 3: VERDE, 4: ROJO, 5: VERDE, 6: ROJO}


def tarjeta(n, color, qr_datauri, url):
    """Tarjeta 70x100 mm: cabecera con numero + QR + 'Escaneame'. Fondo blanco
    para que el QR se lea bien."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 70 100" width="70mm" height="100mm">
  <rect x="0" y="0" width="70" height="100" rx="5" fill="#ffffff"/>
  <rect x="2.5" y="2.5" width="65" height="95" rx="4" fill="none" stroke="{color}" stroke-opacity="0.9" stroke-width="0.8"/>
  <rect x="2.5" y="2.5" width="65" height="95" rx="4" fill="none" stroke="{OROC}" stroke-width="0.4"/>
  <!-- cabecera -->
  <rect x="6" y="6" width="58" height="20" rx="3" fill="{color}"/>
  <text x="35" y="12.5" text-anchor="middle" font-family="Segoe UI,system-ui,sans-serif" font-size="2.6" letter-spacing="0.6" fill="{OROC}">CALENDARIO DE ADVIENTO</text>
  <text x="35" y="22.5" text-anchor="middle" font-family="Georgia,serif" font-size="11" font-weight="700" fill="{OROC}">Caja {n}</text>
  <!-- QR -->
  <image x="14" y="31" width="42" height="42" href="{qr_datauri}" xlink:href="{qr_datauri}"/>
  <!-- pie -->
  <text x="35" y="82" text-anchor="middle" font-family="Georgia,serif" font-size="5" font-style="italic" fill="{color}">Escanéame</text>
  <text x="35" y="90" text-anchor="middle" font-family="Segoe UI,system-ui,sans-serif" font-size="2.6" fill="#7a8a7f">Ábreme con la cámara del teléfono</text>
</svg>'''


def main():
    os.makedirs(OUT, exist_ok=True)
    print("Generando QR en:", OUT)
    print("BASE_URL:", BASE_URL)
    for n in range(1, 7):
        # El QR entra por la portada (?c=N); la web muestra la intro y avanza
        # sola a la caja con la transición de cortina.
        url = BASE_URL + f"?c={n}"
        qr = segno.make(url, error="m")
        qr.save(os.path.join(OUT, f"caja{n}.svg"), scale=8, border=4, dark=COLOR[n])
        qr.save(os.path.join(OUT, f"caja{n}.png"), scale=12, border=4, dark=COLOR[n])
        datauri = qr.svg_data_uri(dark=COLOR[n], border=0)
        with open(os.path.join(OUT, f"tarjeta_{n}.svg"), "w", encoding="utf-8") as f:
            f.write(tarjeta(n, COLOR[n], datauri, url))
        print(f"  OK  caja{n}: {url}")
    print("Listo: 6 QR (svg+png) + 6 tarjetas imprimibles.")


if __name__ == "__main__":
    main()

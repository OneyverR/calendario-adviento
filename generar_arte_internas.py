# -*- coding: utf-8 -*-
"""
Arte VECTORIAL uniforme para las tapas de las 6 cajas internas.
Cada tapa: fondo del color de la caja (verde/rojo), marco dorado doble,
ramas doradas en las 4 esquinas, copos y destellos simetricos y el
NUMERO centrado. Mismo lenguaje grafico y mismas proporciones en todas.
Salida: arte/lid_art/cajaN.svg  (viewBox en mm = medidas del cuerpo).
"""
import math
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "arte", "lid_art")

VERDE = "#123F2A"
ROJO = "#A0292A"
ORO = "#C2A35C"
ORO_CLARO = "#D8BE7E"

# dia: (cuerpo_w, cuerpo_h, color)
CAJAS = {
    1: (190, 190, VERDE),
    2: (190, 90, ROJO),
    3: (190, 90, VERDE),
    4: (140, 90, ROJO),
    5: (140, 90, VERDE),
    6: (90, 90, ROJO),
}


def copo(cx, cy, r, sw):
    """Copo de nieve de 6 brazos con ramitas."""
    p = []
    for k in range(6):
        a = math.radians(60 * k)
        dx, dy = math.cos(a), math.sin(a)
        x2, y2 = cx + dx * r, cy + dy * r
        p.append(f'<line x1="{cx:.2f}" y1="{cy:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
                 f'stroke="{ORO}" stroke-width="{sw:.2f}" stroke-linecap="round"/>')
        # ramitas a 0.6 y 0.85 del brazo
        for f, bl in ((0.62, 0.22), (0.85, 0.15)):
            bx, by = cx + dx * r * f, cy + dy * r * f
            for s in (+1, -1):
                ba = a + s * math.radians(55)
                p.append(f'<line x1="{bx:.2f}" y1="{by:.2f}" '
                         f'x2="{bx + math.cos(ba) * r * bl:.2f}" y2="{by + math.sin(ba) * r * bl:.2f}" '
                         f'stroke="{ORO}" stroke-width="{sw:.2f}" stroke-linecap="round"/>')
    return "".join(p)


def destello(cx, cy, r):
    """Estrella/destello de 4 puntas (concavo)."""
    i = r * 0.26
    pts = [(cx, cy - r), (cx + i, cy - i), (cx + r, cy), (cx + i, cy + i),
           (cx, cy + r), (cx - i, cy + i), (cx - r, cy), (cx - i, cy - i)]
    d = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return f'<polygon points="{d}" fill="{ORO}"/>'


def rama(s):
    """Rama con 3 hojas y baya, dibujada hacia dentro desde una esquina (0,0)."""
    g = [f'<path d="M0,0 Q {0.32 * s:.2f},{0.42 * s:.2f} {0.74 * s:.2f},{0.74 * s:.2f}" '
         f'fill="none" stroke="{ORO}" stroke-width="{0.028 * s:.2f}" stroke-linecap="round"/>']
    for cx, cy, ang, rx, ry in [(0.26 * s, 0.30 * s, 28, 0.17 * s, 0.075 * s),
                                 (0.17 * s, 0.52 * s, 72, 0.15 * s, 0.065 * s),
                                 (0.50 * s, 0.56 * s, 42, 0.15 * s, 0.065 * s)]:
        g.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" '
                 f'transform="rotate({ang} {cx:.2f} {cy:.2f})" fill="{ORO}"/>')
    g.append(f'<circle cx="{0.76 * s:.2f}" cy="{0.76 * s:.2f}" r="{0.045 * s:.2f}" fill="{ORO_CLARO}"/>')
    return "".join(g)


def tapa_inner(num, W, H, bg):
    """Contenido del arte (sin la etiqueta <svg>), en coordenadas 0..W x 0..H."""
    S = min(W, H)
    svg = []
    svg.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{bg}"/>')

    # marco doble
    m = S * 0.085
    rx = S * 0.05
    svg.append(f'<rect x="{m:.2f}" y="{m:.2f}" width="{W - 2 * m:.2f}" height="{H - 2 * m:.2f}" '
               f'rx="{rx:.2f}" fill="none" stroke="{ORO}" stroke-width="{S * 0.02:.2f}"/>')
    g = S * 0.035
    svg.append(f'<rect x="{m + g:.2f}" y="{m + g:.2f}" width="{W - 2 * (m + g):.2f}" '
               f'height="{H - 2 * (m + g):.2f}" rx="{rx * 0.7:.2f}" fill="none" stroke="{ORO}" '
               f'stroke-width="{S * 0.006:.2f}" stroke-dasharray="{S * 0.02:.2f} {S * 0.018:.2f}"/>')

    # ramas en las 4 esquinas (dentro del marco)
    rs = S * 0.26
    off = m + g + S * 0.015
    corners = [(off, off, 1, 1), (W - off, off, -1, 1),
               (off, H - off, 1, -1), (W - off, H - off, -1, -1)]
    for x, y, sx, sy in corners:
        svg.append(f'<g transform="translate({x:.2f},{y:.2f}) scale({sx},{sy})">{rama(rs)}</g>')

    # copos (izq/der) y destellos (arriba/abajo), cerca de los bordes, lejos del numero
    e = m + g + S * 0.10
    svg.append(copo(e, H / 2, S * 0.072, S * 0.009))
    svg.append(copo(W - e, H / 2, S * 0.072, S * 0.009))
    svg.append(destello(W / 2, m + g + S * 0.085, S * 0.05))
    svg.append(destello(W / 2, H - (m + g + S * 0.085), S * 0.05))

    # numero centrado
    fs = S * 0.64
    svg.append(f'<text x="{W / 2:.2f}" y="{H / 2:.2f}" font-family="Georgia, \'Times New Roman\', serif" '
               f'font-size="{fs:.2f}" font-weight="700" fill="{ORO_CLARO}" '
               f'text-anchor="middle" dominant-baseline="central">{num}</text>')
    return "\n".join(svg)


def tapa(num, W, H, bg):
    """SVG independiente (para previsualizar y para textura del 3D)."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'width="{W}mm" height="{H}mm">\n{tapa_inner(num, W, H, bg)}\n</svg>')


def main():
    os.makedirs(OUT, exist_ok=True)
    print("Generando arte de tapas internas en:", OUT)
    for d, (W, H, bg) in CAJAS.items():
        with open(os.path.join(OUT, f"caja{d}.svg"), "w", encoding="utf-8") as f:
            f.write(tapa(d, W, H, bg))
        print("  OK  caja%d.svg  (%dx%d)" % (d, W, H))
    print("Listo: 6 artes de tapa.")


if __name__ == "__main__":
    main()

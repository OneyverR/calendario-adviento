# -*- coding: utf-8 -*-
"""
Genera la web del calendario (GitHub Pages) en docs/:
  - index.html         portada
  - caja1..6.html      una subpagina por caja (QR -> cajaN.html)
  - assets/posterN.svg poster/placeholder del video de cada caja
Estetica: navideno moderno/minimal, mobile-first.
Los TEXTOS de abajo son PLACEHOLDER: editalos (o edita el HTML directamente).
"""
import datetime
import os

BASE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(BASE, "docs")
ASSETS = os.path.join(DOCS, "assets")
ANIO = datetime.date.today().year

VERDE = "#123f2a"
ROJO = "#a0292a"
# color por caja (igual que el empaque): 1 verde, 2 rojo, 3 verde, 4 rojo, 5 verde, 6 rojo
COLOR = {1: "verde", 2: "rojo", 3: "verde", 4: "rojo", 5: "verde", 6: "rojo"}

# --- CONTENIDO (placeholder, editable) ---
TITULO_PORTADA = "Para ti"
INTRO_PORTADA = ("Seis cajas, seis momentos. Abre cada una, escanea su código "
                 "y deja que te cuente algo. (Edita este texto)")
TITULOS = {
    1: "El primer mensaje",
    2: "Algo que quiero decirte",
    3: "Un recuerdo nuestro",
    4: "Lo que me haces sentir",
    5: "Una promesa",
    6: "Para el final",
}
MENSAJE = ("Aquí va un mensaje que acompaña al video. Puedes escribir unas líneas "
           "para leer antes o después de darle play. (Edita este texto)")
FIRMA = "Con todo mi amor"


def poster(n, color):
    base = VERDE if color == "verde" else ROJO
    oscuro = "#0b2317" if color == "verde" else "#5f1718"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 640" width="360" height="640">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{base}"/>
      <stop offset="1" stop-color="{oscuro}"/>
    </linearGradient>
  </defs>
  <rect width="360" height="640" fill="url(#g)"/>
  <rect x="16" y="16" width="328" height="608" rx="20" fill="none" stroke="#c2a35c" stroke-opacity="0.45" stroke-width="1.5"/>
  <text x="180" y="232" text-anchor="middle" font-family="Georgia,serif" font-size="150" font-weight="700" fill="#e4cc86">{n}</text>
  <circle cx="180" cy="372" r="46" fill="none" stroke="#e4cc86" stroke-width="2.5"/>
  <polygon points="166,348 166,396 206,372" fill="#e4cc86"/>
  <text x="180" y="470" text-anchor="middle" font-family="Segoe UI,system-ui,sans-serif" font-size="19" letter-spacing="1" fill="#f4efe4">Tu mensaje en video</text>
  <text x="180" y="498" text-anchor="middle" font-family="Segoe UI,system-ui,sans-serif" font-size="14" fill="#aebcaf">próximamente</text>
</svg>'''


HEAD = '''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0b2317">
<title>{title}</title>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<canvas class="snow" aria-hidden="true"></canvas>
<main class="wrap">'''

FOOT = '''  <footer>Hecho con <span class="corazon">&#9829;</span> &middot; {anio}</footer>
</main>
{scripts}<script src="assets/snow.js"></script>
</body>
</html>'''


def portada():
    tiles = []
    for n in range(1, 7):
        tiles.append(
            f'    <a class="tile {COLOR[n]}" href="caja{n}.html">'
            f'<span class="num">{n}</span><span class="lbl">Caja</span></a>')
    return (HEAD.format(title=TITULO_PORTADA + " · Calendario de Adviento")
            + f'''
  <p class="kicker">Calendario de Adviento</p>
  <h1>{TITULO_PORTADA.rsplit(" ", 1)[0]} <span class="oro">{TITULO_PORTADA.rsplit(" ", 1)[-1]}</span></h1>
  <p class="lead">{INTRO_PORTADA}</p>
  <div class="hr"></div>
  <p class="lead">Elige una caja:</p>
  <nav class="grid">
{chr(10).join(tiles)}
  </nav>
''' + FOOT.format(anio=ANIO, scripts=""))


def subpagina(n):
    prev_href, prev_txt = (f"caja{n-1}.html", f"&larr; Caja {n-1}") if n > 1 else ("index.html", "&larr; Inicio")
    next_href, next_txt = (f"caja{n+1}.html", f"Caja {n+1} &rarr;") if n < 6 else ("index.html", "Inicio &rarr;")
    return (HEAD.format(title=f"Caja {n} · {TITULOS[n]}")
            + f'''
  <div class="topbar">
    <a class="back" href="index.html">&larr; Inicio</a>
    <span class="counter">Caja {n} / 6</span>
  </div>
  <p class="caja-num">{n}</p>
  <h2 class="caja-title">{TITULOS[n]}</h2>

  <!-- El video aparece solo si existe docs/videos/caja{n}.mp4; si no, se ve el póster. -->
  <div class="stage" data-video="videos/caja{n}.mp4" data-poster="assets/poster{n}.svg">
    <span class="soon">Video próximamente</span>
    <img class="poster" src="assets/poster{n}.svg" alt="Video de la caja {n} (próximamente)">
  </div>

  <div class="message">
    <p>{MENSAJE}</p>
    <p class="firma">&mdash; {FIRMA}</p>
  </div>

  <nav class="pager">
    <a href="{prev_href}">{prev_txt}</a>
    <a href="{next_href}">{next_txt}</a>
  </nav>
''' + FOOT.format(anio=ANIO, scripts='<script src="assets/video-slot.js"></script>\n'))


def main():
    os.makedirs(ASSETS, exist_ok=True)
    os.makedirs(os.path.join(DOCS, "videos"), exist_ok=True)
    with open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8") as f:
        f.write(portada())
    print("  OK  index.html")
    for n in range(1, 7):
        with open(os.path.join(DOCS, f"caja{n}.html"), "w", encoding="utf-8") as f:
            f.write(subpagina(n))
        with open(os.path.join(ASSETS, f"poster{n}.svg"), "w", encoding="utf-8") as f:
            f.write(poster(n, COLOR[n]))
        print(f"  OK  caja{n}.html + poster{n}.svg")
    # .nojekyll para que GitHub Pages sirva los archivos tal cual
    open(os.path.join(DOCS, ".nojekyll"), "w").close()
    print("Listo: portada + 6 subpaginas + posters.")


if __name__ == "__main__":
    main()

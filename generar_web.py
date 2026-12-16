# -*- coding: utf-8 -*-
"""
Genera la web del calendario (GitHub Pages) en docs/:
  - index.html         portada SCROLLYTELLING (Inicio -> Las cajas -> Momentos)
  - caja1..6.html      subpagina por caja (QR -> cajaN.html), hero cinematografico
                       con el video que se revela + mensaje
  - assets/posterN.svg poster/placeholder del video de cada caja
Estetica: scrollytelling navideno, mobile-first. Vanilla + GSAP.
Los TEXTOS de abajo son PLACEHOLDER: editalos y vuelve a ejecutar.
"""
import datetime
import os

BASE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(BASE, "docs")
ASSETS = os.path.join(DOCS, "assets")
ANIO = datetime.date.today().year

VERDE = "#123f2a"
ROJO = "#a0292a"
COLOR = {1: "verde", 2: "rojo", 3: "verde", 4: "rojo", 5: "verde", 6: "rojo"}

# --- CONTENIDO (placeholder, editable) ---
PORTADA_SCRIPT = "Nuestra"
PORTADA_BIG = "HISTORIA"
TEASER_CAP_T = "Cada caja, un momento"
TEASER_CAP_S = "Tu video se revela al abrir — como este, pero con los tuyos."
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

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;700;900'
         '&family=Great+Vibes&display=swap" rel="stylesheet">')
GSAP = ('<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>'
        '<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>')
CURTAIN = ('<div class="curtain" aria-hidden="true">'
           '<div class="panel top"></div><div class="panel bottom"></div>'
           '<div class="emblem"><span class="hc">&#9829;</span></div></div>\n')


def head(title):
    return ('<!doctype html>\n<html lang="es">\n<head>\n'
            '<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<meta name="theme-color" content="#071711">\n'
            f'<title>{title}</title>\n{FONTS}\n'
            '<link rel="stylesheet" href="assets/style.css">\n'
            '<script>document.documentElement.className+=" js"</script>\n'
            '</head>\n<body')


def poster(n, color):
    base = VERDE if color == "verde" else ROJO
    oscuro = "#0b2317" if color == "verde" else "#5f1718"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 640" width="360" height="640">
  <defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{base}"/><stop offset="1" stop-color="{oscuro}"/></linearGradient></defs>
  <rect width="360" height="640" fill="url(#g)"/>
  <rect x="16" y="16" width="328" height="608" rx="20" fill="none" stroke="#c2a35c" stroke-opacity="0.45" stroke-width="1.5"/>
  <text x="180" y="300" text-anchor="middle" font-family="Georgia,serif" font-size="150" font-weight="700" fill="#e4cc8622">{n}</text>
  <circle cx="180" cy="340" r="46" fill="none" stroke="#e4cc86" stroke-width="2.5"/>
  <polygon points="166,316 166,364 206,340" fill="#e4cc86"/>
  <text x="180" y="438" text-anchor="middle" font-family="Segoe UI,system-ui,sans-serif" font-size="18" letter-spacing="1" fill="#f4efe4">Tu mensaje en video</text>
</svg>'''


def portada():
    tiles = "\n".join(
        f'        <a class="tile {"v" if COLOR[n]=="verde" else "r"}" href="caja{n}.html">{n}</a>'
        for n in range(1, 7))
    return (head(f"{PORTADA_SCRIPT} {PORTADA_BIG} · Calendario de Adviento") + ' class="portada">\n'
            + CURTAIN +
            '<canvas class="snow" aria-hidden="true"></canvas>\n'
            '<div class="scroller"></div>\n'
            '<div class="stage">\n'
            '  <section class="chapter c1"><div>\n'
            '    <p class="kicker">Calendario de Adviento <b>· para los dos</b></p>\n'
            f'    <p class="script">{PORTADA_SCRIPT}</p>\n'
            f'    <h1 class="big">{PORTADA_BIG}</h1>\n'
            '    <p class="hint">Desliza para empezar <span class="chev">&#8964;</span></p>\n'
            '  </div></section>\n'
            '  <section class="chapter c2" style="opacity:0"><div>\n'
            '    <div class="teaser"><div class="num">1</div><div class="play"></div>'
            '<div class="frame"></div><div class="veil"></div></div>\n'
            f'    <div class="cap"><p class="t">{TEASER_CAP_T}</p><p class="s">{TEASER_CAP_S}</p></div>\n'
            '  </div></section>\n'
            '  <section class="chapter c3"><div>\n'
            '    <p class="k">Y al final</p>\n    <h2>Elige una caja</h2>\n'
            f'    <nav class="grid">\n{tiles}\n    </nav>\n'
            f'    <p class="foot">Hecho con <span class="cz">&#9829;</span> para ti &middot; {ANIO}</p>\n'
            '  </div></section>\n'
            '</div>\n'
            '<div class="timeline">\n'
            '  <div class="labels"><span class="l0 on">Inicio</span><span class="l1">Las cajas</span><span class="l2">Momentos</span></div>\n'
            '  <div class="track"><div class="fill"></div></div>\n'
            '</div>\n'
            f'{GSAP}\n<script src="assets/transition.js"></script>\n'
            '<script src="assets/snow.js"></script>\n<script src="assets/portada.js"></script>\n'
            '</body>\n</html>')


def subpagina(n):
    prev_href, prev_txt = (f"caja{n-1}.html", f"&larr; Caja {n-1}") if n > 1 else ("index.html", "&larr; Inicio")
    next_href, next_txt = (f"caja{n+1}.html", f"Caja {n+1} &rarr;") if n < 6 else ("index.html", "Inicio &rarr;")
    return (head(f"Caja {n} · {TITULOS[n]}") + f' class="caja {COLOR[n]}">\n'
            + CURTAIN +
            '<canvas class="snow" aria-hidden="true"></canvas>\n'
            '<div class="topbar">\n'
            '  <a class="back" href="index.html">&larr; Inicio</a>\n'
            f'  <span class="counter">Caja {n} / 6</span>\n'
            '</div>\n'
            '<section class="hero"><div>\n'
            '  <p class="script">Caja</p>\n'
            f'  <p class="cnum">{n}</p>\n'
            f'  <h1 class="ctitle">{TITULOS[n]}</h1>\n'
            f'  <div class="stagevid" data-video="videos/caja{n}.mp4" data-poster="assets/poster{n}.svg">\n'
            '    <span class="soon">Video próximamente</span>\n'
            f'    <img class="poster" src="assets/poster{n}.svg" alt="Video de la caja {n}">\n'
            '    <div class="veil"></div>\n'
            '  </div>\n'
            '  <p class="scrollhint">Desliza para leer &#8964;</p>\n'
            '</div></section>\n'
            '<section class="msg">\n'
            '  <div class="card reveal">\n'
            f'    <p>{MENSAJE}</p>\n    <p class="firma">&mdash; {FIRMA}</p>\n'
            '  </div>\n'
            '</section>\n'
            '<nav class="pager reveal">\n'
            f'  <a href="{prev_href}">{prev_txt}</a>\n  <a href="{next_href}">{next_txt}</a>\n'
            '</nav>\n'
            '<script src="assets/transition.js"></script>\n'
            '<script src="assets/snow.js"></script>\n<script src="assets/caja.js"></script>\n'
            '</body>\n</html>')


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
    open(os.path.join(DOCS, ".nojekyll"), "w").close()
    print("Listo: portada scrollytelling + 6 subpaginas + posters.")


if __name__ == "__main__":
    main()

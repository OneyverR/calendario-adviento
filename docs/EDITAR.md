# Cómo editar la web (de afuera hacia adentro)

La web vive en `docs/` y se publica con **GitHub Pages**. Es una **portada**
(`index.html`) + **6 subpáginas** (`caja1.html` … `caja6.html`), una por cada
caja/QR. Estética navideña minimal, pensada para el móvil.

## 1) Poner los videos (lo principal)

Graba un video por caja y guárdalo aquí con el nombre exacto:

```
docs/videos/caja1.mp4
docs/videos/caja2.mp4
...
docs/videos/caja6.mp4
```

No hay que tocar el HTML: si el archivo existe, la página muestra el
reproductor automáticamente; si no, muestra el póster "Video próximamente".

- Formato recomendado: **.mp4 (H.264 + AAC)**. Vertical (9:16) se ve genial.
- Mantén cada video por debajo de ~50–80 MB para que cargue rápido en datos.

## 2) Cambiar textos (título, mensajes, firma)

Edita las constantes al inicio de **`generar_web.py`** y vuelve a generar:

```powershell
python generar_web.py
```

- `TITULO_PORTADA`, `INTRO_PORTADA` → la portada.
- `TITULOS` → el título de cada caja.
- `MENSAJE`, `FIRMA` → el texto bajo el video.

(También puedes editar el HTML a mano si prefieres, pero si luego corres el
script se sobrescribe.)

## 3) Ver la web en tu compu

```powershell
cd docs
python -m http.server 8000
```

Abre http://localhost:8000 en el navegador.

## 4) Publicar en GitHub Pages

En GitHub: **Settings → Pages → Build and deployment → Deploy from a branch**,
rama `main`, carpeta **`/docs`**. Quedará en:
`https://oneyverr.github.io/calendario-adviento/` y cada QR apunta a
`.../caja1.html` … `.../caja6.html`.

> ⚠️ El repo es **privado**. GitHub Pages en repos privados requiere plan de
> pago (Pro). Si lo quieres gratis: hazlo **público**, o usa un hosting gratis
> (Netlify, Cloudflare Pages, Vercel) subiendo la carpeta `docs/`.

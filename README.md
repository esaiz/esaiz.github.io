# esaiz.es

Bitácora técnica de Esteban Saiz, generada con [Hugo](https://gohugo.io/) (Extended, 0.170) y publicada en GitHub Pages con GitHub Actions.

- `content/bitacora/AAAA-MM-DD-slug.md`: una entrada por fichero, con su fecha (`buildFuture = false`: lo que tiene fecha futura no sale hasta su día). URL: `/AAAA/MM/slug/`.
- **Dos idiomas:** el español en la raíz y el inglés en `/en/`. La traducción de un fichero va a su lado con `.en.md` (`entrada.md` y `entrada.en.md`), con su `slug` en inglés y la misma fecha; lo que no se traduce no sale en inglés. El enlace para cambiar de idioma y las etiquetas `hreflang` salen solos. Textos de las plantillas: `i18n/es.toml` e `i18n/en.toml`.
- `content/acerca.md` y las páginas de `content/tags/`: además, redirigen las direcciones de la web de 2017 (`nordicjs.html`, `autor.html`, `cv.html`, `/javascript/`…, las versiones `/amp/`).
- `layouts/`: el tema propio, de texto plano (monoespaciada del sistema, sin JS, Gruvbox claro u oscuro según el sistema).
- `assets/estilo.css`, `static/` (favicon, `CNAME` y la foto de la entrada de Nordic.js en su ruta de 2017).
- `static/mareos/wrapped/AAAA/`: el Wrapped del año del blog Mareos de un geek (`index.html` y `tarjeta.png` para redes). No se edita aquí: lo genera `herramientas/wrapped.py` del repositorio `mareos` y se sube con un *push*. Desde el 12-dic-2026 hay una vista previa de 2026 en borrador (con `noindex`); la definitiva, el 31-dic.
- Feeds en las direcciones de siempre: `/feed.xml` (RSS) y `/feed.json` (JSON Feed); en inglés, `/en/feed.xml` y `/en/feed.json`.

## En local

```sh
git pull
hugo server                                     # lo publicado, en http://localhost:1313/ (Ctrl+C para parar)
hugo server -D                                  # más las entradas con draft: true
hugo server --config hugo.toml,borradores.toml  # más los borradores, que viven en otro repositorio (privado)
```

## Escribir una entrada

```sh
hugo new content bitacora/2027-01-12-titulo-de-la-entrada.md
```

Sale con título, fecha (la del nombre, a las 20:00), `slug` y `draft: true`. Etiquetas en minúscula; imágenes en `static/media/AAAA/` (`![descripción](/media/AAAA/foto.jpg)`). Para publicarla: quitar `draft: true`, *commit* y *push* a la rama `master`. Una fecha futura sale ese día, con la compilación diaria del *workflow*.

## Publicar

`.github/workflows/hugo.yml` publica con cada *push* a la rama `master` y cada mañana (para las entradas con fecha futura); Pages tiene como origen «GitHub Actions». Mientras `enObras = true` (`hugo.toml`), la portada muestra «Recuperando datos…» en lugar de la lista. La web de 2017 sigue en la rama `publii-2017`, con la etiqueta `web-2017` (vuelta atrás: Pages desde `publii-2017`).

Estado y plan del proyecto: `SEGUIMIENTO-ESAIZ.md` y `esaiz-propuesta.md`, en el repositorio privado `blog-tai` (`../../mareos/blog-tai/`).

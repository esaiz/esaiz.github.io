<div align="center">

<a href="https://esaiz.es/"><img src="static/favicon.svg" width="128" height="128" alt="Logo de esaiz.es: una terminal con cara de mareo"></a>

# esaiz.es

[Español](https://esaiz.es/) · [English](https://esaiz.es/en/)

[![Publicar esaiz.es](https://github.com/esaiz/esaiz.github.io/actions/workflows/hugo.yml/badge.svg?branch=master)](https://github.com/esaiz/esaiz.github.io/actions/workflows/hugo.yml)
[![Comprobaciones](https://github.com/esaiz/esaiz.github.io/actions/workflows/comprobaciones.yml/badge.svg?branch=master)](https://github.com/esaiz/esaiz.github.io/actions/workflows/comprobaciones.yml)
[![Enlaces externos](https://github.com/esaiz/esaiz.github.io/actions/workflows/enlaces-externos.yml/badge.svg?branch=master)](https://github.com/esaiz/esaiz.github.io/actions/workflows/enlaces-externos.yml)

[![Versión de Hugo](https://img.shields.io/badge/dynamic/yaml?url=https%3A%2F%2Fraw.githubusercontent.com%2Fesaiz%2Fesaiz.github.io%2Fmaster%2F.github%2Factions%2Fhugo%2Faction.yml&query=%24.inputs.version.default&label=Hugo&logo=hugo&color=fe8019)](https://gohugo.io/)
[![Último commit](https://img.shields.io/github/last-commit/esaiz/esaiz.github.io/master?label=%C3%BAltimo%20commit&color=b8bb26)](https://github.com/esaiz/esaiz.github.io/commits/master)
[![Código: MIT](https://img.shields.io/badge/c%C3%B3digo-MIT-83a598)](LICENSE)
[![Textos: CC BY-NC-ND 4.0](https://img.shields.io/badge/textos-CC%20BY--NC--ND%204.0-83a598)](LICENCIA-TEXTOS.md)

<a href="https://mareosdeungeek.es/"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/logos/mareos-oscuro.svg"><img src=".github/logos/mareos-claro.svg" width="40" height="40" alt="Logo de Mareos de un geek"></picture></a><br>
<sub>También escribo en <a href="https://mareosdeungeek.es/">Mareos de un geek</a></sub>

</div>

Bitácora técnica de Esteban Saiz, generada con [Hugo](https://gohugo.io/) (Extended, 0.170) y publicada en GitHub Pages con GitHub Actions.

- `content/bitacora/AAAA-MM-DD-slug.md`: una entrada por fichero, con su fecha (`buildFuture = false`: lo que tiene fecha futura no sale hasta su día). URL: `/AAAA/MM/slug/`.
- **Dos idiomas:** el español en la raíz y el inglés en `/en/`. La traducción de un fichero va a su lado con `.en.md` (`entrada.md` y `entrada.en.md`), con su `slug` en inglés y la misma fecha; lo que no se traduce no sale en inglés. El enlace para cambiar de idioma y las etiquetas `hreflang` salen solos. Textos de las plantillas: `i18n/es.toml` e `i18n/en.toml`.
- `content/acerca.md` y las páginas de `content/tags/`: además, redirigen las direcciones de la web de 2017 (`nordicjs.html`, `autor.html`, `cv.html`, `/javascript/`…, las versiones `/amp/`).
- `content/temario-tai.md`: la página de descarga del temario TAI (`/temario-tai/`). Su texto está en `layouts/_default/temario-tai.html`; sus estilos, en `assets/temario-tai.css`, y las capturas, en `static/temario-tai/`. Con `noindex: true` en la cabecera, una página no sale en los buscadores.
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

## Comprobaciones

| *Workflow* | Qué mira | Cuándo |
|---|---|---|
| `hugo.yml` | Los enlaces internos: si hay uno roto, no publica | Cada *push* a `master` y cada mañana |
| `comprobaciones.yml` | Enlaces internos, HTML y accesibilidad (`html-validate`) | Cada *push* a `master` y cada *pull request* |
| `enlaces-externos.yml` | Páginas de otros que ya no existen; no bloquea la publicación | Los lunes |

En local, con Python y Node:

```sh
hugo
python -I herramientas/enlaces.py internos public
python -I herramientas/enlaces.py externos public
cd herramientas/html && npm ci --ignore-scripts && npm run comprobar
```

La versión de Hugo y su huella se cambian solo en `.github/actions/hugo/action.yml`. Las acciones van fijadas a un *commit* exacto y Dependabot propone las actualizaciones cada mes. Aceptar una es un *push* a `master`: publica la web.

## Licencia

El código, [MIT](LICENSE). Los textos y las fotos, [CC BY-NC-ND 4.0](LICENCIA-TEXTOS.md). Los logos y el Wrapped de Mareos de un geek quedan fuera de las dos.

Estado y plan del proyecto: `SEGUIMIENTO-ESAIZ.md` y `esaiz-propuesta.md`, en el repositorio privado `blog-tai` (`../../mareos/blog-tai/`).

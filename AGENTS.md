# esaiz.es · bitácora técnica en Hugo

Instrucciones para cualquier agente (OpenCode lee este fichero; Claude Code lo importa desde `CLAUDE.md`).

> **Dónde está el material (15-nov-2026).** Este repo se usa en dos equipos con layouts distintos:
>
> | Equipo | Este repo | Seguimiento | Material de trabajo y `AGENTS.md` del paraguas |
> |---|---|---|---|
> | Trabajo | `Blog-TAI/esaiz.es/` (anidado) | `../SEGUIMIENTO-ESAIZ.md` | `../_trabajo/esaiz/…`, `../AGENTS.md` |
> | Personal | `Proyectos/esaiz/esaiz.github.io/`, rama `hugo` (hermana de `blog-tai/`) | `../blog-tai/SEGUIMIENTO-ESAIZ.md` | `../blog-tai/_trabajo/esaiz/…`, `../blog-tai/AGENTS.md` |
>
> En el **equipo personal**, cualquier ruta `../X` de la documentación se traduce como `../blog-tai/X` (y `../_trabajo/esaiz/…` como `../blog-tai/_trabajo/esaiz/…`). El clon único se deja en `master` por decisión del autor: para trabajar en la bitácora basta **`git switch hugo`** en este mismo repositorio (y `git switch master` para volver), sin *worktree* ni clon aparte y sin mover nada. El perfil **Web** de VS Code sirve para las dos ramas porque la carpeta es la misma. **Un *push* a `hugo` publica en esaiz.es**: nunca sin petición expresa del autor.

## Qué es

Web personal del autor: bitácora técnica de texto plano hecha con Hugo, que recrea con su fecha las notas de su trayectoria desde 2017. Repositorio **público** `esaiz/esaiz.github.io` (GitHub Pages gratis solo publica desde públicos): la web nueva va en la rama **`hugo`**; `master` sirve todavía la web de 2017 (etiqueta `web-2017`). **Nada privado en este repositorio.**

## Cómo se trabaja

- Plan y decisiones: `esaiz-propuesta.md` (en `blog-tai`); maqueta en `_trabajo/esaiz/maqueta/` y cuestionario de vivencias (lo contesta el autor) en `_trabajo/esaiz/vivencias.md`, ambos en `blog-tai` (ruta exacta según el equipo: ver «Dónde está el material»). El contenido sale de las vivencias del autor, no de los calendarios de Perplexity (guion, no fuente).
- `content/bitacora/AAAA-MM-DD-slug.md`, una entrada por fichero, publicadas con la fecha que les corresponde.
- Hugo Extended (`winget install Hugo.Hugo.Extended --source winget`); probar con `hugo server` (o `--config hugo.toml,borradores.toml` para ver también los borradores).
- **Guía paso a paso** (ver en local otro día, revisar y publicar borradores, lanzamiento, entradas futuras): `_trabajo/esaiz/como-trabajar.md` (en `blog-tai`). Los borradores pasan a `content/` solo con `_trabajo/esaiz/pasar_a_content.py` (en `blog-tai`), que rechaza los que conservan comentarios HTML (notas `AUTOR`).
- **En producción desde el 14-nov-2026: cada *push* a `hugo` publica en esaiz.es.** No subir nada que no esté revisado. Portada provisional mientras `enObras = true`. No tocar `master` (vuelta atrás) ni el DNS.

## Reglas comunes

- Español de España en la documentación y los comentarios.
- **Seguimiento:** el estado, el registro de sesiones y las decisiones de este proyecto están en **`SEGUIMIENTO-ESAIZ.md`, en el repositorio `blog-tai`** (ruta exacta según el equipo: ver «Dónde está el material»). Se lee lo primero al retomar y se pone al día al cerrar.
- **Cierre de sesión** («cerramos»): seguimiento al día, *commit* y *push* aquí y en `blog-tai` si ha cambiado. Los *commits* van con el correo **personal** del autor.
- Nada de esto se anota en notas diarias ni en vaults personales.
- Ficheros en UTF-8 sin BOM y LF.

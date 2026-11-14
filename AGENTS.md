# esaiz.es · bitácora técnica en Hugo

Instrucciones para cualquier agente (OpenCode lee este fichero; Claude Code lo importa desde `CLAUDE.md`).

## Qué es

Web personal del autor: bitácora técnica de texto plano hecha con Hugo, que recrea con su fecha las notas de su trayectoria desde 2017. Repositorio **público** `esaiz/esaiz.github.io` (GitHub Pages gratis solo publica desde públicos): la web nueva va en la rama **`hugo`**; `master` sirve todavía la web de 2017 (etiqueta `web-2017`). **Nada privado en este repositorio.**

## Cómo se trabaja

- Plan y decisiones: `../esaiz-propuesta.md`; maqueta en `../_trabajo/esaiz/maqueta/`; cuestionario de vivencias (lo contesta el autor) en `../_trabajo/esaiz/vivencias.md`. El contenido sale de las vivencias del autor, no de los calendarios de Perplexity (guion, no fuente).
- `content/bitacora/AAAA-MM-DD-slug.md`, una entrada por fichero, publicadas con la fecha que les corresponde.
- Hugo Extended (`winget install Hugo.Hugo.Extended --source winget`); probar con `hugo server` (o `--config hugo.toml,borradores.toml` para ver también los borradores).
- **Guía paso a paso** (ver en local otro día, revisar y publicar borradores, lanzamiento, entradas futuras): `../_trabajo/esaiz/como-trabajar.md`. Los borradores pasan a `content/` solo con `../_trabajo/esaiz/pasar_a_content.py`, que rechaza los que conservan comentarios HTML (notas `AUTOR`).
- **En producción desde el 14-nov-2026: cada *push* a `hugo` publica en esaiz.es.** No subir nada que no esté revisado. Portada provisional mientras `enObras = true`. No tocar `master` (vuelta atrás) ni el DNS.

## Reglas comunes

- Español de España en la documentación y los comentarios.
- **Seguimiento:** el estado, el registro de sesiones y las decisiones de este proyecto están en `../SEGUIMIENTO-ESAIZ.md`, en el repositorio `blog-tai` (este repositorio vive dentro de su carpeta; ver `../AGENTS.md` para montar todo en otro equipo). Se lee lo primero al retomar y se pone al día al cerrar.
- **Cierre de sesión** («cerramos»): seguimiento al día, *commit* y *push* aquí y en `blog-tai` si ha cambiado. Los *commits* van con el correo **personal** del autor.
- Nada de esto se anota en notas diarias ni en vaults personales.
- Ficheros en UTF-8 sin BOM y LF.

# esaiz.es · bitácora técnica en Hugo

Instrucciones para cualquier agente (OpenCode lee este fichero; Claude Code lo importa desde `CLAUDE.md`).

> **Dónde está el material (9-dic-2026).** En todos los equipos, este repo está en `~/dev/esaiz/esaiz.github.io/` (rama `master`; montaje de dev-config: `montar esaiz ~/dev`). El seguimiento, la propuesta, la guía y los borradores **son privados** y están en el repositorio `blog-tai`, en otro espacio: `~/dev/mareos/blog-tai/` (desde aquí, `../../mareos/blog-tai/`). Las rutas `_trabajo/esaiz/…`, `esaiz-propuesta.md` y `SEGUIMIENTO-ESAIZ.md` de este fichero son de `blog-tai`. **Un *push* a `master` publica en esaiz.es**: nunca sin petición expresa del autor.

## Qué es

Web personal del autor: bitácora técnica de texto plano hecha con Hugo, que recrea con su fecha las notas de su trayectoria desde 2017. Repositorio **público** `esaiz/esaiz.github.io` (GitHub Pages gratis solo publica desde públicos): la web nueva va en la rama **`master`**; la web de 2017 se conserva como vuelta atrás en la rama **`publii-2017`** (etiqueta `web-2017`). **Nada privado en este repositorio.**

## Cómo se trabaja

- Plan y decisiones: `esaiz-propuesta.md` (en `blog-tai`); maqueta en `_trabajo/esaiz/maqueta/` y cuestionario de vivencias (lo contesta el autor) en `_trabajo/esaiz/vivencias.md`, ambos en `blog-tai` (ver «Dónde está el material»). El contenido sale de las vivencias del autor, no de los calendarios de Perplexity (guion, no fuente).
- `content/bitacora/AAAA-MM-DD-slug.md`, una entrada por fichero, publicadas con la fecha que les corresponde.
- Hugo Extended (`winget install Hugo.Hugo.Extended --source winget`); probar con `hugo server` (o `--config hugo.toml,borradores.toml` para ver también los borradores).
- **Guía paso a paso** (ver en local otro día, revisar y publicar borradores, lanzamiento, entradas futuras): `_trabajo/esaiz/como-trabajar.md` (en `blog-tai`). Los borradores pasan a `content/` solo con `_trabajo/esaiz/pasar_a_content.py` (en `blog-tai`), que rechaza los que conservan comentarios HTML (notas `AUTOR`).
- **En producción desde el 14-nov-2026: cada *push* a `master` publica en esaiz.es.** No subir nada que no esté revisado. Portada provisional mientras `enObras = true`. No tocar `publii-2017` (vuelta atrás) ni el DNS.

## Reglas comunes

- Español de España en la documentación y los comentarios.
- **Seguimiento:** el estado, el registro de sesiones y las decisiones de este proyecto están en **`SEGUIMIENTO-ESAIZ.md`, en el repositorio privado `blog-tai`** (`../../mareos/blog-tai/SEGUIMIENTO-ESAIZ.md`; no se mueve aquí porque este repositorio es público). Se lee lo primero al retomar y se pone al día al cerrar.
- **Documentación siempre al día** (regla del autor, 10-dic-2026). Si un cambio toca cómo se monta o se usa el proyecto, o en qué estado está, se actualizan en la misma sesión estos tres:
  - `../../mareos/blog-tai/SEGUIMIENTO-ESAIZ.md`;
  - `../../mareos/blog-tai/ESTADO-PROYECTOS.md`;
  - `README.md`, que tiene que bastar para arrancar en un equipo nuevo. Es público: nada privado en él.

  No se cierra una sesión con alguno de los tres desfasado.
- **Cierre de sesión** («cerramos»): seguimiento al día, *commit* y *push* aquí y en `blog-tai` si ha cambiado. Los *commits* van con el correo **personal** del autor.
  - Al cerrar, pon al día la cabecera del seguimiento (`proxima_accion`, `actualizado`, `espera` y `hitos`) y sus tareas.
- Nada de esto se anota en el vault de Obsidian de la máquina de trabajo (Codere) ni en sus notas diarias. El vault personal de Obsidian (Dropbox, equipo personal) sí puede organizar y enlazar este proyecto; la fuente de verdad sigue siendo `SEGUIMIENTO-ESAIZ.md`.
- Ficheros en UTF-8 sin BOM y LF.

## Skills

Las de dominio las enlaza `montar` desde `dev-config` (línea `skills esaiz/esaiz.github.io …` de `espacios/esaiz.txt`) en `.claude/skills/`, y no se suben a este repo: están en `.git/info/exclude`. Las transversales son globales (`agentes/comun/skills-globales.txt`). Para cambiarlas: se edita esa línea en `dev-config` y se relanza `montar esaiz ~/dev`.

- `seo`: SEO técnico.
- `web-quality-audit`: auditoría de calidad web.
- `accessibility`: auditoría de accesibilidad web.
- `core-web-vitals`: métricas de rendimiento web.
- `github-actions-hardening`: seguridad de los workflows de GitHub Actions.

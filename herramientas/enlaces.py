"""Comprueba los enlaces de la web ya generada. Solo usa la biblioteca estándar de Python.

  python -I herramientas/enlaces.py internos public   páginas, anclas, imágenes y estilos del propio sitio
  python -I herramientas/enlaces.py externos public   páginas de otros que ya no existen

En los externos solo cuentan como rotos los 404, los 410 y los dominios que no existen. Muchas webs rechazan a los
robots (403, 429, 999…) aunque funcionen: esos casos se listan aparte y no dan error.
"""
import socket
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urldefrag, urljoin, urlsplit

SITIO = "https://esaiz.es"
AGENTE = "Mozilla/5.0 (compatible; comprobador-de-enlaces)"


class Pagina(HTMLParser):
    def __init__(self):
        super().__init__()
        self.enlaces, self.anclas = [], set()

    def handle_starttag(self, etiqueta, atributos):
        a = dict(atributos)
        self.anclas.update(v for v in (a.get("id"), a.get("name")) if v)
        if etiqueta == "link" and a.get("rel") in ("preconnect", "dns-prefetch"):
            return
        self.enlaces += [a[k] for k in ("href", "src") if a.get(k)]
        if etiqueta == "meta" and a.get("property") in ("og:image", "og:url"):
            self.enlaces.append(a.get("content") or "")


def leer(raiz):
    paginas = {}
    for f in sorted(raiz.rglob("*.html")):
        p = Pagina()
        p.feed(f.read_text(encoding="utf-8"))
        ruta = f.relative_to(raiz).as_posix()
        paginas["/" + (ruta[: -len("index.html")] if ruta.endswith("index.html") else ruta)] = p
    if not paginas:
        sys.exit(f"No hay páginas en {raiz}: ¿falta compilar con hugo?")
    return paginas


def destinos(paginas):
    """(página, enlace tal cual, URL completa sin ancla, ancla) de cada enlace web."""
    for ruta, p in paginas.items():
        for enlace in p.enlaces:
            url, ancla = urldefrag(urljoin(SITIO + ruta, enlace.strip()))
            if urlsplit(url).scheme in ("http", "https"):
                yield ruta, enlace, url, ancla


def internos(raiz, paginas):
    rotos, total = set(), 0
    for ruta, enlace, url, ancla in destinos(paginas):
        partes = urlsplit(url)
        if partes.netloc != urlsplit(SITIO).netloc:
            continue
        total += 1
        camino = unquote(partes.path) or "/"
        fichero = raiz / camino.lstrip("/")
        if fichero.is_dir():
            fichero, camino = fichero / "index.html", camino.rstrip("/") + "/"
        if not fichero.is_file():
            rotos.add(f"{ruta}: {enlace} no existe")
        elif ancla and camino in paginas and unquote(ancla) not in paginas[camino].anclas:
            rotos.add(f"{ruta}: {enlace} apunta a un ancla que no existe")
    print(f"{total} enlaces internos en {len(paginas)} páginas")
    return rotos


def probar(url):
    """(roto, motivo); motivo vacío si responde bien."""
    motivo = ""
    for intento in range(2):
        if intento:
            time.sleep(3)
        try:
            peticion = urllib.request.Request(url, headers={"User-Agent": AGENTE, "Accept": "text/html,*/*"})
            with urllib.request.urlopen(peticion, timeout=15):
                return False, ""
        except urllib.error.HTTPError as e:
            motivo, roto = f"HTTP {e.code}", e.code in (404, 410)
            if not roto and e.code < 500:
                break
        except urllib.error.URLError as e:
            no_existe = isinstance(e.reason, socket.gaierror) and e.reason.errno != socket.EAI_AGAIN
            motivo, roto = str(e.reason), no_existe
        except (OSError, ValueError) as e:
            motivo, roto = str(e) or type(e).__name__, False
    return roto, motivo


def externos(paginas):
    donde = {}
    for ruta, _, url, _ in destinos(paginas):
        if urlsplit(url).netloc != urlsplit(SITIO).netloc:
            donde.setdefault(url, ruta)
    with ThreadPoolExecutor(8) as hilos:
        resultados = list(zip(donde, hilos.map(probar, donde)))
    print(f"{len(donde)} enlaces externos distintos")
    for url, (roto, motivo) in resultados:
        if motivo and not roto:
            print(f"  sin confirmar: {url} ({motivo})")
    return {f"{donde[url]}: {url} ({motivo})" for url, (roto, motivo) in resultados if roto}


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("internos", "externos"):
        sys.exit(__doc__)
    raiz = Path(sys.argv[2])
    paginas = leer(raiz)
    rotos = internos(raiz, paginas) if sys.argv[1] == "internos" else externos(paginas)
    for r in sorted(rotos):
        print("ROTO ", r)
    sys.exit(f"{len(rotos)} enlaces rotos" if rotos else 0)


if __name__ == "__main__":
    main()

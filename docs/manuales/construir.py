"""Genera el Word y el PDF de cada manual a partir de su fuente en Markdown.

    python3 docs/manuales/construir.py                    # todos
    python3 docs/manuales/construir.py desarrollador bd   # solo esos (por clave)

Deja <nombre>.docx y <nombre>.pdf junto a cada fuente. Los estilos, el pie de
página y la portada salen de plantilla.docx (la del manual del administrador).
La versión y la fecha de la portada se leen del bloque inicial de cada fuente.

Necesita pandoc, LibreOffice (soffice), python-docx y Pillow.
"""

import copy
import io
import pathlib
import re
import subprocess
import sys
import tempfile
import time

import docx
from PIL import Image

DOCS = pathlib.Path(__file__).resolve().parent.parent
PLANTILLA = DOCS / "manuales" / "plantilla.docx"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"

# clave: (fuente relativa a docs/, título de la portada, público)
MANUALES = {
    "admin": ("manual-administrador/manual-de-usuario-administrador.md",
              "Manual de usuario del administrador", "Administrador de la plataforma (rol ADMIN)"),
    "coordinador": ("manuales-por-rol/manual-de-usuario-coordinador.md",
                    "Manual de usuario: Coordinación", "Coordinación del laboratorio (rol Coordinador)"),
    "administrativo": ("manuales-por-rol/manual-de-usuario-administrativo.md",
                       "Manual de usuario: Administrativo", "Personal administrativo del laboratorio (rol Administrativo)"),
    "docente": ("manuales-por-rol/manual-de-usuario-docente.md",
                "Manual de usuario: Docente", "Docentes (rol Docente)"),
    "supervisor": ("manuales-por-rol/manual-de-usuario-supervisor.md",
                   "Manual de usuario: Docente supervisor", "Docentes supervisores (rol Docente supervisor)"),
    "estudiante": ("manuales-por-rol/manual-de-usuario-estudiante.md",
                   "Manual de usuario: Estudiante", "Estudiantes (rol Estudiante)"),
    "instalacion": ("manual-instalacion-despliegue/manual-de-instalacion-y-despliegue.md",
                    "Manual técnico de instalación y despliegue", "Administrador del servidor y quien mantenga la plataforma"),
    "operacion": ("manual-operacion-soporte/manual-de-operacion-y-soporte.md",
                  "Manual de operación y soporte", "Administrador del servidor y área de sistemas"),
    "bd": ("manual-base-de-datos/manual-de-base-de-datos.md",
           "Manual técnico de la base de datos", "Ingeniero a cargo del servidor y área de Sistemas de la UFPS"),
    "desarrollador": ("manual-desarrollador/manual-del-desarrollador.md",
                      "Manual del desarrollador", "Quien mantenga y mejore el código"),
    "pendientes": ("pendientes-y-traspaso/estado-pendientes-y-traspaso.md",
                   "Estado, pendientes y traspaso del sistema", "Jefe inmediato, coordinación y División de Sistemas"),
    "acta": ("pendientes-y-traspaso/acta-de-entrega-formal.md",
             "Acta de entrega formal del software", "Ing. Arturo Zambrano Contreras, jefe inmediato"),
}

ANCHO_MAX_CM = 16.5
ALTO_MAX_CM = 20.5


def metadatos(texto: str) -> dict:
    bloque = re.match(r"\A---\n(.*?)\n---\n", texto, flags=re.S)
    datos = {}
    for linea in (bloque.group(1).splitlines() if bloque else []):
        clave, _, valor = linea.partition(":")
        datos[clave.strip()] = valor.strip().strip('"')
    return datos


def fuente_lista(ruta: pathlib.Path) -> str:
    texto = ruta.read_text(encoding="utf-8")
    texto = re.sub(r"\A---\n.*?\n---\n", "", texto, flags=re.S)
    if "<!-- incluir: diccionario.md -->" in texto:
        diccionario = (ruta.parent / "diccionario.md").read_text(encoding="utf-8")
        texto = texto.replace("<!-- incluir: diccionario.md -->", diccionario)
        texto = re.sub(r"^\*El diccionario completo.*\n", "", texto, flags=re.M)

    def figura(m: re.Match) -> str:
        imagen = ruta.parent / m.group(2)
        ancho, alto = Image.open(imagen).size
        escala = min(ANCHO_MAX_CM / ancho, ALTO_MAX_CM / alto, 2.54 / 110)  # nunca más de 110 ppp
        return f"![{m.group(1)}]({m.group(2)}){{width={ancho * escala:.1f}cm height={alto * escala:.1f}cm}}"

    return re.sub(r"!\[([^\]]*)\]\(([^)\s]+\.(?:png|jpg|jpeg))\)(\{[^}]*\})?", figura, texto)


def poner_portada(destino: pathlib.Path, titulo: str, publico: str, version: str, fecha: str, normas: str):
    plantilla = docx.Document(str(PLANTILLA))
    documento = docx.Document(str(destino))
    portada = []
    for el in plantilla.element.body:
        if el.tag.endswith("}sdt") or el.tag.endswith("}sectPr"):
            break
        portada.append(copy.deepcopy(el))
    cambios = {
        "Manual de usuario del administrador": titulo,
        "Versión del documento: 1.0": f"Versión del documento: {version}",
        "26 de noviembre de 2026": fecha,
        "Administrador de la plataforma (rol ADMIN)": publico,
        "ISO/IEC/IEEE 26514:2022, 26511 y 26512": normas,
    }
    for el in portada:
        textos = list(el.iter(W))
        completo = "".join(t.text or "" for t in textos)
        for viejo, nuevo in cambios.items():
            if viejo in completo and textos:
                completo = completo.replace(viejo, nuevo)
                # El texto de un párrafo puede venir partido en varios runs.
                etiqueta = completo.split(": ", 1)
                if len(textos) >= 2 and len(etiqueta) == 2:
                    textos[0].text, textos[1].text = etiqueta[0] + ": ", etiqueta[1]
                    for t in textos[2:]:
                        t.text = ""
                else:
                    textos[0].text = completo
                    for t in textos[1:]:
                        t.text = ""
    cuerpo = documento.element.body
    for posicion, el in enumerate(portada):
        cuerpo.insert(posicion, el)
    # El logo apunta a una relación de la plantilla: se vuelve a poner con una de este documento.
    logo = plantilla.inline_shapes[0]
    blob = plantilla.part.related_parts[logo._inline.graphic.graphicData.pic.blipFill.blip.embed].blob
    parrafo = documento.paragraphs[0]
    for run in list(parrafo.runs):
        run._r.getparent().remove(run._r)
    parrafo.add_run().add_picture(io.BytesIO(blob), width=logo.width)
    for parte in documento.part.package.parts:
        nombre = str(parte.partname)
        if "footer" in nombre or "header" in nombre:
            for t in parte._element.iter(W):
                if t.text and "Manual de usuario del administrador" in t.text:
                    t.text = t.text.replace("Manual de usuario del administrador", titulo)
                if t.text and "v1.0" in t.text:
                    t.text = t.text.replace("v1.0", f"v{version}")
    documento.core_properties.title = titulo
    documento.core_properties.author = "Kevin David Zorro Hernández"
    documento.save(str(destino))


MACRO = """
import sys, uno
from com.sun.star.beans import PropertyValue
def p(n, v):
    x = PropertyValue(); x.Name = n; x.Value = v; return x
local = uno.getComponentContext()
resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
ctx = resolver.resolve("uno:socket,host=127.0.0.1,port=2002;urp;StarOffice.ComponentContext")
desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
for ruta in sys.argv[1:]:
    url = uno.systemPathToFileUrl(ruta)
    doc = desktop.loadComponentFromURL(url, "_blank", 0, (p("Hidden", True),))
    indices = doc.getDocumentIndexes()
    for i in range(indices.getCount()):
        indices.getByIndex(i).update()
    doc.refresh()
    doc.storeToURL(url, (p("FilterName", "MS Word 2007 XML"),))
    doc.storeToURL(uno.systemPathToFileUrl(ruta[:-5] + ".pdf"), (p("FilterName", "writer_pdf_Export"),))
    print(ruta[:-5] + ".pdf", doc.getCurrentController().PageCount, "páginas")
    doc.close(True)
"""


def indices_y_pdf(rutas: list[pathlib.Path]):
    """LibreOffice actualiza el índice de cada Word, lo guarda y exporta el PDF."""
    with tempfile.TemporaryDirectory() as tmp:
        script = pathlib.Path(tmp) / "actualizar_indices.py"  # no puede llamarse uno.py
        script.write_text(MACRO)
        oficina = subprocess.Popen(["soffice", "--headless", "--invisible", "--norestore",
                                    "--accept=socket,host=127.0.0.1,port=2002;urp;"])
        try:
            for _ in range(60):
                hecho = subprocess.run(["python3", str(script), *map(str, rutas)], stderr=subprocess.DEVNULL if _ < 59 else None)
                if hecho.returncode == 0:
                    return
                time.sleep(1)
            raise SystemExit("LibreOffice no respondió")
        finally:
            oficina.terminate()
            oficina.wait()


def construir(clave: str) -> pathlib.Path:
    relativa, titulo, publico = MANUALES[clave]
    fuente = DOCS / relativa
    datos = metadatos(fuente.read_text(encoding="utf-8"))
    salida = fuente.with_suffix(".docx")
    with tempfile.NamedTemporaryFile("w", suffix=".md", dir=fuente.parent, delete=False, encoding="utf-8") as tmp:
        tmp.write(fuente_lista(fuente))
    try:
        subprocess.run(["pandoc", tmp.name, "--from", "markdown", "--toc", "--toc-depth=2",
                        "--metadata", "toc-title=Contenido", "--metadata", "lang=es-CO",
                        f"--reference-doc={PLANTILLA}", f"--resource-path={fuente.parent}",
                        "-o", str(salida)], check=True, cwd=fuente.parent)
    finally:
        pathlib.Path(tmp.name).unlink()
    normas = re.search(r"^\| Normas de referencia \| (.+?) \|$", fuente.read_text(encoding="utf-8"), flags=re.M)
    normas = re.sub(r"\s*\([^)]*\)", "", normas.group(1)) if normas else "ISO/IEC/IEEE 26514:2022, 26511 y 26512"
    poner_portada(salida, titulo, publico, datos.get("version", "1.0"), datos.get("fecha", ""), normas)
    return salida


def main():
    claves = sys.argv[1:] or list(MANUALES)
    desconocidas = [c for c in claves if c not in MANUALES]
    if desconocidas:
        raise SystemExit(f"No conozco {desconocidas}. Claves: {', '.join(MANUALES)}")
    indices_y_pdf([construir(c) for c in claves])


if __name__ == "__main__":
    main()

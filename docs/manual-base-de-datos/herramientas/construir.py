"""Arma el Word y el PDF del manual a partir de la fuente Markdown.

    python3 docs/manual-base-de-datos/herramientas/generar.py      # diagramas y diccionario
    python3 docs/manual-base-de-datos/herramientas/construir.py <plantilla.docx> <carpeta de salida>

<plantilla.docx> es el Word del manual del administrador: de él se toman los
estilos (Calibri, títulos en rojo #A50C1B) y la portada. Necesita pandoc,
python-docx, Pillow y LibreOffice (soffice).
"""

import copy
import pathlib
import re
import subprocess
import sys
import tempfile

import docx
from PIL import Image

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent
NOMBRE = "manual-de-base-de-datos"

# Caja máxima de una figura en la página carta con los márgenes de la plantilla.
ANCHO_MAX_CM = 16.5
ALTO_MAX_CM = 21.0

PORTADA = {
    "Manual de usuario del administrador": "Manual técnico de la base de datos",
    "26 de noviembre de 2026": "30 de noviembre de 2026",
    "Administrador de la plataforma (rol ADMIN)": "Ingeniero a cargo del servidor y área de Sistemas de la UFPS",
}


def tamano_figura(ruta: pathlib.Path) -> str:
    ancho, alto = Image.open(ruta).size
    escala = min(ANCHO_MAX_CM / ancho, ALTO_MAX_CM / alto)
    return f"{{width={ancho * escala:.1f}cm height={alto * escala:.1f}cm}}"


def fuente_completa() -> str:
    texto = (RAIZ / f"{NOMBRE}.md").read_text(encoding="utf-8")
    texto = re.sub(r"\A---\n.*?\n---\n", "", texto, flags=re.S)  # la portada la pone la plantilla
    diccionario = (RAIZ / "diccionario.md").read_text(encoding="utf-8")
    texto = texto.replace("<!-- incluir: diccionario.md -->", diccionario)
    texto = re.sub(r"^\*El diccionario completo.*\n", "", texto, flags=re.M)
    return re.sub(r"!\[([^\]]*)\]\((img/[^)]+)\)",
                  lambda m: f"![{m.group(1)}]({m.group(2)}){tamano_figura(RAIZ / m.group(2))}", texto)


def poner_portada(destino: pathlib.Path, plantilla: pathlib.Path):
    origen = docx.Document(str(plantilla))
    documento = docx.Document(str(destino))
    cuerpo = documento.element.body
    elementos = list(origen.element.body)
    # La portada son los párrafos antes del índice (el primer sdt).
    portada = []
    for el in elementos:
        if el.tag.endswith("}sdt"):
            break
        portada.append(copy.deepcopy(el))
    for el in portada:
        for t in el.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"):
            for viejo, nuevo in PORTADA.items():
                if t.text and viejo in t.text:
                    t.text = t.text.replace(viejo, nuevo)
    for posicion, el in enumerate(portada):
        cuerpo.insert(posicion, el)
    for seccion in documento.sections:
        for parte in (seccion.footer, seccion.header, seccion.first_page_footer, seccion.first_page_header):
            for t in parte._element.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"):
                if t.text and "Manual de usuario del administrador" in t.text:
                    t.text = t.text.replace("Manual de usuario del administrador", "Manual técnico de la base de datos")
    documento.save(str(destino))


def a_pdf_con_indice(docx_ruta: pathlib.Path, salida: pathlib.Path):
    """LibreOffice actualiza el índice, guarda el Word y exporta el PDF."""
    macro = f"""
import uno
from com.sun.star.beans import PropertyValue
def p(n, v):
    x = PropertyValue(); x.Name = n; x.Value = v; return x
local = uno.getComponentContext()
resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
ctx = resolver.resolve("uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext")
desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
doc = desktop.loadComponentFromURL("{docx_ruta.as_uri()}", "_blank", 0, (p("Hidden", True),))
indices = doc.getDocumentIndexes()
for i in range(indices.getCount()):
    indices.getByIndex(i).update()
doc.storeToURL("{docx_ruta.as_uri()}", (p("FilterName", "MS Word 2007 XML"),))
doc.storeToURL("{(salida / (NOMBRE + '.pdf')).as_uri()}", (p("FilterName", "writer_pdf_Export"),))
doc.close(True)
"""
    with tempfile.TemporaryDirectory() as tmp:
        script = pathlib.Path(tmp) / "macro.py"
        script.write_text(macro)
        oficina = subprocess.Popen(["soffice", "--headless", "--invisible", "--norestore",
                                    "--accept=socket,host=localhost,port=2002;urp;"])
        try:
            for _ in range(30):
                if subprocess.run(["python3", str(script)], capture_output=True).returncode == 0:
                    break
                subprocess.run(["sleep", "1"])
            else:
                raise SystemExit("LibreOffice no respondió")
        finally:
            oficina.terminate()
            oficina.wait()


def main():
    plantilla = pathlib.Path(sys.argv[1]).resolve()
    salida = pathlib.Path(sys.argv[2]).resolve()
    salida.mkdir(parents=True, exist_ok=True)
    docx_ruta = salida / f"{NOMBRE}.docx"
    with tempfile.NamedTemporaryFile("w", suffix=".md", dir=RAIZ, delete=False, encoding="utf-8") as tmp:
        tmp.write(fuente_completa())
    try:
        subprocess.run(["pandoc", tmp.name, "--from", "markdown", "--toc", "--toc-depth=2",
                        "--metadata", "toc-title=Contenido", "--metadata", "lang=es-CO",
                        f"--reference-doc={plantilla}", f"--resource-path={RAIZ}",
                        "-o", str(docx_ruta)], check=True, cwd=RAIZ)
    finally:
        pathlib.Path(tmp.name).unlink()
    poner_portada(docx_ruta, plantilla)
    a_pdf_con_indice(docx_ruta, salida)
    print(f"Listo: {docx_ruta} y {NOMBRE}.pdf")


if __name__ == "__main__":
    main()

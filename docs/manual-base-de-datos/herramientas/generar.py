"""Genera los diagramas entidad-relación (img/*.png) y el diccionario de
datos (diccionario.md) a partir de esquema.py.

    python3 docs/manual-base-de-datos/herramientas/generar.py

Necesita Graphviz (el programa dot): sudo apt install graphviz.
"""

import html
import pathlib
import subprocess

from esquema import MODULOS, PK, TABLAS

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent
IMG = RAIZ / "img"

ROJO = "#A50C1B"
GRIS = "#8a8a8a"

# Relaciones uno a uno: la llave foránea es única.
UNO_A_UNO = {("preparaciones", "solicitud_id"), ("evaluaciones", "solicitud_id")}


def modulo_de(tabla: str) -> str:
    for modulo, nombre, *_ in TABLAS:
        if nombre == tabla:
            return modulo
    return ""


def llaves(columnas):
    """[(columna, tabla destino, regla, admite nulo)]"""
    salida = []
    for nombre, _tipo, nulo, ref, _desc in columnas:
        if ref and ref != PK:
            destino, regla = ref.split("/")
            salida.append((nombre, destino, regla, nulo))
    return salida


def nodo(nombre, columnas, detallado=True):
    filas = [f'<TR><TD BGCOLOR="{ROJO}" ALIGN="CENTER"><FONT COLOR="white"><B>{html.escape(nombre)}</B></FONT></TD></TR>']
    if detallado:
        for col, tipo, nulo, ref, _ in columnas:
            marca = "PK " if ref == PK else ("FK " if ref else "")
            texto = f"{marca}{col}  <FONT COLOR=\"{GRIS}\">{html.escape(tipo)}{'' if nulo else ' NN'}</FONT>"
            if ref == PK:
                texto = f"<B>{texto}</B>"
            filas.append(f'<TR><TD ALIGN="LEFT">{texto}</TD></TR>')
    tabla = f'<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="3">{"".join(filas)}</TABLE>'
    return f'  "{nombre}" [shape=plain label=<{tabla}>];'


def fantasma(nombre):
    return f'  "{nombre}" [shape=box style="rounded,dashed" color="{GRIS}" fontcolor="{GRIS}" label="{nombre}\\n({MODULOS[modulo_de(nombre)].lower()})"];'


def arista(origen, col, destino, nulo):
    cola = "teeodot" if (origen, col) in UNO_A_UNO else "crow"
    cabeza = "teeodot" if nulo else "teetee"
    return f'  "{origen}" -> "{destino}" [dir=both arrowtail={cola} arrowhead={cabeza} label=" {col} " fontsize=8 fontcolor="{GRIS}"];'


def dot_a_png(fuente: str, destino: pathlib.Path):
    subprocess.run(["dot", "-Tpng", "-Gdpi=150", "-o", str(destino)], input=fuente.encode(), check=True)


def diagrama_modulo(modulo: str):
    propias = [t for t in TABLAS if t[0] == modulo]
    nombres = {t[1] for t in propias}
    lineas = ["digraph G {", '  graph [rankdir=LR fontname="Helvetica" nodesep=0.4 ranksep=0.9 splines=true];',
              '  node [fontname="Helvetica" fontsize=10];', '  edge [fontname="Helvetica" color="#555555"];']
    externas = set()
    for _m, nombre, _d, columnas, _r in propias:
        lineas.append(nodo(nombre, columnas))
        for col, destino, _regla, nulo in llaves(columnas):
            if destino not in nombres:
                externas.add(destino)
            lineas.append(arista(nombre, col, destino, nulo))
    for nombre in sorted(externas):
        lineas.append(fantasma(nombre))
    lineas.append("}")
    dot_a_png("\n".join(lineas), IMG / f"er-{modulo}.png")


def diagrama_general():
    lineas = ["digraph G {", '  graph [rankdir=LR fontname="Helvetica" nodesep=0.25 ranksep=1.1 compound=true];',
              '  node [fontname="Helvetica" fontsize=10 shape=box style="rounded,filled" fillcolor="#fbeaec" color="#A50C1B"];',
              '  edge [color="#999999" arrowsize=0.6];']
    for modulo, titulo in MODULOS.items():
        if modulo == "sistema":
            continue
        lineas.append(f'  subgraph "cluster_{modulo}" {{ label="{titulo}"; fontsize=12; color="#cccccc"; style=rounded;')
        for m, nombre, *_ in TABLAS:
            if m == modulo and nombre not in ("permissions", "model_has_permissions", "role_has_permissions"):
                lineas.append(f'    "{nombre}";')
        lineas.append("  }")
    vistas = set()
    for m, nombre, _d, columnas, _r in TABLAS:
        for _col, destino, _regla, _nulo in llaves(columnas):
            # A users apunta casi todo: se dibuja solo desde su módulo y desde solicitudes.
            if destino == "users" and m not in ("usuarios",) and nombre not in ("solicitudes", "evaluaciones", "formatos_confidencialidad", "bitacora"):
                continue
            if "permission" in nombre or "permission" in destino or (nombre, destino) in vistas or nombre == destino:
                continue
            vistas.add((nombre, destino))
            lineas.append(f'  "{nombre}" -> "{destino}";')
    lineas.append("}")
    dot_a_png("\n".join(lineas), IMG / "er-general.png")


def diccionario() -> str:
    partes = []
    numero = 0
    for modulo, titulo in MODULOS.items():
        numero += 1
        partes.append(f"## 5.{numero} {titulo}\n")
        if modulo != "sistema":
            partes.append(f"![Diagrama entidad-relación: {titulo.lower()}](img/er-{modulo}.png)\n")
        for m, nombre, descripcion, columnas, restricciones in TABLAS:
            if m != modulo:
                continue
            partes.append(f"### `{nombre}`\n\n{descripcion}\n")
            partes.append("| Columna | Tipo | Nulo | Llave | Descripción |\n|--------------------|----------------|-------|-----------------|----------------------------------------|")
            for col, tipo, nulo, ref, desc in columnas:
                if ref == PK:
                    llave = "PK"
                elif ref:
                    destino, regla = ref.split("/")
                    llave = f"FK → {destino} ({regla})"
                else:
                    llave = ""
                partes.append(f"| `{col}` | {tipo} | {'sí' if nulo else 'no'} | {llave} | {desc} |")
            partes.append("")
            if restricciones:
                partes.append("Restricciones e índices: " + "; ".join(f"`{r}`" for r in restricciones) + ".\n")
    return "\n".join(partes)


if __name__ == "__main__":
    IMG.mkdir(exist_ok=True)
    for modulo in MODULOS:
        if modulo != "sistema":
            diagrama_modulo(modulo)
    diagrama_general()
    (RAIZ / "diccionario.md").write_text(diccionario(), encoding="utf-8")
    print("Listo: img/er-*.png y diccionario.md")

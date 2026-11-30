"""Genera el .docx (con portada e índice) y el .pdf de cada manual por rol.

Uso: python3 generar.py <carpeta-fuente> <carpeta-salida> [plantilla.docx]

La plantilla es el Word del manual del administrador: de ella salen los estilos,
el pie de página y la portada con el logo.
"""
import copy
import io
import re
import subprocess
import sys
from pathlib import Path

import docx
from docx.enum.text import WD_BREAK
from docx.shared import Emu, Inches

FUENTE = Path(sys.argv[1])
SALIDA = Path(sys.argv[2])
PLANTILLA = Path(sys.argv[3] if len(sys.argv) > 3 else '/mnt/project-files/manual-admin/manual-de-usuario-administrador.docx')
ROLES = {
    'coordinador': ('Manual de usuario: Coordinación', 'Coordinación del laboratorio (rol Coordinador)'),
    'administrativo': ('Manual de usuario: Administrativo', 'Personal administrativo del laboratorio (rol Administrativo)'),
    'docente': ('Manual de usuario: Docente', 'Docentes (rol Docente)'),
    'supervisor': ('Manual de usuario: Docente supervisor', 'Docentes supervisores (rol Docente supervisor)'),
    'estudiante': ('Manual de usuario: Estudiante', 'Estudiantes (rol Estudiante)'),
}
FECHA = '30 de noviembre de 2026'
ALTO_MAXIMO = Inches(8.2)

plantilla = docx.Document(PLANTILLA)
portada = list(plantilla.element.body)[:13]
logo = plantilla.inline_shapes[0]
logo_rid = logo._inline.graphic.graphicData.pic.blipFill.blip.embed
logo_blob = plantilla.part.related_parts[logo_rid].blob
logo_ancho = logo.width
SALIDA.mkdir(parents=True, exist_ok=True)

for rol, (titulo, publico) in ROLES.items():
    md = (FUENTE / f'manual-de-usuario-{rol}.md').read_text()
    md = re.sub(r'\A---\n.*?\n---\n', '', md, flags=re.S)
    temporal = SALIDA / f'_{rol}.md'
    temporal.write_text(md)
    docx_salida = SALIDA / f'manual-de-usuario-{rol}.docx'
    subprocess.run([
        'pandoc', str(temporal), '-f', 'markdown', '--toc', '--toc-depth=2',
        '--reference-doc', str(PLANTILLA), '--resource-path', str(FUENTE),
        '-M', 'toc-title=Contenido', '-o', str(docx_salida),
    ], check=True)
    temporal.unlink()

    d = docx.Document(docx_salida)
    cuerpo = d.element.body
    for i, el in enumerate(portada):
        nuevo = copy.deepcopy(el)
        cuerpo.insert(i, nuevo)
    parrafos = d.paragraphs
    # 0: logo. Se vuelve a poner con un rId de este documento.
    p0 = parrafos[0]
    for r in list(p0.runs):
        r._r.getparent().remove(r._r)
    p0.add_run().add_picture(io.BytesIO(logo_blob), width=logo_ancho)
    textos = {3: titulo, 6: f'Fecha: {FECHA}', 7: f'Público: {publico}'}
    for idx, texto in textos.items():
        p = parrafos[idx]
        if idx == 3:
            p.runs[0].text = texto
            for r in p.runs[1:]:
                r.text = ''
        else:
            etiqueta, valor = texto.split(': ', 1)
            p.runs[0].text = etiqueta + ': '
            p.runs[1].text = valor
            for r in p.runs[2:]:
                r.text = ''
    parrafos[12].add_run().add_break(WD_BREAK.PAGE)

    for forma in d.inline_shapes:
        if forma.height > ALTO_MAXIMO:
            factor = ALTO_MAXIMO / forma.height
            forma.width = Emu(int(forma.width * factor))
            forma.height = Emu(int(ALTO_MAXIMO))
    for parte in d.part.package.parts:
        if 'footer' in str(parte.partname) or 'header' in str(parte.partname):
            for t in parte._element.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'):
                if 'Manual de usuario del administrador' in (t.text or ''):
                    t.text = t.text.replace('Manual de usuario del administrador', titulo)
    d.core_properties.title = titulo
    d.core_properties.author = 'Kevin David Zorro Hernández'
    d.save(docx_salida)
    print('docx', docx_salida)

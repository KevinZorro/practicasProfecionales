# Manual técnico de la base de datos

- `manual-de-base-de-datos.md`: la fuente. Se edita aquí.
- `diccionario.md` e `img/er-*.png`: el diccionario de datos y los diagramas entidad-relación. **No se editan a mano**: salen de `herramientas/esquema.py`.
- `manual-de-base-de-datos.pdf`: la versión para entregar.

Sigue la estructura de ISO/IEC/IEEE 26514, como el manual del administrador.

## Cuando cambia el esquema

Una migración nueva que agrega o cambia una tabla obliga a tocar `herramientas/esquema.py` y a regenerar:

```bash
python3 docs/manual-base-de-datos/herramientas/generar.py   # necesita Graphviz (dot)
```

Después se sube la versión del manual y se anota en «Control de versiones».

## Word y PDF

```bash
python3 docs/manual-base-de-datos/herramientas/construir.py \
  <Word del manual del administrador> <carpeta de salida>
```

Toma del Word del manual del administrador los estilos y la portada, arma el documento con pandoc, actualiza el índice y exporta el PDF con LibreOffice. Necesita pandoc, LibreOffice, `python-docx` y Pillow.

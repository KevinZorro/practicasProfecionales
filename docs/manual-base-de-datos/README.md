# Manual técnico de la base de datos

- `manual-de-base-de-datos.md`: la fuente. Se edita aquí.
- `diccionario.md` e `img/er-*.png`: el diccionario de datos y los diagramas entidad-relación. **No se editan a mano**: salen de `herramientas/esquema.py`.
- `.docx` y `.pdf`: generados a partir de la fuente con `python3 docs/manuales/construir.py bd` (ver `docs/manuales/README.md`).

Sigue la estructura de ISO/IEC/IEEE 26514, como el manual del administrador.

## Cuando cambia el esquema

Una migración nueva que agrega o cambia una tabla obliga a tocar `herramientas/esquema.py` y a regenerar:

```bash
python3 docs/manual-base-de-datos/herramientas/generar.py   # necesita Graphviz (dot)
```

Después se sube la versión del manual y se anota en «Control de versiones».

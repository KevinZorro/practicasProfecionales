# Manuales de la plataforma

Cada manual vive en su carpeta de `docs/` en tres formatos: la fuente en Markdown (`.md`, la que se edita) y el Word (`.docx`) y el PDF generados a partir de ella. Nunca se edita el Word a mano: el siguiente `construir.py` lo sobrescribe.

| Manual | Para quién | Carpeta |
|---|---|---|
| Manual de usuario del administrador | ADMIN de la plataforma | `docs/manual-administrador/` |
| Manuales de usuario por rol | Coordinación, administrativo, docente, supervisor, estudiante | `docs/manuales-por-rol/` |
| Manual técnico de instalación y despliegue | Administrador del servidor | `docs/manual-instalacion-despliegue/` |
| Manual de operación y soporte | Administrador del servidor, área de sistemas | `docs/manual-operacion-soporte/` |
| Manual técnico de la base de datos | Administrador del servidor, desarrolladores | `docs/manual-base-de-datos/` |
| Manual del desarrollador | Quien mantenga y mejore el código | `docs/manual-desarrollador/` |
| Estado, pendientes y traspaso; acta de entrega formal | Jefe inmediato, Sistemas | `docs/pendientes-y-traspaso/` |

Cada tema está en un solo manual y los demás remiten a él: la restauración de copias y el paso a `https` en el de operación; las variables del `.env` y volver a una versión anterior en el de instalación; cómo programar un cambio en el del desarrollador.

## Regenerar el Word y el PDF

```bash
python3 docs/manuales/construir.py                       # todos
python3 docs/manuales/construir.py desarrollador bd      # solo esos
```

Necesita `pandoc`, LibreOffice, `python-docx` y Pillow. Los estilos, el pie de página y la portada salen de `plantilla.docx`; la versión y la fecha de la portada, del bloque inicial de cada fuente. Las claves de cada manual están al principio de `construir.py`.

Al cambiar un manual: actualice la sección, suba `version` y `fecha` en su bloque inicial, anote el cambio en «Control de versiones» y regenere.

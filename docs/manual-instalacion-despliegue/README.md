# Manual técnico de instalación y despliegue

- `manual-de-instalacion-y-despliegue.md`: la fuente. Se edita aquí.
- `manual-de-instalacion-y-despliegue.pdf`: la versión para entregar, generada a partir de la fuente.

Explica cómo instalar la plataforma sin Docker con `nativo.sh`, el `.env`, cómo actualizar desde GitHub, las migraciones, cómo volver a una versión anterior y cómo verificar. Es para el administrador del servidor; `docs/despliegue-nativo.md` es el resumen para desarrolladores. Sigue la estructura de ISO/IEC/IEEE 26514, como el manual del administrador.

Cuando cambie `nativo.sh`, `.env.nativo.example` o la configuración del servidor, actualiza la sección, sube la versión y anota el cambio en «Control de versiones».

Para regenerar el Word con los estilos del manual del administrador (sin el bloque de metadatos del inicio):

```bash
cd docs/manual-instalacion-despliegue
awk 'BEGIN{n=0} /^---$/ && n<2 {n++; next} n>=2' manual-de-instalacion-y-despliegue.md > /tmp/cuerpo.md
pandoc /tmp/cuerpo.md --toc --toc-depth=2 -M toc-title=Contenido \
  --reference-doc=<Word del manual del administrador> -o manual.docx
```

El Word del manual del administrador se entregó aparte (no está en el repositorio); sin él, omite `--reference-doc` y saldrá con los estilos por defecto. Luego se abre en Word o LibreOffice, se actualiza el índice y se exporta a PDF.

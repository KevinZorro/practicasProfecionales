# Manual técnico de instalación y despliegue

- `manual-de-instalacion-y-despliegue.md`: la fuente. Se edita aquí.
- `.docx` y `.pdf`: generados a partir de la fuente. El Word y el PDF se generan con `python3 docs/manuales/construir.py` (ver `docs/manuales/README.md`); no se editan a mano.

Instalar sin Docker con `nativo.sh`, el `.env`, actualizar, migraciones, volver a una versión anterior y verificar. Es para el administrador del servidor; `docs/despliegue-nativo.md` es el resumen para desarrolladores. Cuando cambie `nativo.sh`, `.env.nativo.example` o la configuración del servidor, actualice la sección, suba la versión y anote el cambio en «Control de versiones».

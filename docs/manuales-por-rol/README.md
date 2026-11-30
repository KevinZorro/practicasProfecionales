# Manuales de usuario por rol

Un manual por cada rol distinto del ADMIN (el del ADMIN está en `docs/manual-administrador/`). Siguen la estructura de ISO/IEC/IEEE 26514, igual que el del administrador.

| Archivo | Rol en la plataforma |
|---|---|
| `manual-de-usuario-coordinador.md` | Coordinador (incluye lo que hereda del administrativo) |
| `manual-de-usuario-administrativo.md` | Administrativo |
| `manual-de-usuario-docente.md` | Docente |
| `manual-de-usuario-supervisor.md` | Docente supervisor |
| `manual-de-usuario-estudiante.md` | Estudiante |

- Los `.md` son la fuente: se editan aquí. Los `.pdf` son la versión para entregar, generada a partir de ellos.
- `img/`: capturas de la aplicación tomadas el 30/11/2026 con los datos del `DatosPruebaSeeder` (nombres inventados), a 1440 px de ancho (las de celular, 390 px).
- `herramientas/`: lo que se usó para generar las capturas y los documentos.

Cuando cambie una pantalla o una regla que un manual explica, actualice la sección, suba la versión y anote el cambio en «Control de versiones».

## Regenerar el Word y el PDF

Con pandoc, python-docx y LibreOffice instalados:

```bash
python3 herramientas/generar.py docs/manuales-por-rol /tmp/manuales ruta/al/manual-de-usuario-administrador.docx
python3 herramientas/indice_uno.py /tmp/manuales/*.docx   # actualiza el índice y exporta el PDF
```

`generar.py` convierte cada `.md` con pandoc usando el Word del manual del administrador como plantilla (estilos, pie de página y portada con el logo). `indice_uno.py` abre cada Word en LibreOffice, actualiza el índice, lo guarda y exporta el PDF.

## Volver a tomar las capturas

1. Base de desarrollo con `php artisan migrate:fresh --seed` y la aplicación en `http://127.0.0.1:8000` (`APP_ENV=local`, que habilita `/desarrollo/acceso`).
2. Para la captura de una evaluación en borrador, la solicitud 3 del seeder se pasa a tipo evaluación y se asocia un tipo de evaluación a su materia:
   `php artisan tinker --execute='$s=App\Models\Solicitud::find(3); $s->tipo=App\Enums\TipoSesion::Evaluacion; $s->save(); App\Models\TipoEvaluacion::find(5)->materias()->syncWithoutDetaching([$s->materia_id]);'`
3. `node herramientas/capturas.js docs/manuales-por-rol/img` (con Playwright instalado).

Nunca contra una base con datos reales: el script registra una evaluación.

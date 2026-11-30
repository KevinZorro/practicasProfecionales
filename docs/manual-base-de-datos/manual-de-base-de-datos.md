---
title: "Manual técnico de la base de datos"
subtitle: "Plataforma del Laboratorio de Simulación Clínica"
organizacion: "Facultad de Ciencias de la Salud · Universidad Francisco de Paula Santander"
version: "1.0"
fecha: "30 de noviembre de 2026"
lang: es-CO
---

# Información del documento

## Identificación

| Campo | Valor |
|---|---|
| Título | Manual técnico de la base de datos |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.0 |
| Versión del esquema descrita | 75 migraciones; la última es `2026_11_24_110000_vuelve_opcional_el_codigo_de_sala` |
| Público | Ingeniero a cargo del servidor y de la base de datos; área de Sistemas de la UFPS |
| Autor | Kevin David Zorro Hernández, practicante de Ingeniería de Sistemas |
| Revisión | Ing. Arturo Zambrano Contreras, jefe inmediato |
| Normas de referencia | ISO/IEC/IEEE 26514:2022 (diseño y desarrollo de información para usuarios), ISO/IEC/IEEE 26511 y 26512 |

## Control de versiones

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 1.0 | 30/11/2026 | Kevin David Zorro Hernández | Primera versión, escrita a partir de las migraciones y el código de la plataforma. |

## Cómo mantener este manual al día

La fuente de este manual es `docs/manual-base-de-datos/manual-de-base-de-datos.md` en el repositorio. El diccionario de datos (capítulo 5) y los diagramas no se escriben a mano: salen de `docs/manual-base-de-datos/herramientas/esquema.py` con el programa `generar.py` de la misma carpeta. Cuando una migración nueva agregue o cambie una tabla, actualice `esquema.py`, vuelva a generar, suba la versión del documento y anote el cambio en la tabla de control de versiones. El `README.md` de la carpeta explica cómo generar el Word y el PDF.

# 1. Introducción

## 1.1 Propósito

Este manual describe la base de datos de la plataforma del Laboratorio de Simulación Clínica y explica cómo operarla sin depender de quien la desarrolló: dónde está, cómo conectarse, qué guarda cada tabla, cómo se cambia su estructura, cómo se respalda y se restaura, cómo se borran los datos de demostración antes de cargar los reales y cómo se conectará con los datos institucionales de la universidad.

## 1.2 Alcance

El manual cubre:

- La arquitectura de la base y su relación con el servidor de la aplicación.
- La conexión desde el servidor y desde un equipo de trabajo.
- El modelo de datos: diagramas entidad-relación por módulo y diccionario de las 62 tablas.
- Los valores permitidos de los estados y las reglas que la base hace cumplir por sí sola.
- Las migraciones: cómo se aplican, cómo se crea una nueva y cómo se revierte.
- Las copias de seguridad y la restauración.
- La limpieza de los datos de demostración y el paso a datos reales.
- La integración con la base institucional, que está pendiente con el área de Sistemas.
- El mantenimiento rutinario y la solución de problemas.

No cubre la instalación del servidor de la aplicación (PHP, Nginx, `nativo.sh`), que está en `docs/despliegue-nativo.md`, ni el uso de las pantallas, que está en el manual de usuario del administrador.

## 1.3 Público objetivo

El manual está escrito para el ingeniero que administra el servidor y para el personal de Sistemas de la UFPS. Se asume que sabe SQL, que ha usado PostgreSQL o un motor parecido y que puede entrar por SSH a un servidor Linux. **No** se asume que conozca Laravel: cuando hace falta un comando de Laravel, se da completo.

## 1.4 Cómo está organizado

| Capítulo | Contenido |
|---|---|
| 2. Convenciones | Cómo leer los comandos, avisos y tablas. |
| 3. Visión general | Dónde está la base, qué guarda y qué no, y sus reglas de diseño. |
| 4. Conexión | Datos de conexión, `psql`, túnel SSH y clientes gráficos. |
| 5. Modelo de datos | Diagramas entidad-relación y diccionario de datos por módulo. |
| 6. Estados y valores permitidos | Qué significa cada valor de las columnas de estado y tipo. |
| 7. Reglas que protege la base | Restricciones y qué no se debe editar a mano. |
| 8. Migraciones | Aplicar, crear y revertir cambios de estructura. |
| 9. Copias de seguridad y restauración | Cómo se hacen, dónde quedan y cómo se restauran. |
| 10. Datos de demostración y paso a datos reales | Qué crea la demostración y cómo se limpia. |
| 11. Integración con datos institucionales | Estado actual y propuesta con `postgres_fdw`. |
| 12. Mantenimiento y solución de problemas | Tareas rutinarias y errores frecuentes. |
| 13. Seguridad y datos personales | Cifrado, Ley 1581 y manejo de las copias. |
| 14. Glosario | Términos del laboratorio y de la base. |
| 15. Soporte | A quién acudir. |
| Anexo A | Consultas SQL útiles. |

# 2. Convenciones del manual

| Convención | Significado |
|---|---|
| `texto monoespaciado` | Algo que se escribe tal cual: un comando, una tabla, una columna o un valor. |
| `<entre ángulos>` | Un valor que usted reemplaza, por ejemplo `<contraseña>`. Nunca se escriben los ángulos. |
| *Nota* | Información útil que no cambia el resultado. |
| *Importante* | Algo que, si se ignora, produce un error o una pérdida de datos. |
| Pasos numerados | Se hacen en orden. |

Los comandos que empiezan por `php artisan` o `./nativo.sh` se corren en el servidor de la aplicación, dentro de la carpeta `/var/www/laboratorio`, con el usuario `deploy_dev`. Los comandos SQL se corren en `psql` o en un cliente gráfico conectado a la base.

**Este manual no contiene contraseñas.** Donde haga falta una, se indica dónde está guardada.

# 3. Visión general

## 3.1 Dónde está la base

| Elemento | Valor |
|---|---|
| Motor | PostgreSQL (el desarrollo y la CI usan la versión 16; para saber la del servidor: `SELECT version();`) |
| Servidor de la base | `172.18.222.232`, puerto `5432` |
| Base | `laboratorio` |
| Usuario | `testlab` (en el sandbox es dueño de las tablas y usuario de la aplicación a la vez) |
| Esquema | `public` |
| Servidor de la aplicación | `labSCPreApp` (`172.18.223.17`), Debian 13, usuario `deploy_dev`, aplicación en `/var/www/laboratorio` |
| Contraseña | Solo en el archivo `/var/www/laboratorio/.env` del servidor de la aplicación (`DB_PASSWORD`). Nunca en el repositorio. |

La aplicación y la base están en máquinas distintas. La aplicación se conecta por la red al puerto 5432 de la base; por eso `pg_hba.conf` de `172.18.222.232` tiene que admitir la IP del servidor de la aplicación.

```
Navegador
   │ http
   ▼
labSCPreApp (172.18.223.17)
   Nginx → PHP 8.3-FPM (Laravel)
   cron: cola de correos, tareas, copia diaria
   storage/app/public    (fotos y videos)
   storage/app/private   (formatos firmados)
   │ PostgreSQL, puerto 5432
   ▼
172.18.222.232
   base "laboratorio"
```

## 3.2 Qué guarda la base y qué no

La base guarda **todos los datos** de la plataforma: cuentas, roles, solicitudes, preparaciones, evaluaciones, inventario, formatos de confidencialidad (sus datos, no el PDF), bitácora y contenido de la portada. También guarda las sesiones abiertas, la caché y la cola de correos, porque la aplicación está configurada así (`SESSION_DRIVER`, `CACHE_STORE` y `QUEUE_CONNECTION` en `database`).

La base **no** guarda archivos. Las fotos y videos de la portada están en `storage/app/public` y los formatos de confidencialidad firmados en `storage/app/private`, ambos en el servidor de la aplicación. Las columnas como `imagen`, `video` o `archivo_firmado_path` guardan solo la ruta relativa del archivo. Una copia de seguridad completa necesita la base **y** esas dos carpetas (capítulo 9).

## 3.3 Reglas de diseño que conviene conocer

- **Los nombres están en español** (`solicitudes`, `casos_clinicos`, `nivel_fidelidad`), salvo las tablas que trae Laravel o sus paquetes (`users`, `roles`, `sessions`, `jobs`, `migrations`…). Las tablas van en plural y las tablas intermedias en singular, con los dos nombres en orden alfabético (`caso_clinico_materia`).
- **Nada importante se borra.** Los usuarios se desactivan (`users.estado`) o se deshabilitan (`users.deshabilitado_at`); las salas, materias, ítems de inventario y casos clínicos se desactivan con `activo = false`. Por eso casi todas las llaves foráneas hacia ellos son `ON DELETE RESTRICT`: la base impide borrar un registro que tiene historia.
- **`CASCADE` solo donde el hijo no tiene sentido sin el padre**, por ejemplo los ítems de una preparación o la lista de estudiantes de una solicitud.
- **Los historiales son de solo añadir:** `asignaciones_de_rol`, `cambios_estado_item`, `ubicaciones_sala`, `reprogramaciones`, `sustituciones` y `bitacora`. No se editan ni se borran a mano.
- **Las fechas y horas se guardan sin zona horaria, en hora de Colombia** (`APP_TIMEZONE=America/Bogota`). Un `timestamp` de la base es la hora de pared de Cúcuta; no le reste cinco horas.
- **`users.documento` está cifrado** con la llave `APP_KEY` del `.env`. En la base se ve como un texto largo ilegible; no se puede buscar ni ordenar por SQL. Si se pierde o cambia `APP_KEY`, los documentos ya no se pueden leer.
- **Los estados son texto**, no tipos `ENUM` de PostgreSQL. Los valores válidos los define el código (capítulo 6).

# 4. Conexión a la base

## 4.1 Desde el servidor de la aplicación

Es la forma más sencilla, porque ese servidor ya tiene acceso por la red.

1. Entre por SSH: `ssh deploy_dev@172.18.223.17`.
2. Conéctese con `psql`:

   ```bash
   psql -h 172.18.222.232 -U testlab -d laboratorio
   ```

3. Escriba la contraseña. Si no la tiene, está en `/var/www/laboratorio/.env`, en la línea `DB_PASSWORD`.

Resultado: aparece el indicador `laboratorio=>`. Para salir, escriba `\q`.

*Nota:* para no escribir la contraseña cada vez, cree el archivo `~/.pgpass` con la línea `172.18.222.232:5432:laboratorio:testlab:<contraseña>` y permisos `chmod 600 ~/.pgpass`.

Laravel también tiene sus propios comandos para revisar la conexión, que usan los datos del `.env`:

```bash
cd /var/www/laboratorio
php artisan db:show            # motor, versión, tamaño y tablas
php artisan db:table solicitudes   # columnas e índices de una tabla
php artisan db                 # abre psql con los datos del .env
```

## 4.2 Desde un equipo de trabajo (túnel SSH)

La base no está expuesta fuera de la red del servidor. Para usar un cliente gráfico desde su computador, abra un túnel SSH a través del servidor de la aplicación:

```bash
ssh -N -L 5433:172.18.222.232:5432 deploy_dev@172.18.223.17
```

Mientras esa ventana esté abierta, la base se alcanza en su computador como `localhost`, puerto `5433`. En Windows, PuTTY hace lo mismo en **Connection › SSH › Tunnels** (puerto de origen `5433`, destino `172.18.222.232:5432`).

## 4.3 Clientes gráficos

Cualquier cliente de PostgreSQL sirve (DBeaver, pgAdmin, DataGrip). Con el túnel abierto:

| Campo | Valor |
|---|---|
| Host | `localhost` |
| Puerto | `5433` |
| Base | `laboratorio` |
| Usuario | `testlab` |
| Contraseña | La de `DB_PASSWORD` |

*Importante:* el usuario `testlab` puede escribir y borrar. Para consultar, use una conexión marcada como de solo lectura en el cliente (DBeaver y pgAdmin tienen esa opción), o cree un usuario de solo lectura (sección 13.3).

## 4.4 Variables de conexión del `.env`

| Variable | Valor en el sandbox | Para qué |
|---|---|---|
| `DB_CONNECTION` | `pgsql` | Motor. |
| `DB_HOST` | `172.18.222.232` | Servidor de la base. |
| `DB_PORT` | `5432` | Puerto. |
| `DB_DATABASE` | `laboratorio` | Base. |
| `DB_USERNAME` | `testlab` | Usuario con el que entra la aplicación. |
| `DB_PASSWORD` | (secreto) | Su contraseña. |
| `DB_DUENO_USUARIO`, `DB_DUENO_CONTRASENA` | vacías | Dueño de las tablas, si se separa del usuario de la aplicación (sección 13.3). Vacías: todo corre con `DB_USERNAME`. |

Después de cambiar el `.env`, ejecute `php artisan optimize`, porque la configuración queda en caché.

# 5. Modelo de datos

La base tiene 62 tablas, agrupadas aquí en ocho módulos. El diagrama general muestra cómo se relacionan los módulos; después, cada módulo tiene su diagrama entidad-relación con las columnas y su diccionario de datos.

**Cómo leer los diagramas.** Cada caja es una tabla, con su nombre en rojo. `PK` marca la llave primaria, `FK` una llave foránea y `NN` una columna que no admite nulos. Las líneas van de la tabla hija a la tabla padre: la pata de gallo (tres rayas) está del lado de "muchos"; dos rayas del lado padre indican que la relación es obligatoria, y un círculo, que es opcional (la llave foránea admite nulo). Las cajas grises punteadas son tablas de otro módulo. En el diagrama general se omiten la mayoría de las líneas hacia `users`, porque casi todas las tablas tienen alguna.

![Diagrama general de la base de datos por módulos](img/er-general.png)

**Cómo leer el diccionario.** Para cada tabla: columna, tipo de PostgreSQL, si admite nulo, si es llave (y, en las foráneas, a qué tabla apunta y qué pasa al borrar el padre: `restrict` lo impide, `cascade` borra también el hijo, `set null` deja la columna en nulo) y qué significa. Las columnas que se describen juntas (`created_at, updated_at`) son columnas separadas con el mismo tipo.

<!-- incluir: diccionario.md -->

*El diccionario completo, generado a partir del esquema, está en [diccionario.md](diccionario.md).*

# 6. Estados y valores permitidos

Las columnas de estado y tipo son texto. Sus valores los define el código en `app/Enums/`. Un valor distinto de estos rompe la aplicación al leer la fila.

| Tabla.columna | Valores | Significado |
|---|---|---|
| `users.estado` | `activo`, `inactivo` | Vigencia institucional. Solo la cambia la sincronización. |
| `users.origen` | `matriculado`, `contratado`, `manual` | Estudiante y docente vienen de la sincronización; `manual` la creó el ADMIN. |
| `roles.name` | `admin`, `coordinador`, `administrativo`, `docente`, `supervisor`, `estudiante` | Los seis roles. |
| `solicitudes.estado` | `pendiente` → `revisada` → `aprobada`; o `rechazada` | `pendiente`: la pidió el docente. `revisada`: la aceptó un administrativo. `aprobada`: la aprobó coordinación o el ADMIN. |
| `solicitudes.tipo` | `practica`, `evaluacion` | Solo una `evaluacion` aprobada admite registrar una evaluación. |
| `solicitudes.origen` | `docente`, `registro_previo` | `registro_previo`: sesión apartada antes del semestre (nace aprobada). |
| `preparaciones.estado` | `pendiente`, `en_preparacion`, `preparado` | Avance del montaje. |
| `evaluaciones.estado` | `borrador`, `finalizada` | Una evaluación finalizada ya no se edita. |
| `evaluacion_estudiantes.resultado` | `aprobado`, `no_aprobado`, nulo | Lo decide el docente; nulo es sin registrar. |
| `formatos_confidencialidad.estado` | `pendiente` → `cargado` → `verificado` | Estado del escaneo. La entrega en papel va aparte, en `recibido_fisico_at`. |
| `items_inventario.tipo` | `simulador`, `equipo_clinico`, `equipo_basico`, `accesorio` | Un `accesorio` siempre tiene `simulador_id`. |
| `items_inventario.nivel_fidelidad` | `baja`, `media`, `alta`, nulo | Solo lo edita el ADMIN. |
| `cambios_estado_item.estado_*` | `operativo`, `en_revision`, `defectuoso`, `dado_de_baja` | Movimientos de unidades. |
| `lineas_reposicion.motivo` | `consumo`, `averia`, `solicitada` | Por qué entra en la lista. |
| `talleres.modalidad` | `presencial`, `virtual` | |
| `bitacora.accion` | `solicitud_aprobada`, `solicitud_rechazada`, `sesion_apartada_registrada`, `sesion_reprogramada`, `docente_sustituido`, `estudiante_retirado`, `unidades_retiradas`, `unidades_dadas_de_baja`, `rol_asignado`, `rol_revocado`, `bloqueo_registrado`, `bloqueo_levantado`, `usuario_deshabilitado`, `usuario_habilitado`, `docente_supervisado_asignado`, `docente_supervisado_retirado`, `formato_verificado`, `formato_rechazado`, `entrega_fisica_recibida`, `formato_descargado`, `acceso_negado`, `reporte_exportado`, `datos_depurados`, `periodo_abierto`, `periodo_cerrado`, `periodo_reabierto`, `evaluacion_finalizada` | Acciones auditadas. |
| `ajustes_laboratorio.clave` | `dias_de_aviso_intramural` | Días de antelación del aviso de formato intramural. |
| `configuracion_landing.clave` | `hero_titulo`, `hero_subtitulo`, `hero_video`, `contacto_email`, `contacto_telefono`, `contacto_direccion` | Textos de la portada. |

# 7. Reglas que protege la base

## 7.1 Restricciones de la propia base

Estas reglas las hace cumplir PostgreSQL. Ni la aplicación ni una consulta manual pueden saltárselas: la base rechaza la operación con un error.

| Restricción | Tabla | Qué impide |
|---|---|---|
| `items_inventario_cantidades_cuadran` | `items_inventario` | Que el total no sea la suma de operativas, en revisión y defectuosas. |
| `items_inventario_contadores_no_negativos` | `items_inventario` | Cantidades negativas. |
| `items_inventario_accesorio_con_simulador` | `items_inventario` | Un accesorio sin simulador, o un ítem que no es accesorio con simulador. |
| `necesidades_reposicion_saben_que_piden` | `necesidades_reposicion` | Una necesidad sin ítem y sin descripción. |
| `galeria_fotos_con_foto_o_video` | `galeria_fotos` | Una entrada de la galería sin foto ni video. |
| `asignaciones_de_rol_rango_coherente` | `asignaciones_de_rol` | Un rol que termina antes de empezar. |
| `periodos_academicos_un_solo_abierto` (índice único parcial) | `periodos_academicos` | Dos periodos abiertos a la vez. |
| `bloqueos_uno_vigente_por_persona` (índice único parcial) | `bloqueos` | Dos bloqueos vigentes para la misma persona. |
| `users_email_minusculas_unique` | `users` | Dos cuentas con el mismo correo escrito con distintas mayúsculas. |
| Único (`firmante_id`, `periodo_academico`) | `formatos_confidencialidad` | Dos formatos de la misma persona en el mismo periodo. |
| Único (`solicitud_id`) | `evaluaciones`, `preparaciones` | Dos evaluaciones o dos preparaciones para la misma sesión. |
| Llaves foráneas `RESTRICT` | Casi todas | Borrar un usuario, sala, ítem o caso con historia. |

## 7.2 Lo que no se debe editar a mano

Otras reglas las hace cumplir la aplicación, en sus servicios, y dejan rastro en la bitácora o en un historial. Si se cambian directamente en SQL, el rastro se pierde o queda incoherente. **Haga estos cambios desde la plataforma**, no desde SQL:

| Dato | Por qué no a mano | Dónde se hace |
|---|---|---|
| Roles (`model_has_roles`) | Falta el rastro en `asignaciones_de_rol` y en la bitácora. | Panel › Usuarios y roles. |
| `users.estado` | Lo escribe solo la sincronización institucional. | `php artisan usuarios:sincronizar`. |
| `users.deshabilitado_at` | Exige motivo y queda en la bitácora. | Panel › Usuarios y roles. |
| Cantidades del inventario | `cambios_estado_item` dejaría de cuadrar con los contadores. | Panel › Inventario. |
| `solicitudes.estado` | Las transiciones tienen reglas, correos y bitácora. | Panel › Solicitudes. |
| `formatos_confidencialidad` | Es la prueba de la autorización de imágenes (Ley 1581). | Panel › Formatos de confidencialidad. |
| `lineas_reposicion` de una lista cerrada | La lista cerrada es un documento ya entregado. | No se cambia. |
| `bitacora` | Es la auditoría. Solo la depura el ADMIN pasados dos periodos. | Panel › Depuración. |
| `users.documento` | Está cifrado; un valor escrito en SQL queda ilegible para la aplicación. | Panel › Usuarios y roles. |

Para dar una contraseña o crear el primer ADMIN, use la consola: `php artisan usuarios:contrasena <correo>` y `./nativo.sh administrador`.

# 8. Migraciones

## 8.1 Qué son

La estructura de la base no se cambia con SQL a mano: se cambia con **migraciones**, archivos PHP de `database/migrations/` que se aplican en orden por la fecha de su nombre. La tabla `migrations` registra cuáles ya se aplicaron, así que cada una corre una sola vez. Así, cualquier copia de la base (desarrollo, pruebas, sandbox, producción) llega exactamente a la misma estructura.

## 8.2 Ver el estado

```bash
cd /var/www/laboratorio
php artisan migrate:status
```

Cada migración aparece como `Ran` (aplicada) o `Pending` (pendiente). En el sandbox, hoy deben estar las 75 en `Ran`.

## 8.3 Aplicar migraciones nuevas

Las aplica `./nativo.sh actualizar`, que además trae el código, hace una copia de la base antes de migrar, instala dependencias y limpia la caché. **Es la forma recomendada.** Si necesita aplicarlas solas:

```bash
./nativo.sh copia                 # primero una copia
php artisan migrate --force       # --force porque el entorno es de producción
```

*Importante:* nunca ejecute `php artisan migrate:fresh`, `migrate:refresh`, `migrate:reset` ni `db:wipe` en el sandbox ni en producción: **borran todas las tablas**. Tampoco `php artisan db:seed` sin `--class`: cargaría los datos de prueba de desarrollo. El único seeder que se corre en el servidor es `RolSeeder`, y ya lo corre `nativo.sh`.

## 8.4 Crear una migración nueva

Lo hace un desarrollador en su equipo, nunca en el servidor:

```bash
php artisan make:migration agrega_<lo_que_hace>
```

Reglas del proyecto:

- **Nunca edite una migración que ya se aplicó** en algún entorno: cree una nueva que haga el cambio.
- Nombres en español, que digan qué hace (`agrega_las_observaciones_de_aprobacion`).
- Llave foránea con regla explícita: `restrictOnDelete()` si borrar el padre rompería la historia, `cascadeOnDelete()` si el hijo no tiene sentido sin él.
- Índice en las columnas por las que se filtra.
- Si la migración también mueve datos, que funcione con la base que ya tiene datos.
- Después de crearla, actualice `docs/manual-base-de-datos/herramientas/esquema.py` y regenere el diccionario.

## 8.5 Revertir la última migración

```bash
./nativo.sh copia
php artisan migrate:rollback --step=1 --force
```

*Importante:* algunas migraciones pierden datos al revertirse, y lo dicen en un comentario de su método `down()`. Por ejemplo, revertir `permite_hasta_tres_salas_por_preparacion` deja una sola sala por preparación. Ante la duda, restaure la copia (capítulo 9) en lugar de revertir.

# 9. Copias de seguridad y restauración

## 9.1 La copia automática

`./nativo.sh copia` guarda, en `DIRECTORIO_COPIAS/AAAA-MM-DD_HHMM/`:

| Archivo | Contenido |
|---|---|
| `base-de-datos.dump` | Volcado de la base con `pg_dump --format=custom`. |
| `archivos-publicos.tar.gz` | `storage/app/public` (fotos y videos de la portada). |
| `archivos-privados.tar.gz` | `storage/app/private` (formatos de confidencialidad firmados). |
| `SHA256SUMS` | Sumas para comprobar que los archivos no se dañaron. |

El cron instalado por `./nativo.sh cron` la ejecuta todos los días a las 02:30 **si `DIRECTORIO_COPIAS` está definido en el `.env`**, y borra las copias de más de `COPIAS_RETENCION_DIAS` días (14 por defecto). `./nativo.sh actualizar` también hace una antes de migrar.

*Importante:* hoy las copias quedan en el mismo servidor de la aplicación. Si ese servidor se pierde, se pierden con él. Está pendiente que el área de Sistemas programe además una copia de la base en `172.18.222.232` o fuera de ambos servidores (el ingeniero lo aceptó).

## 9.2 Copia manual de la base

```bash
pg_dump --format=custom --no-owner -h 172.18.222.232 -U testlab -d laboratorio \
  -f laboratorio_$(date +%F_%H%M).dump
```

## 9.3 Comprobar una copia

```bash
cd <DIRECTORIO_COPIAS>/<AAAA-MM-DD_HHMM>
sha256sum -c SHA256SUMS            # los tres deben decir OK
pg_restore --list base-de-datos.dump | head   # lista el contenido sin restaurar nada
```

Una copia que nunca se ha restaurado no está probada. Se recomienda restaurarla una vez por semestre en una base de prueba (sección 9.5).

## 9.4 Restaurar

1. Ponga la plataforma en mantenimiento para que nadie escriba: `php artisan down`.
2. Restaure la base:

   ```bash
   pg_restore --no-owner --clean --if-exists -h 172.18.222.232 -U testlab -d laboratorio base-de-datos.dump
   ```

3. Restaure los archivos:

   ```bash
   cd /var/www/laboratorio
   tar -xzf <copia>/archivos-publicos.tar.gz -C storage/app/public
   tar -xzf <copia>/archivos-privados.tar.gz -C storage/app/private
   ```

4. Compruebe que no quedan migraciones pendientes: `php artisan migrate:status`. Si la copia es anterior a una migración, aplíquela con `php artisan migrate --force`.
5. Limpie la caché y vuelva a abrir: `php artisan optimize` y `php artisan up`.

*Importante:* el `.env` (sobre todo `APP_KEY`) **no** está en la copia. Guárdelo aparte, en un lugar seguro. Sin la misma `APP_KEY`, los documentos de identidad restaurados no se pueden leer.

## 9.5 Restaurar en una base de prueba

Para probar una copia sin tocar la base real, pida al administrador de PostgreSQL una base vacía (por ejemplo `laboratorio_prueba`) y restaure ahí, cambiando solo `-d`:

```bash
pg_restore --no-owner -h 172.18.222.232 -U testlab -d laboratorio_prueba base-de-datos.dump
psql -h 172.18.222.232 -U testlab -d laboratorio_prueba -c "SELECT count(*) FROM users;"
```

# 10. Datos de demostración y paso a datos reales

## 10.1 Qué crea la demostración

Para probar el flujo con correos reales se usa `php artisan demo:preparar <correo> --en-produccion`. Crea, con la marca `DEMO-` o `[Demo]`:

| Qué | Cómo se reconoce |
|---|---|
| Cuentas alias del correo dado (`+docente`, `+docente2`, `+admvo`, `+coord`, `+est1` a `+est4`) | `users.codigo_institucional` empieza por `DEMO-` y `origen = 'manual'` |
| Dos materias | `materias.codigo` empieza por `DEMO-` |
| Cuatro casos clínicos | `casos_clinicos.nombre` empieza por `[Demo]` |
| Dos salas (`DEMO-S1`, `DEMO-S2`) | `salas.codigo` empieza por `DEMO-` |
| Cinco solicitudes, una por cada camino del flujo, con su rastro en la bitácora | Son de las cuentas, materias o casos anteriores |

## 10.2 Limpiar antes de cargar datos reales

Los datos de demostración se deben borrar **antes** de que entren datos reales. Si una cuenta de demostración llegó a actuar sobre un dato real (por ejemplo, aprobó una solicitud real), ya no se puede borrar sin romper la historia: el comando la deshabilita en lugar de borrarla.

1. Haga una copia: `./nativo.sh copia`.
2. Ejecute la limpieza:

   ```bash
   php artisan demo:preparar --limpiar --en-produccion
   ```

   El comando borra en una sola transacción las solicitudes de la demostración (con su preparación, lista de estudiantes e inventario), sus casos, materias y entradas de bitácora, y después las cuentas. Al final dice cuántas solicitudes y cuentas borró, qué cuentas deshabilitó y qué salas desactivó porque las usaba un dato real.

3. Compruebe que no queda nada. Las cuatro consultas deben devolver 0 (la primera puede devolver las cuentas que el comando dijo que deshabilitó):

   ```sql
   SELECT count(*) FROM users          WHERE codigo_institucional LIKE 'DEMO-%' AND deshabilitado_at IS NULL;
   SELECT count(*) FROM materias       WHERE codigo LIKE 'DEMO-%';
   SELECT count(*) FROM casos_clinicos WHERE nombre LIKE '[Demo]%';
   SELECT count(*) FROM salas          WHERE codigo LIKE 'DEMO-%' AND activo;
   ```

*Nota:* repetir `demo:preparar <correo> --en-produccion` deja la demostración como recién creada; sirve para volver a probar sin acumular datos.

## 10.3 Lista de verificación antes de abrir con datos reales

1. Copia hecha y comprobada (sección 9.3).
2. Datos de demostración limpios (sección 10.2).
3. Revisar cuentas creadas a mano durante las pruebas: `SELECT id, nombre, email, origen FROM users ORDER BY id;`. Las que no correspondan a personas reales se deshabilitan desde el panel (no se borran).
4. Confirmar que hay al menos un ADMIN real con contraseña.
5. Abrir el periodo académico desde el panel y subir la plantilla vigente del formato de confidencialidad.
6. Cargar desde `/admin` las materias, casos clínicos, salas e inventario reales.
7. Cuando esté la integración (capítulo 11), ejecutar la sincronización de usuarios; mientras tanto, crear las cuentas desde el panel.

# 11. Integración con datos institucionales

## 11.1 Estado actual

Los requerimientos RF19 y RF20 piden que los usuarios vengan de la base institucional de la UFPS (Divisist) y que el acceso dependa de que la persona siga vigente. La plataforma ya tiene todo el mecanismo, menos la conexión real:

- El comando `php artisan usuarios:sincronizar` lee personas de una **fuente institucional** y las copia a `users`: crea las nuevas, actualiza nombre, correo, código y programa, marca `estado = 'inactivo'` a quien dejó de estar vigente y da el rol permanente según la vinculación (`matriculado` → estudiante, `contratado` → docente).
- **Hoy la única fuente es simulada**: el archivo `database/datos/institucional-simulada.json`. Se elige con `SINCRONIZACION_FUENTE=simulada`.
- La pasada diaria automática está apagada (`SINCRONIZACION_PROGRAMADA=false`) hasta que exista la fuente real.

Lo que la sincronización **no** hace, a propósito (ADR 0002): no borra a nadie, no toca las cuentas `manual` ni las deshabilitadas por el ADMIN, nunca quita roles y **no aplica nada si una pasada fuera a desactivar más del 10 % de las cuentas** (`SINCRONIZACION_UMBRAL_DESACTIVACION`); en ese caso avisa por correo a los ADMIN. Esto protege de una vista vacía o a medio cargar.

**Pendiente con Sistemas UFPS:** el motor de la base institucional, el acceso de solo lectura desde `172.18.222.232` y la estructura de la vista.

## 11.2 Qué datos se necesitan

La plataforma necesita una sola vista, de solo lectura, con una fila por persona de la Facultad de Ciencias de la Salud (estudiantes matriculados y docentes contratados):

| Columna esperada | Tipo | Ejemplo | Obligatoria |
|---|---|---|---|
| `documento` | texto | `1090000001` | Sí |
| `codigo` | texto | `1151001` | No |
| `nombre` | texto | `Ana Lucía Ruiz Peña` | Sí |
| `email` | texto | correo institucional | Sí |
| `programa` | texto | `Enfermería` | Sí |
| `vinculacion` | texto | `matriculado` o `contratado` | Sí |
| `vigente` | booleano | `true` | Sí |

Si la vista de la universidad usa otros nombres o valores, se traducen en una vista propia del lado del laboratorio (sección 11.3, paso 4), sin tocar el código.

## 11.3 Propuesta: `postgres_fdw`

La propuesta es que la base del laboratorio **vea** la vista institucional como si fuera una tabla propia, con la extensión `postgres_fdw` de PostgreSQL. La aplicación lee de un esquema local (`institucional`) y nunca guarda las credenciales de Divisist; la conexión entre bases la administra PostgreSQL.

```
Divisist (UFPS): vista de solo lectura
   │ conexión cifrada (TLS)
   ▼
172.18.222.232: esquema "institucional" (tabla foránea)
   │ php artisan usuarios:sincronizar
   ▼
tabla users de la plataforma
```

Funciona tal cual si Divisist es PostgreSQL. Si es otro motor, el mismo esquema se arma con el envoltorio de ese motor (`oracle_fdw` para Oracle, `tds_fdw` para SQL Server, `mysql_fdw` para MySQL), que hay que instalar en `172.18.222.232`. Si no se permite conexión entre bases, la alternativa es que Sistemas entregue un archivo con las mismas columnas en cada semestre, y se lee con otra fuente parecida a la simulada.

**Pasos (los 1 a 3 los hace el administrador de PostgreSQL de `172.18.222.232`, porque `testlab` no es superusuario):**

1. Instalar la extensión y crear el esquema:

   ```sql
   CREATE EXTENSION IF NOT EXISTS postgres_fdw;
   CREATE SCHEMA institucional AUTHORIZATION testlab;
   ```

2. Declarar el servidor de Divisist, con TLS y tiempo máximo de conexión:

   ```sql
   CREATE SERVER divisist FOREIGN DATA WRAPPER postgres_fdw
     OPTIONS (host '<host de Divisist>', port '5432', dbname '<base>',
              sslmode 'require', connect_timeout '5');
   GRANT USAGE ON FOREIGN SERVER divisist TO testlab;
   CREATE USER MAPPING FOR testlab SERVER divisist
     OPTIONS (user '<usuario de solo lectura>', password '<contraseña>');
   ```

3. Traer solo la vista acordada:

   ```sql
   IMPORT FOREIGN SCHEMA <esquema de Divisist> LIMIT TO (<vista>)
     FROM SERVER divisist INTO institucional;
   ```

4. (Con `testlab`) Traducir la vista de la universidad al contrato de la plataforma:

   ```sql
   CREATE VIEW institucional.personas_laboratorio AS
   SELECT <col_documento> AS documento,
          <col_codigo>    AS codigo,
          <col_nombre>    AS nombre,
          lower(<col_correo>) AS email,
          <col_programa>  AS programa,
          CASE WHEN <es_estudiante> THEN 'matriculado' ELSE 'contratado' END AS vinculacion,
          <condición de vigencia> AS vigente
   FROM institucional.<vista>;

   SELECT count(*), count(*) FILTER (WHERE vigente) FROM institucional.personas_laboratorio;
   ```

5. (Desarrollador) Escribir la fuente real, una clase de unas 20 líneas que implementa `App\Services\FuenteInstitucional`, con pruebas:

   ```php
   final class FuenteInstitucionalPostgres implements FuenteInstitucional
   {
       public function personas(): array
       {
           return DB::table('institucional.personas_laboratorio')->get()
               ->map(static fn (object $fila): PersonaInstitucional => new PersonaInstitucional(
                   documento: (string) $fila->documento,
                   codigo: $fila->codigo,
                   nombre: $fila->nombre,
                   email: $fila->email,
                   programa: $fila->programa,
                   vinculacion: OrigenUsuario::from($fila->vinculacion),
                   vigente: (bool) $fila->vigente,
               ))->all();
       }
   }
   ```

   y elegirla en el `bind` de `FuenteInstitucional` en `app/Providers/AppServiceProvider.php` cuando `SINCRONIZACION_FUENTE` sea `postgres`. `UsuarioSyncService` no cambia.

6. (Servidor) Activarla y probarla a mano antes de programarla:

   ```bash
   ./nativo.sh copia
   # en .env: SINCRONIZACION_FUENTE=postgres
   php artisan optimize
   php artisan usuarios:sincronizar
   ```

   Revise el resumen que imprime (creadas, actualizadas, desactivadas). Si todo está bien, active la pasada diaria con `SINCRONIZACION_PROGRAMADA=true` (por defecto a las 02:00, `SINCRONIZACION_FRECUENCIA`) y `php artisan optimize`.

*Importante:* la primera pasada contra datos reales, si en la base solo hay cuentas de prueba, puede detenerse por el freno del 10 %, porque esas cuentas no están en la vista. Es el comportamiento esperado: revise el aviso y, si es correcto, deshabilite las cuentas de prueba desde el panel antes de repetir.

## 11.4 Seguridad de la integración

- El usuario de Divisist debe ser **de solo lectura** y ver **solo** la vista acordada.
- La conexión entre bases cruza la red: `sslmode 'require'` como mínimo.
- La contraseña de Divisist queda en el `USER MAPPING` de PostgreSQL, no en el `.env` ni en el repositorio. Solo la ve un superusuario (`SELECT * FROM pg_user_mappings`).
- El documento de identidad llega en claro desde la vista y la aplicación lo guarda cifrado en `users`.

# 12. Mantenimiento y solución de problemas

## 12.1 Mantenimiento rutinario

| Tarea | Frecuencia | Cómo |
|---|---|---|
| Revisar que se hacen las copias | Semanal | `ls <DIRECTORIO_COPIAS>`; debe haber una por día. |
| Probar una restauración | Semestral | Sección 9.5. |
| Revisar correos fallidos | Semanal | `SELECT id, failed_at, left(exception, 200) FROM failed_jobs ORDER BY failed_at DESC;` Para reintentar: `php artisan queue:retry all`. |
| Revisar el tamaño de la base | Semestral | Anexo A. |
| Depurar datos de más de dos periodos | Semestral | Desde el panel del ADMIN (Depuración), nunca con SQL. |
| `VACUUM` y `ANALYZE` | Automático | Los hace el autovacuum de PostgreSQL; no requiere acción. |

Las tablas `sessions` y `cache` se pueden vaciar si crecen o tienen datos corruptos: `php artisan cache:clear` vacía la caché, y `TRUNCATE sessions;` obliga a todos a volver a entrar. No se pierde ningún dato del laboratorio.

## 12.2 Problemas frecuentes

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| `could not connect to server` o `Connection refused` | El servicio de PostgreSQL está caído, el firewall bloquea el 5432 o `pg_hba.conf` no admite la IP. | Probar `psql` desde el servidor de la aplicación (4.1). Si falla, revisar en `172.18.222.232` el servicio y `pg_hba.conf`. |
| `password authentication failed for user "testlab"` | Contraseña distinta a la del `.env`. | Corregir `DB_PASSWORD` y `php artisan optimize`. |
| `permission denied for table …` | El usuario no tiene permisos sobre una tabla (por ejemplo, la creó otro usuario). | `ALTER TABLE … OWNER TO testlab;` como superusuario, o separar dueño y usuario (13.3). |
| `relation "…" does not exist` | Falta una migración, o se conectó a otra base. | `php artisan migrate:status`; revisar `DB_DATABASE`. |
| `violates check constraint "items_inventario_cantidades_cuadran"` | Se intentó cambiar una cantidad del inventario a mano. | Hacer el movimiento desde el panel (7.2). |
| `violates foreign key constraint` al borrar | El registro tiene historia (RESTRICT). | Desactivarlo (`activo = false` o deshabilitar la cuenta) desde el panel. |
| Una migración falla con «Hay correos repetidos que solo difieren en mayúsculas» | Dos cuentas con el mismo correo. | Unificar las cuentas y repetir la migración. |
| Los documentos de identidad salen como error al abrir un usuario | Cambió `APP_KEY`. | Restaurar el `.env` con la `APP_KEY` original. |
| Los correos no salen | El cron no corre la cola, o el correo de la cuenta cambió de contraseña. | `SELECT count(*) FROM jobs;` debería bajar a 0; revisar `failed_jobs` y `storage/logs/laravel.log`. |

# 13. Seguridad y datos personales

## 13.1 Datos personales que guarda la base

La base guarda datos personales protegidos por la Ley 1581 de 2012: nombre, correo, documento de identidad (cifrado), código, programa, resultados de evaluaciones y el estado del formato de confidencialidad, que incluye la autorización de captación de imágenes. Los formatos firmados están en `storage/app/private`.

## 13.2 Reglas de manejo

- Las copias tienen todos esos datos: deben quedar en una carpeta de uso exclusivo y, si salen del servidor, en un medio cifrado.
- No envíe volcados de la base por correo ni los suba a servicios públicos.
- No copie datos reales a equipos de desarrollo. Para desarrollar, se usa `php artisan migrate:fresh --seed` en una base local, con datos inventados.
- El `.env` y `APP_KEY` se guardan aparte de las copias de la base.
- La bitácora registra quién descargó cada formato firmado; no se borra a mano.

## 13.3 Usuarios de la base recomendados

En el sandbox, `testlab` es dueño de las tablas y la aplicación entra con él. Para producción se recomienda separar:

| Usuario | Para qué | Permisos |
|---|---|---|
| Dueño (`DB_DUENO_USUARIO`) | Migraciones y copias | Dueño de la base, con `CREATEROLE`. |
| Aplicación (`DB_USERNAME`) | La plataforma en uso | Solo leer y escribir filas. Lo crea `php artisan base:usuario-de-la-aplicacion`, que corre `nativo.sh` en cada despliegue. |
| Consulta (opcional) | Reportes o revisión manual | Solo lectura. |

Para crear un usuario de solo consulta (como superusuario o como dueño):

```sql
CREATE ROLE consulta_laboratorio LOGIN PASSWORD '<contraseña>';
GRANT CONNECT ON DATABASE laboratorio TO consulta_laboratorio;
GRANT USAGE ON SCHEMA public TO consulta_laboratorio;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO consulta_laboratorio;
ALTER DEFAULT PRIVILEGES FOR ROLE testlab IN SCHEMA public GRANT SELECT ON TABLES TO consulta_laboratorio;
```

# 14. Glosario

| Término | Significado |
|---|---|
| ADMIN | Administrador de la plataforma (rol `admin`). |
| Bitácora | Tabla `bitacora`: registro de auditoría de las acciones sensibles. |
| Caso clínico / escenario | La situación que se practica. No es la sala. |
| Divisist | Sistema de información académica de la UFPS, fuente de los datos institucionales. |
| Formato de confidencialidad | Documento que firma quien entra a las prácticas; incluye la autorización de imágenes. |
| FDW | *Foreign data wrapper*: extensión de PostgreSQL para consultar otra base como si fuera local. |
| Llave foránea (FK) | Columna que apunta a la llave primaria de otra tabla. |
| Migración | Archivo PHP que cambia la estructura de la base de forma ordenada y repetible. |
| Preparación | Montaje físico del escenario antes de la clase. |
| `RESTRICT` / `CASCADE` | Qué pasa con los hijos al borrar el padre: se impide el borrado / se borran también. |
| Sandbox | El servidor de pruebas institucional donde hoy corre la plataforma. |
| Seeder | Clase de Laravel que carga datos iniciales. En el servidor solo se usa `RolSeeder`. |
| Sincronización | Comando `usuarios:sincronizar`, que copia las personas de la fuente institucional a `users`. |
| Solicitud | Pedido de un docente para usar un escenario en una fecha y franja. |

# 15. Soporte

| Necesidad | A quién |
|---|---|
| Servidor de la base, `pg_hba.conf`, extensiones, copias en `172.18.222.232` | Área de Sistemas de la UFPS / ingeniero a cargo del servidor. |
| Acceso a Divisist y estructura de la vista institucional | Área de Sistemas de la UFPS. |
| Dudas sobre el código o el modelo de datos | Kevin David Zorro Hernández (desarrollador), y el repositorio `KevinZorro/practicasProfecionales` (`CLAUDE.md`, `docs/decisions/`). |

# Anexo A. Consultas SQL útiles

Todas son de solo lectura.

**Tamaño de la base y de las tablas más grandes:**

```sql
SELECT pg_size_pretty(pg_database_size('laboratorio'));

SELECT relname AS tabla, pg_size_pretty(pg_total_relation_size(relid)) AS tamano
FROM pg_catalog.pg_statio_user_tables
ORDER BY pg_total_relation_size(relid) DESC LIMIT 10;
```

**Usuarios por rol vigente hoy:**

```sql
SELECT r.name AS rol, count(*)
FROM model_has_roles m JOIN roles r ON r.id = m.role_id
WHERE (m.desde IS NULL OR m.desde <= CURRENT_DATE)
  AND (m.hasta IS NULL OR m.hasta >= CURRENT_DATE)
GROUP BY r.name ORDER BY r.name;
```

**Roles temporales que vencen en los próximos 15 días:**

```sql
SELECT u.nombre, r.name AS rol, m.hasta
FROM model_has_roles m
JOIN roles r ON r.id = m.role_id
JOIN users u ON u.id = m.model_id
WHERE m.hasta BETWEEN CURRENT_DATE AND CURRENT_DATE + 15
ORDER BY m.hasta;
```

**Solicitudes por estado en el mes:**

```sql
SELECT estado, count(*) FROM solicitudes
WHERE fecha >= date_trunc('month', CURRENT_DATE)
GROUP BY estado;
```

**Sesiones de hoy con sus salas:**

```sql
SELECT s.id, s.hora_inicio, s.hora_fin, c.nombre AS caso, string_agg(sa.nombre, ', ') AS salas
FROM solicitudes s
JOIN casos_clinicos c ON c.id = s.caso_clinico_id
LEFT JOIN preparaciones p ON p.solicitud_id = s.id
LEFT JOIN preparacion_sala ps ON ps.preparacion_id = p.id
LEFT JOIN salas sa ON sa.id = ps.sala_id
WHERE s.fecha = CURRENT_DATE AND s.estado = 'aprobada'
GROUP BY s.id, c.nombre ORDER BY s.hora_inicio;
```

**Inventario con unidades fuera de servicio:**

```sql
SELECT nombre, tipo, cantidad_total, cantidad_operativa, cantidad_en_revision, cantidad_defectuosa
FROM items_inventario
WHERE activo AND (cantidad_en_revision > 0 OR cantidad_defectuosa > 0)
ORDER BY nombre;
```

**Últimas 20 acciones de la bitácora:**

```sql
SELECT b.created_at, u.nombre, b.accion, b.descripcion
FROM bitacora b JOIN users u ON u.id = b.user_id
ORDER BY b.created_at DESC LIMIT 20;
```

**Formatos de confidencialidad del periodo abierto, por estado:**

```sql
SELECT f.estado, count(*), count(f.recibido_fisico_at) AS con_entrega_fisica
FROM formatos_confidencialidad f
WHERE f.periodo_academico = (SELECT nombre FROM periodos_academicos WHERE cerrado_at IS NULL)
GROUP BY f.estado;
```

**Migraciones aplicadas por última vez:**

```sql
SELECT migration, batch FROM migrations ORDER BY id DESC LIMIT 5;
```

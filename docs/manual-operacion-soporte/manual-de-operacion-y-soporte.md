---
title: "Manual de operación y soporte"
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
| Título | Manual de operación y soporte de la plataforma |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.0 |
| Versión del software descrita | Rama principal del repositorio a 30 de noviembre de 2026, desplegada sin Docker con `nativo.sh` |
| Público | Administrador del servidor y personal de soporte del área de sistemas |
| Autor | Kevin David Zorro Hernández, practicante de Ingeniería de Sistemas |
| Revisión | Ing. Arturo Zambrano Contreras, jefe inmediato |
| Normas de referencia | ISO/IEC/IEEE 26514:2022 (información para usuarios), ISO/IEC/IEEE 26511 y 26512; ISO/IEC 20000-1 como referencia para la gestión de incidentes |

## Control de versiones

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 1.0 | 30/11/2026 | Kevin David Zorro Hernández | Primera versión, escrita a partir del código, de `nativo.sh` y de la instalación del servidor del laboratorio. |

## Cómo mantener este manual al día

La fuente es `docs/manual-operacion-soporte/manual-de-operacion-y-soporte.md` en el repositorio; el Word y el PDF se generan a partir de ella. Cuando cambie el servidor, una dirección, la cuenta de correo, el horario de las copias o un comando, actualice la sección, suba la versión y anote el cambio arriba. Lo que cambie en el servidor y no en el código (por ejemplo, el dominio definitivo) también va aquí.

## Documentos relacionados

| Documento | Para qué |
|---|---|
| Manual de usuario del administrador (rol ADMIN) | Uso de la plataforma desde el navegador. |
| Manual técnico de instalación y despliegue | Instalar desde cero, actualizar y volver a una versión anterior. |
| Manual de base de datos | Tablas, conexión e integración con los datos institucionales. |
| `docs/despliegue-nativo.md` (repositorio) | Guía técnica corta del despliegue sin Docker. |
| `docs/decisions/` (repositorio) | Por qué se tomó cada decisión de arquitectura (ADR). |

# 1. Introducción

## 1.1 Propósito

Este manual le permite al área de sistemas mantener en funcionamiento la plataforma del laboratorio **sin depender de quien la desarrolló**. Explica qué partes tiene el sistema en el servidor, las tareas de rutina, cómo revisar que todo esté bien, cómo hacer y restaurar copias de seguridad, cómo cambiar la cuenta de correo, qué hacer cuando haya dominio y `https`, y una guía de «si pasa X, haga Y» para los problemas que se pueden presentar.

## 1.2 Alcance

Cubre la operación del sistema ya instalado:

- Arquitectura en el servidor y dónde está cada cosa.
- Servicios (nginx, PHP-FPM), su estado y su reinicio.
- Registros (logs) de la aplicación, de nginx y de PHP-FPM.
- Cola de correos, programador de tareas y `cron`.
- Correo saliente y cómo pasarlo a una cuenta institucional *no-reply*.
- Copias de seguridad y restauración de la base y de los archivos.
- Paso a dominio propio con `https` y entrada con Google.
- Recuperación del acceso de administrador.
- Solución de problemas y escalamiento.

No cubre la instalación desde cero ni el uso de cada pantalla: para eso están el manual técnico de instalación y el manual del administrador.

## 1.3 Público objetivo

Personal técnico con acceso por SSH al servidor. Se asume que sabe usar la consola de Linux, editar un archivo de texto y conectarse a PostgreSQL. **No** se asume que conozca Laravel: cada comando se da completo y se explica qué hace.

## 1.4 Cómo está organizado

| Capítulo | Contenido |
|---|---|
| 2. Convenciones | Cómo leer los comandos y avisos. |
| 3. El sistema en el servidor | Componentes, rutas, usuarios y configuración. |
| 4. Acceso al servidor y a la plataforma | SSH, el túnel y quién tiene qué permiso. |
| 5. Revisión rápida del estado | El chequeo de cinco minutos. |
| 6. Servicios | Ver el estado, reiniciar y poner en mantenimiento. |
| 7. Registros (logs) | Dónde están y cómo leerlos. |
| 8. Cola, programador y cron | Correos en cola, aviso de las 6:00 a. m., trabajos fallidos. |
| 9. Correo saliente | Configuración actual y cambio a una cuenta institucional. |
| 10. Copias de seguridad y restauración | Hacer, revisar, guardar fuera y restaurar. |
| 11. Dominio, `https` y Google | Qué cambiar cuando haya dominio. |
| 12. Acceso de administrador | Recuperar la contraseña o nombrar otro ADMIN. |
| 13. Tareas periódicas | Qué revisar a diario, semanal, mensual y por semestre. |
| 14. Si pasa X, haga Y | Guía de problemas comunes. |
| 15. Escalamiento y contacto | A quién acudir. |
| Anexos | Comandos, variables del `.env` y plantilla de reporte de incidente. |

# 2. Convenciones del manual

| Convención | Significado |
|---|---|
| `texto monoespaciado` | Un comando, una ruta o un valor que se escribe tal cual. |
| `<entre ángulos>` | Un valor que usted reemplaza, por ejemplo `<correo>`. |
| `$` al inicio | Comando que corre el usuario que despliega (`deploy_dev`), sin privilegios. |
| `#` al inicio | Comando que necesita `sudo` (lo corre el administrador del servidor). |
| *Importante* | Si se ignora, se pierden datos o se cae el servicio. |
| *Nota* | Información útil que no cambia el resultado. |

Salvo que se diga otra cosa, los comandos `php artisan …` y `./nativo.sh …` se corren **dentro de la carpeta de la aplicación**:

```bash
$ cd /var/www/laboratorio
```

*Importante:* ninguna contraseña aparece en este manual. Las contraseñas viven solo en el archivo `.env` del servidor (y en el gestor de contraseñas del área de sistemas). No las copie en correos, chats ni tickets.

# 3. El sistema en el servidor

## 3.1 Componentes

```
Navegador ──► nginx (puerto 80) ──► PHP-FPM 8.3 ──► Laravel 12 + Filament 3
                                                     │
                                                     ├──► PostgreSQL en 172.18.222.232 (base «laboratorio»)
                                                     ├──► storage/ (archivos subidos, registros)
                                                     └──► SMTP (correo saliente)

cron de deploy_dev ──► queue:work (envía correos)  y  schedule:run (aviso de las 6:00, copias)
```

| Componente | Dónde | Quién lo administra |
|---|---|---|
| Servidor de aplicación | `labSCPreApp`, Debian 13, IP `172.18.223.17` (también responde en `172.18.222.233`) | Área de sistemas |
| nginx | Servicio del sistema; sitio con `root /var/www/laboratorio/public` | Área de sistemas (`sudo`) |
| PHP 8.3-FPM | Servicio del sistema (`php8.3-fpm`), corre como `www-data` | Área de sistemas (`sudo`) |
| Código de la aplicación | `/var/www/laboratorio`, dueño `deploy_dev` | `deploy_dev` |
| Base de datos | PostgreSQL en `172.18.222.232`, base `laboratorio`, usuario `testlab` | Área de sistemas |
| Cola y programador | `crontab` del usuario `deploy_dev` | `deploy_dev` |
| Código fuente | GitHub, repositorio `KevinZorro/practicasProfecionales`, rama `main` | Quien mantenga el código |

*Nota:* la plataforma no usa Docker en este servidor (decisión ADR 0010). Los archivos `docker-compose*.yml` del repositorio son para desarrollo o para otro tipo de servidor y aquí no se usan.

## 3.2 Carpetas y archivos importantes

| Ruta (desde `/var/www/laboratorio`) | Qué es | ¿Se respalda? |
|---|---|---|
| `.env` | Configuración y contraseñas del servidor. **Nunca va al repositorio.** | Sí, aparte y cifrado |
| `nativo.sh` | Script de instalación, actualización, verificación, cron y copias | No (está en GitHub) |
| `public/` | Lo único que nginx publica | No |
| `public/.user.ini` | Topes de subida de PHP-FPM (lo escribe `nativo.sh`) | No |
| `storage/app/public/` | Imágenes y videos de la portada, fotos del inventario | Sí |
| `storage/app/private/` | Formatos de confidencialidad firmados y otros documentos privados | Sí |
| `storage/logs/` | Registros de la aplicación y de las copias | No |
| `bootstrap/cache/` | Configuración y rutas en caché | No |
| `vendor/`, `node_modules/`, `public/build/` | Dependencias y archivos compilados | No (se regeneran) |

## 3.3 Usuarios del sistema operativo

| Usuario | Para qué | Notas |
|---|---|---|
| `deploy_dev` | Dueño del código; corre `nativo.sh`, `php artisan` y el `cron` | Sin `sudo` y fuera del grupo `www-data` |
| `www-data` | Usuario con el que corren nginx y PHP-FPM | Escribe en `storage/` y `bootstrap/cache/` |

Como `deploy_dev` no está en el grupo `www-data`, `nativo.sh` deja `storage/` y `bootstrap/cache/` escribibles por todos los usuarios del servidor. Sirve para el sandbox. **Para producción definitiva**, el administrador debe correr una vez:

```bash
# usermod -aG www-data deploy_dev
```

y después, como `deploy_dev` (en una sesión nueva), `./nativo.sh actualizar --sin-git` para que los permisos queden compartidos por grupo y el `.env` en `640`.

## 3.4 La configuración: el archivo `.env`

Todo lo que cambia de un servidor a otro está en `/var/www/laboratorio/.env`. Las variables que más se tocan en la operación son:

| Variable | Para qué | Valor actual o esperado |
|---|---|---|
| `APP_URL` | Dirección con la que se entra; de ella salen enlaces, estilos y los enlaces de los correos | `http://localhost:8080` mientras se use el túnel; `https://<dominio>` cuando lo haya |
| `APP_DEBUG` | Muestra errores detallados | **Siempre `false`** en el servidor |
| `APP_KEY` | Clave que cifra sesiones y documentos | No se cambia nunca. Si se pierde, se pierden los documentos cifrados |
| `DB_HOST`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD` | Conexión a PostgreSQL | `172.18.222.232`, `laboratorio`, `testlab`, (secreta) |
| `MAIL_*` | Correo saliente | Ver capítulo 9 |
| `DIRECTORIO_COPIAS`, `COPIAS_RETENCION_DIAS` | Dónde y cuántos días se guardan las copias | Ver capítulo 10 |
| `SESSION_SECURE_COOKIE` | Cookie solo por `https` | `false` hoy; `true` con `https` |
| `PROXIES_DE_CONFIANZA` | IP del proxy que termina el `https` | Vacío hoy |
| `GOOGLE_*` | Entrada con Google | Vacíos hoy |

*Importante:* **después de cambiar el `.env` hay que recargar la configuración**, porque la aplicación la guarda en caché:

```bash
$ php artisan optimize
$ php artisan queue:restart
```

El primer comando vuelve a leer el `.env`; el segundo hace que el trabajador de la cola (que envía los correos) tome la configuración nueva en menos de un minuto.

# 4. Acceso al servidor y a la plataforma

## 4.1 Entrar al servidor

```bash
ssh deploy_dev@172.18.223.17
cd /var/www/laboratorio
```

Las tareas con `sudo` (reiniciar servicios, cambiar nginx, instalar paquetes) las hace un usuario del área de sistemas con privilegios, no `deploy_dev`.

## 4.2 Abrir la plataforma mientras no haya dominio

Mientras el servidor no tenga dominio con `https`, se entra con un túnel SSH desde el computador de quien va a usar la plataforma:

```bash
ssh -N -L 8080:localhost:80 deploy_dev@172.18.223.17
```

Con esa ventana abierta, la plataforma está en `http://localhost:8080` en el navegador de ese computador. Al cerrar la ventana se corta el acceso.

*Importante:* la plataforma solo se ve bien por la dirección exacta de `APP_URL`. Si `APP_URL=http://localhost:8080` y alguien entra por `http://172.18.223.17`, la página sale sin estilos. No es una falla: es que la página pide sus archivos a `localhost:8080`. Ver capítulo 11 para el cambio al dominio.

## 4.3 Base de datos

Desde el servidor de aplicación:

```bash
$ psql -h 172.18.222.232 -U testlab -d laboratorio
```

Pide la contraseña, que está en `DB_PASSWORD` del `.env`. Para salir: `\q`.

# 5. Revisión rápida del estado

Este chequeo toma unos cinco minutos. Hágalo después de cualquier cambio, después de un reinicio del servidor y cuando alguien reporte que «la plataforma no funciona».

1. Corra la verificación automática:

   ```bash
   $ ./nativo.sh verificar
   ```

   Revisa PHP y sus extensiones, el `.env`, la conexión a la base, las dependencias, la caché, los permisos, el `cron` y que la página `/up` responda `200`. Cada punto sale como `[ok]`, `[aviso]` o `[mal]`, con lo que hay que hacer. Al final debe decir **Todo en orden**.

2. Revise que la página responde desde el propio servidor:

   ```bash
   $ curl -s -o /dev/null -w '%{http_code}\n' http://localhost/up
   ```

   Debe mostrar `200`.

3. Revise los errores de hoy:

   ```bash
   $ tail -n 50 storage/logs/laravel-$(date +%F).log
   ```

   Si el archivo no existe, no hubo errores hoy (solo se escriben avisos y errores).

4. Revise que no haya correos atascados ni fallidos:

   ```bash
   $ php artisan queue:failed
   ```

   Debe decir que no hay trabajos fallidos. Si los hay, ver la sección 8.4.

5. Revise que la última copia de seguridad sea de anoche (si están configuradas, capítulo 10):

   ```bash
   $ ls -1 "$(grep '^DIRECTORIO_COPIAS=' .env | cut -d= -f2)" | tail -n 3
   ```

**Resultado esperado:** `Todo en orden`, `/up` en `200`, sin errores nuevos, sin trabajos fallidos y una copia con fecha de hoy.

# 6. Servicios

## 6.1 Ver el estado

```bash
# systemctl status nginx
# systemctl status php8.3-fpm
```

Ambos deben decir `active (running)`. Para ver si el sitio responde sin entrar al navegador: `curl -I http://localhost/`.

## 6.2 Reiniciar

| Situación | Comando (con `sudo`) |
|---|---|
| Se cambió la configuración de nginx | `nginx -t && systemctl reload nginx` (primero comprueba que el archivo esté bien) |
| La página da `502 Bad Gateway` | `systemctl restart php8.3-fpm` |
| Se instaló o actualizó una extensión de PHP | `systemctl restart php8.3-fpm` |
| Después de reiniciar el servidor | Nada: nginx, PHP-FPM y `cron` arrancan solos. Corra la revisión del capítulo 5. |

*Nota:* para cambios en el código o en el `.env` **no** hace falta reiniciar servicios. Basta `./nativo.sh actualizar` o `php artisan optimize`.

La cola de correos no es un servicio del sistema: la lanza el `cron` cada minuto (capítulo 8). Para reiniciarla:

```bash
$ php artisan queue:restart
```

El trabajador termina lo que está haciendo y el `cron` levanta uno nuevo en menos de un minuto.

## 6.3 Modo mantenimiento

Para cerrar la plataforma un momento (por ejemplo, antes de restaurar una copia), sin que se vea un error:

```bash
$ php artisan down --retry=60      # muestra «en mantenimiento»
$ php artisan up                   # la vuelve a abrir
```

`./nativo.sh actualizar` la pone en mantenimiento solo y la abre al terminar. **Si la actualización falla, se queda en mantenimiento a propósito**, para que nadie use una versión a medias: corrija el error que mostró y vuelva a correr `./nativo.sh actualizar --sin-git`, o ábrala con `php artisan up` si sabe que está bien.

# 7. Registros (logs)

## 7.1 Dónde están

| Registro | Ruta | Qué tiene |
|---|---|---|
| Aplicación | `/var/www/laboratorio/storage/logs/laravel-AAAA-MM-DD.log` | Errores y avisos de la plataforma. Uno por día; se guardan 14 días. |
| Copias de seguridad | `/var/www/laboratorio/storage/logs/copias.log` | Salida de cada copia nocturna. |
| nginx, accesos | `/var/log/nginx/access.log` | Cada petición recibida. |
| nginx, errores | `/var/log/nginx/error.log` | Errores de nginx, `502`, archivos muy grandes. |
| PHP-FPM | `/var/log/php8.3-fpm.log` | Caídas o reinicios de PHP-FPM. |
| cron | `journalctl -u cron` (con `sudo`) | Si el `cron` corrió. |

Los registros de nginx y PHP-FPM los lee un usuario con `sudo` o del grupo `adm`.

## 7.2 Cómo leerlos

```bash
$ tail -f storage/logs/laravel-$(date +%F).log           # ver en vivo; Ctrl+C para salir
$ grep -n "ERROR" storage/logs/laravel-*.log | tail -n 20  # los últimos errores de los 14 días
$ ls -lh storage/logs/                                     # tamaño de cada día
```

Cada entrada empieza con la fecha y hora, el nivel (`ERROR`, `WARNING`) y el mensaje. Debajo viene la traza: las primeras líneas suelen decir el problema real (por ejemplo, `SQLSTATE[08006] could not connect to server` es la base; `Connection could not be established with host smtp…` es el correo).

*Nota:* el nivel configurado es `warning` (`LOG_LEVEL`), así que un registro vacío es buena señal. Para investigar algo puntual se puede subir a `LOG_LEVEL=debug`, correr `php artisan optimize`, reproducir el problema y volver a `warning`. **No active `APP_DEBUG=true`**: mostraría a cualquier visitante rutas, consultas y datos personales.

# 8. Cola, programador y cron

## 8.1 Qué corre en el cron

`./nativo.sh cron` escribe un bloque marcado `# laboratorio (nativo.sh)` en el `crontab` de `deploy_dev`. Para verlo:

```bash
$ crontab -l
```

| Cuándo | Qué hace | Si no corre… |
|---|---|---|
| Cada minuto | `queue:work`: envía los correos que esperan en la cola. Un solo trabajador a la vez (`flock`); se reinicia cada hora. | No sale ningún correo de la plataforma. |
| Cada minuto | `schedule:run`: lanza las tareas programadas. | No sale el aviso de las 6:00 a. m. |
| 2:30 a. m. | `nativo.sh copia`, solo si `DIRECTORIO_COPIAS` está definido. | No hay copia de esa noche. |

Las tareas programadas son:

| Tarea | Hora | Qué hace |
|---|---|---|
| `sesiones:avisar-formato-intramural` | 6:00 a. m. (hora de Colombia) | Avisa al docente y a los administrativos de las sesiones próximas que no tienen formato intramural. |
| `usuarios:sincronizar` | 2:00 a. m., **solo si** `SINCRONIZACION_PROGRAMADA=true` | Sincroniza las cuentas con la base institucional. Hoy está apagada: no hay acceso a los datos de la universidad. |

Si el bloque no aparece, o se borró el `crontab`, se vuelve a poner con:

```bash
$ ./nativo.sh cron
```

No toca otras líneas que tenga el `crontab`.

## 8.2 El aviso diario de las 6:00 a. m.

El correo «Una sesión próxima no tiene formato intramural» es normal: lo genera la tarea de las 6:00 a. m. Mientras existan los **datos de demostración**, llega todos los días porque una de las solicitudes de prueba está hecha a propósito sin formato intramural. Desaparece al borrar la demostración (sección 13.4). Para enviarlo en el momento, sin esperar a las 6:00:

```bash
$ php artisan sesiones:avisar-formato-intramural
```

## 8.3 Ver la cola

Los correos esperan en la tabla `jobs` de la base. Para saber cuántos hay en espera:

```bash
$ psql -h 172.18.222.232 -U testlab -d laboratorio -c "select count(*) from jobs;"
```

Normalmente es `0` o un número que baja en un minuto. Si sube y no baja, el trabajador no está corriendo: ver «No salen los correos» en el capítulo 14.

## 8.4 Trabajos fallidos

Un correo que falla tres veces seguidas pasa a la tabla `failed_jobs`.

```bash
$ php artisan queue:failed                 # lista los fallidos con su error
$ php artisan queue:retry all              # los vuelve a intentar todos
$ php artisan queue:retry <id>             # vuelve a intentar uno
$ php artisan queue:forget <id>            # descarta uno
$ php artisan queue:flush                  # descarta todos
```

Antes de reintentar, corrija la causa (casi siempre la cuenta de correo, capítulo 9). Si los reintenta sin corregir, vuelven a fallar.

# 9. Correo saliente

## 9.1 Qué correos envía la plataforma

Solicitud aprobada, rechazada, sala asignada, sesión reprogramada, sustitución de docente, aviso de formato intramural, enlace para elegir o recuperar la contraseña, aviso de contraseña cambiada y aviso de sincronización detenida. Todos salen **por la cola**: sin el `cron` no se envían.

## 9.2 Configuración actual

Hoy el correo sale por SMTP de Gmail, con la **cuenta personal del practicante** y una contraseña de aplicación de Google. Funciona, pero es una solución provisional: si esa cuenta cambia la contraseña de aplicación o se cierra, los correos dejan de salir. **Hay que pasarlo a una cuenta institucional** (sección 9.3).

Las variables están en el `.env`:

```ini
MAIL_MAILER=smtp
MAIL_SCHEME=null
MAIL_HOST=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=<cuenta>@gmail.com
MAIL_PASSWORD=<contraseña de aplicación de 16 letras>
MAIL_FROM_ADDRESS=<cuenta>@gmail.com
MAIL_FROM_NAME="${APP_NAME}"
```

*Nota:* con Gmail, `MAIL_FROM_ADDRESS` debe ser la misma cuenta de `MAIL_USERNAME` (o un alias verificado de ella); si no, Google reescribe el remitente.

## 9.3 Cambiar a una cuenta institucional *no-reply*

Lo ideal es una cuenta del dominio de la universidad, por ejemplo `laboratorio.noreply@ufps.edu.co`, que pide el área de sistemas.

1. **Pedir la cuenta** al área de sistemas de la UFPS, con verificación en dos pasos activada.
2. **Crear una contraseña de aplicación** en esa cuenta (si el dominio está en Google Workspace: Cuenta de Google › Seguridad › Verificación en dos pasos › Contraseñas de aplicaciones). Si el administrador de Workspace las tiene deshabilitadas, se puede usar el *relay* SMTP de Workspace (`smtp-relay.gmail.com`) autorizando la IP del servidor; eso lo configura el administrador del dominio. Si el correo institucional no es de Google, pida a sistemas el servidor SMTP, el puerto y si usa STARTTLS (puerto 587) o TLS directo (puerto 465).
3. **Editar el `.env`** del servidor:

   ```ini
   MAIL_MAILER=smtp
   MAIL_HOST=smtp.gmail.com          # o el servidor que indique sistemas
   MAIL_PORT=587                     # 465 si es TLS directo
   MAIL_SCHEME=null                  # con 465, MAIL_SCHEME=smtps
   MAIL_USERNAME=laboratorio.noreply@ufps.edu.co
   MAIL_PASSWORD=<contraseña de aplicación>
   MAIL_FROM_ADDRESS=laboratorio.noreply@ufps.edu.co
   MAIL_FROM_NAME="Laboratorio de Simulación Clínica"
   ```

4. **Recargar** la configuración:

   ```bash
   $ php artisan optimize
   $ php artisan queue:restart
   ```

5. **Probar** que sale cada correo, a un buzón suyo:

   ```bash
   $ php artisan correos:muestra <su-correo>
   ```

   Envía en el momento, sin pasar por la cola, una muestra de cada correo con datos inventados. Si alguno falla, dice cuál y por qué.

6. **Revocar** la contraseña de aplicación de la cuenta personal anterior, para que no quede activa.

**Resultado esperado:** llegan las muestras con el remitente nuevo y `php artisan queue:failed` sigue vacío.

*Nota:* una cuenta personal de Gmail admite unos 500 destinatarios al día, y una de Google Workspace unos 2 000. Con los ~850 usuarios de la plataforma no se alcanza ese tope en un día normal.

## 9.4 Apagar el envío sin perder los correos

Si hay que detener el envío (por ejemplo, la cuenta fue bloqueada), ponga `MAIL_MAILER=log` y recargue (`php artisan optimize` y `php artisan queue:restart`). Los correos se escriben en el registro de la aplicación en lugar de enviarse. Los enlaces de recuperación de contraseña quedan ahí, y un administrador puede entregarlos a mano.

# 10. Copias de seguridad y restauración

## 10.1 Qué hay que respaldar

| Qué | Dónde | Cómo |
|---|---|---|
| Base de datos | PostgreSQL en `172.18.222.232` | `pg_dump` (lo hace `nativo.sh copia`) |
| Archivos subidos | `storage/app/public` y `storage/app/private` | `tar` (lo hace `nativo.sh copia`) |
| El `.env` | `/var/www/laboratorio/.env` | A mano, una vez y cada vez que cambie |

*Importante:* **guarde el `.env` aparte, en un lugar seguro** (el gestor de contraseñas o una carpeta cifrada del área de sistemas). Sin la `APP_KEY` que contiene, los documentos cifrados de una copia no se pueden leer.

## 10.2 Estado actual

La copia del lado del servidor de base de datos (`172.18.222.232`) quedó pendiente: el ingeniero aceptó programarla. Mientras tanto, la aplicación trae su propia copia. Para saber si está activa:

```bash
$ grep -E '^(DIRECTORIO_COPIAS|COPIAS_RETENCION_DIAS)=' .env
$ crontab -l | grep copia
```

Si `DIRECTORIO_COPIAS` está vacío, **no se están haciendo copias**.

## 10.3 Activar la copia diaria

1. Elija una carpeta del usuario `deploy_dev`, fuera de `/var/www` (las copias tienen datos personales, Ley 1581 de 2012):

   ```ini
   DIRECTORIO_COPIAS=/home/deploy_dev/copias
   COPIAS_RETENCION_DIAS=14
   ```

2. Compruebe que existe `pg_dump`: `pg_dump --version`. Si no, el administrador instala `postgresql-client` (con `sudo`). La versión de `pg_dump` debe ser igual o mayor que la del servidor PostgreSQL; si no, la copia falla con *server version mismatch*.
3. Haga una copia a mano para probar:

   ```bash
   $ ./nativo.sh copia
   ```

   Al final dice `Copia terminada: /home/deploy_dev/copias/AAAA-MM-DD_HHMM (tamaño)`.

4. Actualice el `cron` para que la copia corra todas las noches a las 2:30 a. m.:

   ```bash
   $ ./nativo.sh cron
   ```

Cada copia es una carpeta `AAAA-MM-DD_HHMM/` con:

| Archivo | Contenido |
|---|---|
| `base-de-datos.dump` | La base completa, formato `pg_dump --format=custom` |
| `archivos-publicos.tar.gz` | `storage/app/public` |
| `archivos-privados.tar.gz` | `storage/app/private` |
| `SHA256SUMS` | Sumas para comprobar que no se dañaron |

Las de más de `COPIAS_RETENCION_DIAS` días se borran solas.

## 10.4 Sacar las copias del servidor

Una copia que solo está en el mismo servidor no protege si el servidor se daña. Recomendación: que el área de sistemas copie la carpeta a otro equipo al menos una vez por semana, por ejemplo desde el equipo de respaldo:

```bash
rsync -a deploy_dev@172.18.223.17:/home/deploy_dev/copias/ /respaldo/laboratorio/
```

Y, del lado de la base, una copia propia programada en `172.18.222.232` (por ejemplo, `pg_dump` desde el `cron` del usuario `postgres`), que no dependa del servidor de aplicación.

## 10.5 Comprobar una copia

```bash
$ cd /home/deploy_dev/copias/<AAAA-MM-DD_HHMM>
$ sha256sum -c SHA256SUMS                       # los tres deben decir «La suma coincide» (OK)
$ pg_restore --list base-de-datos.dump | head   # debe listar tablas
```

Una vez al semestre, restaure una copia en una base de prueba (sección 10.6 apuntando a otra base) para confirmar que sirve. Una copia que nunca se probó no es una copia.

## 10.6 Restaurar

*Importante:* restaurar **reemplaza** la base y los archivos actuales por los de la copia. Todo lo registrado después de la copia se pierde. Antes de empezar, haga una copia del estado actual (`./nativo.sh copia`), aunque esté dañado.

1. Ponga la plataforma en mantenimiento y detenga la cola:

   ```bash
   $ cd /var/www/laboratorio
   $ php artisan down --retry=60
   $ crontab -l > ~/crontab-respaldo.txt && crontab -r
   $ php artisan queue:restart
   ```

2. Restaure la base (pide la contraseña de `testlab`):

   ```bash
   $ C=/home/deploy_dev/copias/<AAAA-MM-DD_HHMM>
   $ pg_restore --no-owner --clean --if-exists \
       -h 172.18.222.232 -U testlab -d laboratorio "$C/base-de-datos.dump"
   ```

   Algunos avisos sobre objetos que no existían son normales. Un error de permisos significa que `testlab` no es dueño de las tablas: lo resuelve el administrador de la base.

3. Restaure los archivos:

   ```bash
   $ tar -xzf "$C/archivos-publicos.tar.gz" -C storage/app/public
   $ tar -xzf "$C/archivos-privados.tar.gz" -C storage/app/private
   ```

4. Si la copia es de una versión anterior del código, aplique las migraciones pendientes y recargue:

   ```bash
   $ php artisan migrate --force
   $ php artisan optimize
   ```

5. Vuelva a poner el `cron` y abra la plataforma:

   ```bash
   $ crontab ~/crontab-respaldo.txt
   $ php artisan up
   $ ./nativo.sh verificar
   ```

**Resultado esperado:** `Todo en orden`, y al entrar se ven los datos de la fecha de la copia.

Si lo que se perdió es **el servidor completo**, primero se instala de nuevo con el manual técnico de instalación, se pone el `.env` guardado (con la misma `APP_KEY`) y después se siguen los pasos de esta sección.

# 11. Dominio, `https` y entrada con Google

Hoy se entra por túnel porque el servidor no tiene dominio ni certificado. Cuando el área de sistemas asigne el dominio (por ejemplo, `laboratorio.ufps.edu.co`), estos son los cambios.

## 11.1 Si el `https` lo termina un proxy de la universidad

Es lo más común: el proxy recibe `https://laboratorio.ufps.edu.co` y reenvía al servidor por `http`.

1. En el proxy, apunte el dominio a `http://172.18.223.17:80` y reenvíe las cabeceras `Host`, `X-Forwarded-For`, `X-Forwarded-Proto` y `X-Forwarded-Port`.
2. En nginx del servidor (con `sudo`), cambie `server_name _;` por `server_name laboratorio.ufps.edu.co;` y recargue: `nginx -t && systemctl reload nginx`.
3. En el `.env`:

   ```ini
   APP_URL=https://laboratorio.ufps.edu.co
   SESSION_SECURE_COOKIE=true
   PROXIES_DE_CONFIANZA=<IP del proxy>
   ```

4. Recargue: `php artisan optimize` y `php artisan queue:restart`.

## 11.2 Si el `https` se termina en el mismo servidor

1. El administrador instala el certificado (por ejemplo, con `certbot --nginx -d laboratorio.ufps.edu.co`, o el certificado institucional) y deja que nginx redirija `http` a `https`.
2. Agregue en el bloque `server` de nginx (dentro del de `443`) el mismo contenido del sitio actual (`root`, `location`, `client_max_body_size 36M`, etc.).
3. En el `.env`: `APP_URL=https://laboratorio.ufps.edu.co`, `SESSION_SECURE_COOKIE=true` y `PROXIES_DE_CONFIANZA` vacío.
4. Recargue: `php artisan optimize` y `php artisan queue:restart`.

## 11.3 Comprobar

- `https://laboratorio.ufps.edu.co` abre con estilos y candado.
- Se puede entrar y la sesión se mantiene al cambiar de página.
- Un correo de recuperación de contraseña trae un enlace que empieza por `https://laboratorio.ufps.edu.co`.
- `./nativo.sh verificar` termina en `Todo en orden`.

Si al entrar vuelve a pedir la sesión en cada clic, la cookie segura no está viajando: revise `PROXIES_DE_CONFIANZA` y que el proxy envíe `X-Forwarded-Proto: https`.

Desde ese momento ya no hace falta el túnel.

## 11.4 Activar la entrada con Google (opcional)

Google exige `https` y un dominio: no se puede antes de 11.1 o 11.2.

1. En Google Cloud Console de la universidad, cree un ID de cliente OAuth de tipo «Aplicación web» con este URI de redireccionamiento autorizado: `https://laboratorio.ufps.edu.co/acceso/google/volver`.
2. En el `.env`:

   ```ini
   GOOGLE_CLIENT_ID=<id del cliente>
   GOOGLE_CLIENT_SECRET=<secreto>
   GOOGLE_DOMINIO_INSTITUCIONAL=ufps.edu.co
   ```

3. Recargue con `php artisan optimize`.

En la pantalla de entrada aparece el botón de Google. Solo entran cuentas del dominio indicado que ya existan en la plataforma; Google no crea cuentas nuevas. La entrada con correo y contraseña sigue funcionando.

# 12. Acceso de administrador

| Situación | Qué hacer |
|---|---|
| Un ADMIN olvidó la contraseña y el correo funciona | En `/acceso`, **¿Olvidaste tu contraseña?**: llega un enlace para elegir una nueva. |
| El correo no funciona | `php artisan usuarios:contrasena <correo>` la pide sin mostrarla; con `--generar` inventa una y la muestra una sola vez. |
| Una persona nueva debe ser ADMIN | Otro ADMIN se lo asigna en **Usuarios y roles**, o desde la consola: `./nativo.sh administrador <correo> "Nombre Apellido"`. |
| No queda ningún ADMIN que pueda entrar | `./nativo.sh administrador <correo> "Nombre Apellido"` y después `php artisan usuarios:contrasena <correo>`. |
| Una cuenta dice que está deshabilitada | La vuelve a habilitar otro ADMIN en **Usuarios y roles**. |

La sesión se cierra tras 60 minutos sin actividad y, en todo caso, a las 24 horas. Más de 5 intentos por minuto, o más de 20 en 15 minutos contra la misma cuenta, bloquean la entrada por un rato; no hay que hacer nada: la pantalla dice cuántos segundos esperar.

Hoy los ADMIN son Kevin David Zorro Hernández y el Ing. Arturo Zambrano Contreras. El Ing. Zambrano todavía no ha fijado su contraseña: lo puede hacer con **¿Olvidaste tu contraseña?** (o con `usuarios:contrasena` desde la consola).

# 13. Tareas periódicas

## 13.1 A diario (o al recibir un reporte)

- Revisar que llegó el correo de las 6:00 a. m. cuando corresponde, o que no hay correos fallidos (`php artisan queue:failed`).
- Revisar que existe la copia de la noche (capítulo 10).

## 13.2 Cada semana

- `./nativo.sh verificar`.
- Revisar errores en `storage/logs/` de los últimos días.
- Copiar las copias de seguridad fuera del servidor (sección 10.4).
- Revisar espacio en disco: `df -h /var/www /home` y el tamaño de `storage/`: `du -sh storage/*`.

## 13.3 Cada mes

- Aplicar las actualizaciones de seguridad del sistema operativo (con `sudo`: `apt update && apt upgrade`), incluidas las de PHP 8.3. Después, `systemctl restart php8.3-fpm` y revisión del capítulo 5.
- Revisar si hay versiones nuevas del código en GitHub y, si las hay, actualizar con `./nativo.sh actualizar` (hace una copia antes de migrar). El procedimiento completo y cómo volver atrás están en el manual técnico de instalación.

## 13.4 Al empezar a usar datos reales

Mientras se pruebe la plataforma existen **datos de demostración** (cuentas, materias, salas y solicitudes con la marca `DEMO-` o `[Demo]`). Antes de cargar usuarios y datos reales, bórrelos:

```bash
$ php artisan demo:preparar --limpiar --en-produccion
```

Borra solo lo de la demostración. Si una cuenta de prueba llegó a actuar sobre un dato real, no se borra: queda deshabilitada, y el comando lo dice.

## 13.5 Cada semestre

- Probar una restauración en una base de prueba (sección 10.5).
- Revisar quién tiene el rol de ADMIN y los demás roles con permisos amplios, y revocar los que ya no correspondan.
- Revisar que la cuenta de correo saliente siga activa y que su contraseña de aplicación no haya sido revocada.

# 14. Si pasa X, haga Y

## 14.1 La plataforma no abre

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| El navegador no conecta | Túnel cerrado, servidor apagado o nginx detenido | Abrir el túnel (4.2). Desde el servidor, `curl -I http://localhost/`. Si falla, `systemctl status nginx` y reiniciar (6.2). |
| `502 Bad Gateway` | PHP-FPM detenido o colgado | `systemctl restart php8.3-fpm`. Ver `/var/log/php8.3-fpm.log`. |
| `500` o «Server Error» | Error de la aplicación | Leer el último error en `storage/logs/laravel-<fecha>.log` (capítulo 7). Las causas más comunes están abajo. |
| «En mantenimiento» que no se quita | Una actualización falló a la mitad | Ver la salida de `./nativo.sh actualizar`, corregir y repetir con `--sin-git`; o `php artisan up` si todo está bien. |
| La página sale sin estilos, solo texto | Se entró por una dirección distinta de `APP_URL` | Entrar por la dirección de `APP_URL`, o cambiar `APP_URL` y correr `php artisan optimize`. |
| `419 Page Expired` al enviar un formulario | La sesión venció, o dos cuentas en el mismo navegador | Recargar la página y volver a entrar. Para varias cuentas a la vez, usar navegadores o perfiles distintos. |
| Pide iniciar sesión en cada clic | `SESSION_SECURE_COOKIE=true` sin `https`, o proxy mal configurado | Con `http`, dejar `SESSION_SECURE_COOKIE=false`. Con `https`, revisar `PROXIES_DE_CONFIANZA` (11.3). |

## 14.2 Base de datos

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| `SQLSTATE[08006]` o *could not connect to server* | Servidor `172.18.222.232` caído, firewall o `pg_hba.conf` | Probar `psql -h 172.18.222.232 -U testlab -d laboratorio`. Si no conecta, escalar al administrador de la base. |
| *password authentication failed* | La contraseña de `testlab` cambió | Poner la nueva en `DB_PASSWORD` del `.env` y `php artisan optimize`. |
| *permission denied for table* | `testlab` perdió permisos o no es dueño | Escalar al administrador de la base. |
| La plataforma va muy lenta | Base sin espacio o con mucha carga | Revisar el servidor de la base; revisar el tamaño de las tablas `jobs`, `sessions` y `cache`. |

## 14.3 Correo

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| No sale ningún correo | El `cron` no está o el trabajador no corre | `crontab -l` debe mostrar el bloque `# laboratorio (nativo.sh)`; si no, `./nativo.sh cron`. Ver si hay correos en `jobs` (8.3). |
| Hay correos en `failed_jobs` | La cuenta SMTP rechazó el envío | `php artisan queue:failed` muestra el error. Corregir la cuenta (capítulo 9) y `php artisan queue:retry all`. |
| *Username and Password not accepted* | Se revocó la contraseña de aplicación o cambió la de la cuenta | Crear una contraseña de aplicación nueva, ponerla en `MAIL_PASSWORD`, `php artisan optimize` y `php artisan queue:restart`. |
| *Connection could not be established* | Puerto bloqueado o servidor SMTP equivocado | Desde el servidor: `nc -vz smtp.gmail.com 587`. Si no conecta, pedir a sistemas que abra la salida. |
| Llegan a spam | Remitente personal o sin SPF/DKIM | Pasar a la cuenta institucional (9.3). |
| Los enlaces de los correos apuntan a `localhost:8080` | `APP_URL` aún es la del túnel | Es lo esperado mientras se use el túnel. Se arregla al pasar al dominio (capítulo 11). |
| El aviso de formato intramural llega todos los días | Los datos de demostración lo provocan | Borrar la demostración (13.4). |

## 14.4 Archivos y permisos

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| Error al subir una imagen | `storage/` no escribible o falta `public/storage` | `./nativo.sh verificar`; si falta el enlace, `php artisan storage:link`. |
| Error al subir un video | Tope de tamaño | `client_max_body_size 36M` en nginx; `public/.user.ini` tarda hasta 5 minutos en leerse. |
| *Permission denied* en `storage/logs` | Un archivo lo creó `www-data` y el `cron` no puede escribirlo (o al revés) | `./nativo.sh actualizar --sin-git` reajusta los permisos. Si persiste, que el administrador agregue `deploy_dev` al grupo `www-data` (3.3). |
| Disco lleno | Copias, registros o videos | `df -h`, `du -sh storage/* /home/deploy_dev/copias`. Bajar `COPIAS_RETENCION_DIAS` o sacar copias del servidor. |

## 14.5 Actualizaciones y configuración

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| Cambié el `.env` y no pasa nada | La configuración está en caché | `php artisan optimize` y `php artisan queue:restart`. |
| `git pull` falla en `./nativo.sh actualizar` | Hay cambios hechos a mano en el servidor | `git status` para verlos. No los borre sin saber qué son: consulte a quien mantiene el código. |
| `composer` o `npm` fallan al actualizar | Sin salida a internet o paquete no disponible | Comprobar la salida a internet del servidor; reintentar. La plataforma queda en mantenimiento hasta que termine bien. |
| La copia falla con *server version mismatch* | `pg_dump` más viejo que el servidor de base | Instalar el `postgresql-client` de la misma versión del servidor (`sudo`). |

## 14.6 Usuarios

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| Nadie puede entrar como ADMIN | Contraseña olvidada o cuenta deshabilitada | Capítulo 12. |
| «Demasiados intentos» | Más de 5 intentos por minuto o 20 en 15 minutos | Esperar el tiempo que indica la pantalla. |
| No llega el correo de recuperación | Correo caído o en spam | Revisar spam; si no llega, capítulo 14.3, o fijar la contraseña desde la consola (capítulo 12). |

# 15. Escalamiento y contacto

| Nivel | Quién | Qué atiende |
|---|---|---|
| 1 | Administrador de la plataforma (rol ADMIN) en el laboratorio | Dudas de uso, cuentas, roles, contraseñas desde la pantalla. |
| 2 | Área de sistemas de la UFPS (administrador del servidor) | Todo lo de este manual: servidor, servicios, correo, copias, dominio y `https`. |
| 3 | Quien mantenga el código | Errores del software o cambios en la plataforma. Documentación técnica en `README.md`, `CLAUDE.md` y `docs/` del repositorio. |

Al reportar un incidente use la plantilla del Anexo C. **Nunca envíe contraseñas** por correo ni chat.

## Pendientes conocidos al cierre de la práctica

| Pendiente | Depende de | Efecto mientras tanto |
|---|---|---|
| Dominio con `https` | Área de sistemas de la UFPS | Se entra por túnel; no hay entrada con Google. |
| Acceso a los datos institucionales (estudiantes y docentes) | Área de sistemas de la UFPS | La sincronización está apagada; las cuentas se crean a mano. |
| Copia de seguridad programada en el servidor de la base | Ing. Arturo Zambrano Contreras (aceptó programarla) | Solo la copia de la aplicación, si está activada (capítulo 10). |
| Cuenta de correo institucional *no-reply* | Área de sistemas de la UFPS | El correo sale por una cuenta personal (capítulo 9). |

# Anexo A. Referencia rápida de comandos

Desde `/var/www/laboratorio`, como `deploy_dev`:

| Para… | Comando |
|---|---|
| Revisar todo | `./nativo.sh verificar` |
| Actualizar a la última versión de GitHub | `./nativo.sh actualizar` |
| Recargar después de cambiar el `.env` | `php artisan optimize && php artisan queue:restart` |
| Poner o quitar mantenimiento | `php artisan down --retry=60` / `php artisan up` |
| Reinstalar el `cron` | `./nativo.sh cron` |
| Reiniciar la cola de correos | `php artisan queue:restart` |
| Ver o reintentar correos fallidos | `php artisan queue:failed` / `php artisan queue:retry all` |
| Probar el correo | `php artisan correos:muestra <correo>` |
| Enviar ya el aviso de formato intramural | `php artisan sesiones:avisar-formato-intramural` |
| Hacer una copia | `./nativo.sh copia` |
| Nombrar un ADMIN | `./nativo.sh administrador <correo> "Nombre Apellido"` |
| Fijar una contraseña | `php artisan usuarios:contrasena <correo>` (o `--generar`) |
| Borrar los datos de demostración | `php artisan demo:preparar --limpiar --en-produccion` |
| Ver el último error | `tail -n 50 storage/logs/laravel-$(date +%F).log` |
| Ver las tareas programadas | `php artisan schedule:list` |

Con `sudo` (área de sistemas):

| Para… | Comando |
|---|---|
| Estado de los servicios | `systemctl status nginx php8.3-fpm` |
| Reiniciar PHP-FPM | `systemctl restart php8.3-fpm` |
| Recargar nginx | `nginx -t && systemctl reload nginx` |
| Errores de nginx | `tail -n 50 /var/log/nginx/error.log` |

# Anexo B. Variables del `.env` que se tocan en la operación

| Variable | Valores | Después de cambiarla |
|---|---|---|
| `APP_URL` | Dirección de entrada, sin `/` final | `php artisan optimize` |
| `APP_DEBUG` | Siempre `false` | `php artisan optimize` |
| `LOG_LEVEL` | `warning` (normal) o `debug` (solo para investigar) | `php artisan optimize` |
| `DB_PASSWORD` | Contraseña de `testlab` | `php artisan optimize` y `queue:restart` |
| `MAIL_MAILER` | `smtp` o `log` | `php artisan optimize` y `queue:restart` |
| `MAIL_HOST`, `MAIL_PORT`, `MAIL_SCHEME` | Servidor SMTP; `587` con `null`, o `465` con `smtps` | ídem |
| `MAIL_USERNAME`, `MAIL_PASSWORD` | Cuenta y contraseña de aplicación | ídem |
| `MAIL_FROM_ADDRESS`, `MAIL_FROM_NAME` | Remitente que ven los usuarios | ídem |
| `SESSION_SECURE_COOKIE` | `false` con `http`, `true` con `https` | `php artisan optimize` |
| `PROXIES_DE_CONFIANZA` | IP del proxy que termina el `https` | `php artisan optimize` |
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GOOGLE_DOMINIO_INSTITUCIONAL` | Entrada con Google | `php artisan optimize` |
| `DIRECTORIO_COPIAS`, `COPIAS_RETENCION_DIAS` | Carpeta y días de copias | `./nativo.sh cron` |
| `SINCRONIZACION_PROGRAMADA` | `false` hasta tener los datos institucionales | `php artisan optimize` |

`APP_KEY` no se cambia nunca.

# Anexo C. Plantilla de reporte de incidente

```
Fecha y hora en que empezó:
Quién lo reportó y con qué rol:
Qué no funciona (lo que ve el usuario, mensaje exacto):
¿Afecta a todos o a una persona?:
Qué se revisó (capítulo 5) y qué salió:
Error en storage/logs (primeras líneas, sin datos personales):
Qué se hizo para resolverlo:
Fecha y hora en que quedó resuelto:
Qué hay que hacer para que no se repita:
```

Guarde los reportes: sirven para ver si un problema se repite y para quien mantenga el código.

# Glosario

| Término | Significado |
|---|---|
| `artisan` | Herramienta de consola de Laravel. Se corre con `php artisan <comando>`. |
| Caché de configuración | Copia del `.env` que la aplicación guarda para no leerlo en cada petición. Se renueva con `php artisan optimize`. |
| Cola (*queue*) | Lista de tareas que se hacen en segundo plano, aquí los correos. |
| `cron` | Programador de tareas de Linux. |
| `.env` | Archivo de configuración del servidor con las contraseñas. |
| Migración | Cambio en la estructura de la base que viene con una versión del código. |
| nginx | Servidor web que recibe las peticiones del navegador. |
| PHP-FPM | Proceso que ejecuta el código PHP de la plataforma. |
| Programador (*scheduler*) | Parte de Laravel que lanza tareas a una hora (el aviso de las 6:00 a. m.). |
| Túnel SSH | Conexión cifrada que lleva un puerto del servidor al computador de quien la abre. |
| Trabajador (*worker*) | Proceso que toma tareas de la cola y las ejecuta. |

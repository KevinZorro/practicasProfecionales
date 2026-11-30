---
title: "Manual técnico de instalación y despliegue"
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
| Título | Manual técnico de instalación y despliegue |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.0 |
| Versión del software descrita | Rama principal (`main`) del repositorio a 30 de noviembre de 2026 |
| Público | Administrador del servidor y quien mantenga la plataforma |
| Autor | Kevin David Zorro Hernández, practicante de Ingeniería de Sistemas |
| Revisión | Ing. Arturo Zambrano Contreras, jefe inmediato |
| Normas de referencia | ISO/IEC/IEEE 26514:2022 (diseño y desarrollo de información para usuarios), ISO/IEC/IEEE 26511 y 26512 |

## Control de versiones

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 1.0 | 30/11/2026 | Kevin David Zorro Hernández | Primera versión, escrita a partir de `nativo.sh`, `.env.nativo.example` y la instalación del servidor sandbox. |

## Cómo mantener este manual al día

La fuente de este manual es `docs/manual-instalacion-despliegue/manual-de-instalacion-y-despliegue.md` en el repositorio; el Word y el PDF se generan a partir de ella. Si cambia `nativo.sh`, una variable del `.env`, la configuración de nginx o el servidor, actualice la sección correspondiente, suba la versión y anote el cambio en la tabla anterior.

## Documentos relacionados

| Documento | Dónde está | Para qué |
|---|---|---|
| Manual de usuario del administrador | `docs/manual-administrador/` | Uso de la plataforma con el rol ADMIN. |
| Guía corta del despliegue nativo | `docs/despliegue-nativo.md` | Resumen técnico de este manual, pensado para desarrolladores. |
| Decisión de arquitectura 0010 | `docs/decisions/0010-despliegue-nativo-sin-docker.md` | Por qué el servidor corre sin Docker y qué consecuencias tiene. |
| Decisión de arquitectura 0006 | `docs/decisions/0006-https-en-el-proxy-de-la-universidad.md` | Cómo se pondrá `https` cuando haya dominio. |
| Instalación con Docker | `docs/instalacion-en-el-servidor.md` | El otro camino, para un servidor que sí permita Docker. No se usa en el sandbox. |

# 1. Introducción

## 1.1 Propósito

Este manual explica cómo instalar la plataforma del Laboratorio de Simulación Clínica en un servidor Debian sin Docker, cómo publicar una versión nueva, cómo volver a una versión anterior si algo sale mal y cómo comprobar que todo quedó funcionando. Está escrito para que el área de sistemas pueda hacer todo esto **sin depender de quien desarrolló la plataforma**.

## 1.2 Alcance

El manual cubre:

- La arquitectura del despliegue: qué corre dónde y cómo se comunican las piezas.
- Lo que el administrador del servidor tiene que dejar listo con `sudo` (paquetes, nginx, permisos, base de datos).
- La instalación desde cero con el script `nativo.sh`.
- El archivo de configuración `.env`, variable por variable.
- La actualización a una versión nueva desde GitHub y las migraciones de la base de datos.
- La vuelta a una versión anterior (*rollback*).
- La verificación después de instalar o actualizar.
- Los problemas más comunes del despliegue y su solución.

No cubre la operación diaria (reiniciar servicios, revisar registros, copias de seguridad programadas, correo saliente), que está en el *Manual de operación y soporte*, ni el uso de la plataforma, que está en los manuales de usuario.

## 1.3 Público objetivo

El administrador del servidor de la UFPS y cualquier persona que herede el mantenimiento de la plataforma. Se asume que sabe usar una terminal de Linux por SSH, editar archivos de texto (`nano`, `vim`) y leer un error de PHP. **No** se asume que conozca Laravel: cada comando de Laravel que aparece se explica.

## 1.4 Cómo está organizado

| Capítulo | Contenido |
|---|---|
| 2. Convenciones | Cómo leer los comandos y los avisos. |
| 3. Arquitectura del despliegue | Las piezas, dónde están y quién las corre. |
| 4. Preparar el servidor | Lo que se hace una sola vez con `sudo`. |
| 5. Instalar desde cero | De un servidor limpio a la plataforma funcionando. |
| 6. El archivo `.env` | Qué significa cada variable y cuál cambiar en cada caso. |
| 7. Acceso mientras no hay dominio | El túnel SSH y la dirección `APP_URL`. |
| 8. Actualizar a una versión nueva | Publicar cambios desde GitHub. |
| 9. Migraciones de la base de datos | Qué son, cómo se aplican y cómo se revisan. |
| 10. Volver a una versión anterior | Qué hacer si una actualización sale mal. |
| 11. Verificar la instalación | Comprobaciones automáticas y manuales. |
| 12. Problemas comunes | Síntoma, causa y solución. |
| 13. Cuando haya dominio y `https` | Los cambios que quedan pendientes. |
| 14. Glosario | Términos técnicos usados. |
| 15. Soporte y contacto | A quién acudir. |
| Anexos | Referencia de `nativo.sh`, nginx completo y listas de chequeo. |

# 2. Convenciones del manual

| Convención | Significado |
|---|---|
| `texto así` | Un comando, archivo, carpeta o variable, escrito exactamente como va. |
| `<algo>` | Un valor que usted reemplaza, por ejemplo `<contraseña>`. No escriba los signos `<` `>`. |
| `$ comando` | Un comando que se escribe en la terminal, sin el `$`. |
| `# comando` | Un comando que necesita `sudo` (lo hace el administrador del servidor). |
| **Importante** | Algo que, si se omite, rompe la plataforma o pierde datos. |
| **Nota** | Información útil que no es obligatoria. |

Salvo que se diga otra cosa, los comandos se ejecutan **como el usuario `deploy_dev`** y **desde la carpeta de la aplicación**:

```bash
cd /var/www/laboratorio
```

`nativo.sh` imprime cada orden que cambia algo antes de ejecutarla, precedida de `$`. Así se ve qué hizo y se puede repetir a mano. Las líneas que marca con `[ok]` están bien, las de `[aviso]` conviene revisarlas y las de `[mal]` hay que corregirlas.

# 3. Arquitectura del despliegue

## 3.1 Las piezas

```
 Navegador
    │  http por túnel SSH (con dominio: https por el proxy UFPS)
    ▼
 nginx  ── sirve /build (estilos y JS) y /storage (imágenes) directamente
    │  FastCGI, socket /run/php/php8.3-fpm.sock
    ▼
 PHP 8.3-FPM (usuario www-data) ── código en /var/www/laboratorio
    │  puerto 5432
    ▼
 PostgreSQL en 172.18.222.232 (base laboratorio, usuario testlab)

 cron de deploy_dev ── cada minuto: cola (correos) y programador (avisos)
                    └─ 02:30: copia de seguridad (si está configurada)
 Correo saliente ── SMTP (hoy smtp.gmail.com) desde la cola
```

## 3.2 Dónde está cada cosa

| Pieza | Dónde | Quién la corre |
|---|---|---|
| Servidor de la aplicación | `labSCPreApp`, IP `172.18.223.17` (también `172.18.222.233`), Debian 13 | — |
| Código de la aplicación | `/var/www/laboratorio` (clon del repositorio de GitHub) | Dueño: `deploy_dev` |
| Servidor web | nginx del sistema, raíz `/var/www/laboratorio/public` | `root` / `www-data` |
| PHP | PHP 8.3-FPM del sistema | `www-data` |
| Base de datos | PostgreSQL en `172.18.222.232`, base `laboratorio`, usuario `testlab` | Otra máquina |
| Configuración | `/var/www/laboratorio/.env` (no está en GitHub) | `deploy_dev` |
| Archivos que suben los usuarios | `storage/app/public` (imágenes y videos de la portada) y `storage/app/private` (formatos de confidencialidad firmados) | Escribe `www-data` |
| Registros de la aplicación | `storage/logs/laravel-AAAA-MM-DD.log` (se guardan 14 días) | — |
| Tareas en segundo plano | `crontab` de `deploy_dev` | `deploy_dev` |
| Repositorio | `https://github.com/KevinZorro/practicasProfecionales`, rama `main` | — |

## 3.3 Por qué sin Docker

El repositorio trae también una instalación con Docker (`produccion.sh` y `docker-compose.produccion.yml`), que se usa en desarrollo y en las pruebas automáticas. En el servidor de la universidad **no se permite Docker**, así que se usa la instalación nativa: los paquetes del sistema y el script `nativo.sh`, que no necesita `sudo` (decisión de arquitectura 0010). No mezcle los dos caminos en el mismo servidor: en el sandbox **no** use `produccion.sh` ni `docker compose`.

## 3.4 Dos usuarios del sistema

- **`deploy_dev`**: es dueño del código, corre `nativo.sh`, `git`, `composer`, `npm` y el `cron`. No tiene `sudo`.
- **`www-data`**: es el usuario de PHP-FPM y nginx. Lee el código y escribe en `storage/` y `bootstrap/cache/`.

Como los dos escriben en `storage/`, los permisos importan. Lo recomendado está en la sección 4.3.

# 4. Preparar el servidor

Esta parte la hace **una sola vez** el administrador del servidor, con `sudo`. Todo lo demás lo hace `deploy_dev` sin privilegios.

## 4.1 Paquetes

| Qué | Para qué | Paquetes de Debian |
|---|---|---|
| PHP 8.3 (FPM y CLI), 8.3.36 o superior | Ejecutar la aplicación. 8.3.36 trae el parche de seguridad *PHP2Shell*. | `php8.3-fpm`, `php8.3-cli` |
| Extensiones de PHP | Base de datos, imágenes WebP, idioma, Excel, etc. | `php8.3-pgsql`, `php8.3-gd`, `php8.3-intl`, `php8.3-zip`, `php8.3-mbstring`, `php8.3-xml`, `php8.3-curl`, `php8.3-opcache` (`exif` y `pcntl` vienen con el paquete base) |
| Composer 2 | Instalar las dependencias de PHP. | `composer` |
| Node 22 y npm | Compilar los estilos y el JavaScript (Vite). | `nodejs`, `npm` (o el repositorio de NodeSource para la versión 22) |
| Cliente de PostgreSQL | `pg_dump` para copias y `psql` para pruebas. | `postgresql-client` |
| nginx | Servidor web. | `nginx` |
| cron y `flock` | Cola de correos y tareas programadas. | `cron`, `util-linux` |
| git y curl | Traer el código y la comprobación de `verificar`. | `git`, `curl` |

**Nota.** Debian 13 trae PHP 8.4 en sus repositorios oficiales. La plataforma está probada en 8.3 (las dependencias están fijadas a esa versión); si el servidor no la ofrece, se instala desde el repositorio de paquetes de PHP de Ondřej Surý (`packages.sury.org`). Con 8.4 `nativo.sh` avisa, pero no se ha probado.

Ejemplo (ajuste según el repositorio que use el servidor):

```bash
# apt install php8.3-fpm php8.3-cli php8.3-pgsql php8.3-gd php8.3-intl \
      php8.3-zip php8.3-mbstring php8.3-xml php8.3-curl php8.3-opcache \
      composer nodejs npm postgresql-client nginx cron git curl
```

## 4.2 nginx

Cree el sitio, por ejemplo `/etc/nginx/sites-available/laboratorio`, con la configuración del Anexo B; enlácelo en `sites-enabled`, compruebe y recargue:

```bash
# ln -s /etc/nginx/sites-available/laboratorio /etc/nginx/sites-enabled/
# nginx -t
# systemctl reload nginx
```

Tres valores no se pueden cambiar sin revisar la aplicación:

- `root /var/www/laboratorio/public;` debe apuntar a la carpeta `public`, nunca a la raíz del código (expondría el `.env`).
- `client_max_body_size 36M;` es el tope de subida de los videos de la portada. Si es menor, subir un video falla con error 413.
- `fastcgi_pass unix:/run/php/php8.3-fpm.sock;` debe ser el socket de PHP **8.3**.

## 4.3 Permisos

Lo recomendado es que `deploy_dev` pertenezca al grupo `www-data`:

```bash
# usermod -aG www-data deploy_dev
```

(El cambio se nota en la siguiente sesión SSH de `deploy_dev`.) Con eso `nativo.sh` comparte `storage/` y `bootstrap/cache/` por grupo y deja el `.env` con permiso `640`.

**Importante.** Hoy `deploy_dev` **no** está en el grupo `www-data`. En ese caso `nativo.sh` deja `storage/` y `bootstrap/cache/` escribibles por todos los usuarios del servidor y avisa de ello en cada ejecución. La configuración en caché, que incluye las contraseñas, queda legible por cualquier usuario del servidor. Sirve para un sandbox, **no para producción**.

## 4.4 Carpeta de la aplicación

```bash
# mkdir -p /var/www/laboratorio
# chown deploy_dev:deploy_dev /var/www/laboratorio
```

## 4.5 Base de datos

En la máquina de PostgreSQL (`172.18.222.232`):

- La base `laboratorio` y el usuario `testlab` deben existir, y `testlab` debe ser **dueño** de la base (crea las tablas).
- `pg_hba.conf` debe admitir conexiones desde la IP del servidor de la aplicación por el puerto 5432, y el firewall debe dejarlas pasar.

Prueba desde el servidor de la aplicación:

```bash
$ psql -h 172.18.222.232 -U testlab -d laboratorio -c 'select version();'
```

**Nota.** Para producción se recomienda separar el dueño de las tablas del usuario con el que entra la aplicación (sección 6.4).

## 4.6 Cron

`deploy_dev` debe poder usar `crontab` (que no esté en `/etc/cron.deny`). Si el administrador prefiere servicios de systemd en lugar del cron, la sección «Cola, programador y copias» de `docs/despliegue-nativo.md` trae las unidades.

# 5. Instalar desde cero

Tiempo estimado: 20 a 30 minutos, casi todo descargando dependencias. El servidor necesita salida a internet (GitHub, packagist.org y npmjs.com).

## 5.1 Traer el código

```bash
$ cd /var/www
$ git clone https://github.com/KevinZorro/practicasProfecionales.git laboratorio
$ cd /var/www/laboratorio
$ git checkout main
```

Si el repositorio es privado, se necesita una llave de despliegue (*deploy key*) de solo lectura agregada en GitHub, o un token, y clonar con la dirección SSH (`git@github.com:KevinZorro/practicasProfecionales.git`).

## 5.2 Crear el `.env`

```bash
$ ./nativo.sh configurar
```

Copia `.env.nativo.example` a `.env`, genera la clave de la aplicación (`APP_KEY`) y lista los valores que faltan por llenar (los que dicen `<...>`). Ábralo y complételos:

```bash
$ nano .env
```

Como mínimo: `APP_URL` y `DB_PASSWORD`. La sección 6 explica cada variable.

**Importante.** Guarde una copia del `.env` **fuera del servidor**, en un lugar seguro (por ejemplo, un gestor de contraseñas del área de sistemas). Si se pierde la `APP_KEY`, los números de documento de los usuarios, que están cifrados con ella, no se pueden recuperar.

## 5.3 Instalar

```bash
$ ./nativo.sh instalar
```

Hace, en este orden:

| Paso | Qué hace |
|---|---|
| Configurar | Revisa que el `.env` no tenga valores por llenar. |
| Requisitos | PHP 8.3 o superior, extensiones, WebP en GD, Composer, npm, `flock`. Si falta algo, se detiene y dice qué pedir. |
| `public/.user.ini` | Escribe los topes de subida (32 MB por archivo, 36 MB por petición) y apaga lo que mitiga *PHP2Shell*, sin tocar el `php.ini` del servidor. |
| Dependencias | `composer install --no-dev`, `npm ci` y `npm run build` (compila estilos y JavaScript en `public/build`). |
| Base de datos | Comprueba que conecta. Si no, se detiene. |
| Migraciones y roles | `php artisan migrate --force` (crea las tablas) y `db:seed --class=RolSeeder` (crea los seis roles). |
| Caché | `storage:link`, `php artisan optimize` (configuración, rutas, eventos y vistas en caché) y `queue:restart`. |
| Permisos | Ajusta `storage/`, `bootstrap/cache/` y el `.env` (sección 4.3). |
| Cron | Escribe en el `crontab` de `deploy_dev` la cola, el programador y la copia diaria. |

Se puede repetir sin miedo: no cambia los valores de un `.env` que ya existe ni borra datos.

## 5.4 Crear el primer administrador

La plataforma no permite registrarse: el primer administrador se crea desde la consola.

```bash
$ ./nativo.sh administrador <correo@ufps.edu.co> "<Nombre Apellido>"
$ php artisan usuarios:contrasena <correo@ufps.edu.co> --generar
```

El segundo comando inventa una contraseña segura y la muestra **una sola vez**: entréguela a la persona por un canal seguro. Sin `--generar`, la pide sin mostrarla en pantalla. La persona también puede elegirla con «¿La olvidaste?» en la pantalla de entrada, si el correo saliente ya está configurado.

## 5.5 Verificar

```bash
$ ./nativo.sh verificar
```

Debe terminar en «Todo en orden». La sección 11 explica cada comprobación.

## 5.6 Lista de chequeo

Al terminar, recorra la lista del Anexo C.

# 6. El archivo `.env`

El `.env` es la configuración del servidor: direcciones, contraseñas y opciones. **No está en GitHub ni debe estarlo.** Después de cambiarlo hay que volver a cargar la configuración en caché:

```bash
$ ./nativo.sh actualizar --sin-git     # o, más rápido: php artisan optimize
```

Mientras no haga esto, la plataforma sigue usando los valores anteriores.

## 6.1 Aplicación

| Variable | Valor en el sandbox | Qué hace |
|---|---|---|
| `APP_NAME` | `"Laboratorio de Simulación Clínica"` | Nombre que aparece en títulos y correos. |
| `APP_ENV` | `production` | Modo de la aplicación. **Siempre** `production` en un servidor. |
| `APP_KEY` | La genera `configurar` | Clave de cifrado. **No la cambie nunca**: se perderían los documentos cifrados y se cerrarían todas las sesiones. |
| `APP_DEBUG` | `false` | **Nunca** `true` en un servidor: mostraría trazas con rutas, consultas y datos. |
| `APP_TIMEZONE` | `America/Bogota` | Zona horaria. Las fechas se guardan en hora de Colombia; cambiarla desplaza los cortes por día. |
| `APP_URL` | `http://localhost:8080` (por el túnel, sección 7) | La dirección con la que se entra. De ella salen todos los enlaces, los estilos y los enlaces de los correos. La plataforma **solo se ve bien por esta dirección**. |
| `APP_LOCALE` | `es` | Idioma. |
| `PROXIES_DE_CONFIANZA` | vacío | IP del proxy que termine `https`, cuando lo haya (sección 13). |

## 6.2 Registros

| Variable | Valor | Qué hace |
|---|---|---|
| `LOG_CHANNEL` | `daily` | Un archivo por día en `storage/logs/`. |
| `LOG_LEVEL` | `warning` | Solo avisos y errores. `debug` llena el disco. |
| `LOG_DAILY_DAYS` | `14` | Días que se conservan. |
| `LOG_PERMISOS` | `0666` (sin grupo `www-data`) o `0664` (con grupo) | Permiso de los archivos de registro, que escriben PHP-FPM y el cron. |

## 6.3 Base de datos

| Variable | Valor en el sandbox | Qué hace |
|---|---|---|
| `DB_CONNECTION` | `pgsql` | Motor. No cambia. |
| `DB_HOST` | `172.18.222.232` | Máquina de PostgreSQL. |
| `DB_PORT` | `5432` | Puerto. |
| `DB_DATABASE` | `laboratorio` | Nombre de la base. |
| `DB_USERNAME` | `testlab` | Usuario con el que entra la aplicación. |
| `DB_PASSWORD` | `<contraseña>` | La entrega el área de sistemas. Solo va aquí. |
| `DB_DUENO_USUARIO` / `DB_DUENO_CONTRASENA` | vacíos | Opcional (sección 6.4). |

## 6.4 Un usuario o dos para la base

- **Un solo usuario (sandbox, hoy).** `DB_DUENO_USUARIO` vacío: `testlab` crea las tablas y la aplicación entra con él.
- **Dueño y usuario de la aplicación (recomendado para producción).** Llene `DB_DUENO_USUARIO` y `DB_DUENO_CONTRASENA` con un rol de PostgreSQL que tenga `CREATEROLE`. Las migraciones correrán con el dueño, y el comando `base:usuario-de-la-aplicacion` creará el usuario de `DB_USERNAME` con permiso solo para leer y escribir filas. Así, un fallo de seguridad en la aplicación no puede borrar tablas.

## 6.5 Sesión, cola y caché

| Variable | Valor | Qué hace |
|---|---|---|
| `SESSION_DRIVER` | `database` | Las sesiones viven en PostgreSQL. |
| `SESSION_LIFETIME` | `60` | Minutos sin actividad antes de cerrar la sesión. |
| `SESSION_SECURE_COOKIE` | `false` | `true` **solo** con `https`; con `http` nadie podría entrar. |
| `SESSION_ENCRYPT` | `true` | Cifra la sesión. |
| `QUEUE_CONNECTION` | `database` | La cola de correos vive en PostgreSQL. |
| `CACHE_STORE` | `database` | La caché vive en PostgreSQL. No hace falta Redis. |

## 6.6 Correo

| Variable | Qué hace |
|---|---|
| `MAIL_MAILER` | `smtp` para enviar; `log` deja los correos en el registro sin enviarlos (útil para pruebas). |
| `MAIL_HOST`, `MAIL_PORT`, `MAIL_SCHEME` | Servidor SMTP. Con Google: `smtp.gmail.com`, `587`. |
| `MAIL_USERNAME`, `MAIL_PASSWORD` | Cuenta y **contraseña de aplicación** (no la contraseña normal de la cuenta). |
| `MAIL_FROM_ADDRESS`, `MAIL_FROM_NAME` | Remitente que ven los destinatarios. |

**Nota.** Hoy los correos salen de una cuenta de Gmail personal del desarrollador, de forma provisional. Cambiarla por la cuenta institucional del laboratorio o una dirección *no-reply* es solo cambiar estas variables y correr `php artisan optimize`. El procedimiento está en el *Manual de operación y soporte*. Si alguien cambia la contraseña de la cuenta de correo, la contraseña de aplicación se anula y los correos dejan de salir hasta generar otra.

## 6.7 Entrada con Google

| Variable | Qué hace |
|---|---|
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | Credenciales de Google Cloud. Vacías, el botón de Google no aparece. |
| `GOOGLE_DOMINIO_INSTITUCIONAL` | Dominio permitido, por ejemplo `ufps.edu.co`. Vacío, en producción nadie entra con Google. |
| `ENTRADA_CON_CONTRASENA` | No viene en el ejemplo; por defecto está activa. `false` deja solo la entrada con Google. |

Google exige `https` y un dominio, así que hoy estas variables van vacías y se entra con correo y contraseña.

## 6.8 Copias de seguridad y otros

| Variable | Qué hace |
|---|---|
| `DIRECTORIO_COPIAS` | Carpeta de `deploy_dev` **fuera de `/var/www`** donde se guardan las copias, por ejemplo `/home/deploy_dev/copias`. Vacía, no se hacen copias, ni la diaria ni la previa a cada actualización. |
| `COPIAS_RETENCION_DIAS` | Días que se guardan las copias (por defecto 14). |
| `POLITICA_DE_CONTENIDO` | `true`: cabeceras de seguridad del navegador. No la apague. |
| `POLITICA_DE_DATOS_URL` | Enlace a la política de tratamiento de datos de la universidad, si se quiere mostrar. |

**Importante.** Se recomienda llenar `DIRECTORIO_COPIAS`: es lo que permite volver atrás con seguridad si una actualización daña datos (sección 10).

# 7. Acceso mientras no hay dominio

Mientras la universidad no asigne un dominio con `https`, la plataforma se abre por un **túnel SSH**: el navegador del equipo de quien la usa habla con `localhost:8080`, y SSH lleva esa conexión al nginx del servidor.

En el equipo de quien va a entrar (Linux, macOS o Windows 10/11 con OpenSSH):

```bash
$ ssh -N -L 8080:localhost:80 deploy_dev@172.18.223.17
```

Deje esa ventana abierta y abra `http://localhost:8080` en el navegador.

Para que funcione, `APP_URL` del `.env` debe ser exactamente `http://localhost:8080`. Si se entra por otra dirección (por ejemplo, directamente por la IP), la página sale **sin estilos**: los estilos y los enlaces se arman siempre con `APP_URL`. Si se cambia la forma de entrar, cambie `APP_URL` y corra `php artisan optimize`.

Para ver la dirección configurada:

```bash
$ grep ^APP_URL .env
```

# 8. Actualizar a una versión nueva

Una versión nueva es un cambio que ya está en la rama `main` de GitHub (un *pull request* aceptado).

## 8.1 Antes de actualizar

1. Avise a los usuarios si la plataforma está en uso: durante uno o dos minutos mostrará «en mantenimiento».
2. Anote la versión actual, por si hay que volver a ella:

   ```bash
   $ git log -1 --format='%h %ci %s'
   ```

3. Compruebe que no haya cambios hechos a mano en el código:

   ```bash
   $ git status
   ```

   Debe decir «nothing to commit, working tree clean». Si aparecen archivos modificados, no actualice hasta saber por qué (sección 12).

4. Si `DIRECTORIO_COPIAS` está vacío, haga una copia de la base a mano (ver 10.4) antes de seguir.

## 8.2 Actualizar

```bash
$ ./nativo.sh actualizar
```

Hace, en este orden:

| Paso | Qué hace |
|---|---|
| Requisitos | Los mismos de la instalación. |
| Código | `git pull --ff-only`: trae lo nuevo de `main`. Si el código local tiene cambios o no está en `main`, se detiene sin tocar nada. |
| Copia | Si `DIRECTORIO_COPIAS` está configurado, hace una copia de la base y de los archivos **antes** de migrar. |
| Mantenimiento | `php artisan down`: quien entra ve «en mantenimiento» en lugar de un error. |
| Dependencias | `composer install`, `npm ci`, `npm run build`. |
| Migraciones | Aplica los cambios de estructura de la base (sección 9) y vuelve a crear los roles que falten. |
| Caché | Vuelve a armar la caché y reinicia la cola para que tome el código nuevo. |
| Permisos | Igual que en la instalación. |
| Abrir | `php artisan up`. |

**Importante.** Si un paso falla, la plataforma **se queda en mantenimiento a propósito**, para que nadie trabaje con una versión a medias. Lea el error, corríjalo (sección 12) y vuelva a correr `./nativo.sh actualizar --sin-git`. Si decide dejar la versión anterior, siga la sección 10. Solo abra a mano con `php artisan up` si está seguro de que la aplicación funciona.

## 8.3 Después de actualizar

```bash
$ ./nativo.sh verificar
$ git log -1 --format='%h %ci %s'
```

Y haga las comprobaciones manuales de la sección 11.2.

## 8.4 Aplicar un cambio del `.env` sin traer código

```bash
$ ./nativo.sh actualizar --sin-git
```

Hace todo lo anterior menos el `git pull`. Úselo también para repetir una actualización que falló a medias.

## 8.5 Publicar una versión concreta

Para dejar el servidor en una versión que no es la última, vea la sección 10.2: el procedimiento es el mismo que para volver atrás.

# 9. Migraciones de la base de datos

## 9.1 Qué son

Una migración es un archivo de `database/migrations/` que describe un cambio de estructura de la base: crear una tabla, agregar una columna, un índice o una restricción. Laravel anota en la tabla `migrations` cuáles ya aplicó, así que cada una corre una sola vez. `nativo.sh instalar` y `nativo.sh actualizar` aplican las que falten; no hace falta hacerlo a mano.

## 9.2 Comandos útiles

| Comando | Qué hace |
|---|---|
| `php artisan migrate:status` | Lista las migraciones y si ya se aplicaron (`Ran`) o no (`Pending`). |
| `php artisan migrate --force` | Aplica las pendientes. `--force` es obligatorio en producción. |
| `php artisan migrate --pretend --force` | Muestra el SQL que se ejecutaría, sin ejecutarlo. |
| `php artisan migrate:rollback --step=1 --force` | Deshace la última migración (sección 10.3). |

## 9.3 Reglas

- **Nunca** edite una migración que ya se aplicó en el servidor: cree una nueva. Laravel no vuelve a correr una migración que ya figura como aplicada, así que el cambio nunca llegaría.
- **Nunca** corra `migrate:fresh`, `migrate:reset` ni `db:wipe` en el servidor: **borran todas las tablas y todos los datos**.
- Las reglas importantes de los datos (por ejemplo, que las cantidades del inventario cuadren) están como restricciones de PostgreSQL. Si una migración falla por una restricción, es porque hay datos que no la cumplen: no la quite, corrija los datos.

# 10. Volver a una versión anterior

## 10.1 Elegir el camino

Primero averigüe si la versión nueva trajo migraciones. Con la versión anterior anotada en 8.1 (`<anterior>`):

```bash
$ git diff --name-only <anterior> HEAD -- database/migrations
```

| Situación | Camino |
|---|---|
| No aparece ningún archivo: solo cambió el código. | 10.2 |
| Aparecen migraciones y la base está bien. | 10.3 y luego 10.2 |
| Los datos quedaron dañados o la migración falló a medias. | 10.4 (restaurar la copia) y luego 10.2 |

Si no anotó la versión anterior, búsquela en el historial:

```bash
$ git log --oneline -15
$ git reflog -10          # muestra a qué versión apuntaba el servidor antes del último pull
```

## 10.2 Volver el código a otra versión

```bash
$ php artisan down
$ git checkout <anterior>
$ ./nativo.sh actualizar --sin-git
```

`git checkout` deja el código en esa versión (Git avisa de *detached HEAD*: es lo esperado). `actualizar --sin-git` reinstala las dependencias de esa versión, recompila los estilos, rehace la caché y abre la plataforma.

Mientras el servidor esté en una versión fija, `./nativo.sh actualizar` (con `git`) falla, porque no está en ninguna rama. Cuando el problema esté corregido en GitHub, vuelva a la última versión:

```bash
$ git checkout main
$ ./nativo.sh actualizar
```

## 10.3 Deshacer migraciones

**Importante.** Deshaga las migraciones **antes** del `git checkout` de 10.2: el archivo de la migración tiene que existir para que Laravel sepa cómo deshacerla.

1. Vea cuáles son las últimas aplicadas:

   ```bash
   $ php artisan migrate:status
   ```

2. Cuente cuántas trajo la versión nueva (las que listó el `git diff` de 10.1) y deshágalas:

   ```bash
   $ php artisan down
   $ php artisan migrate:rollback --step=<N> --force
   ```

3. Siga con 10.2.

Deshacer una migración que agregó una columna o una tabla **borra lo que se guardó en ella** desde la actualización. Si los usuarios ya trabajaron con la versión nueva y eso importa, mejor deje la base como está y corrija hacia adelante con una versión nueva.

## 10.4 Restaurar la copia de antes de actualizar

Si `DIRECTORIO_COPIAS` está configurado, `actualizar` dejó una copia en `DIRECTORIO_COPIAS/AAAA-MM-DD_HHMM/` con:

| Archivo | Contenido |
|---|---|
| `base-de-datos.dump` | La base completa (`pg_dump -Fc`). |
| `archivos-publicos.tar.gz` | Imágenes y videos de la portada (`storage/app/public`). |
| `archivos-privados.tar.gz` | Formatos de confidencialidad firmados (`storage/app/private`). |
| `SHA256SUMS` | Sumas para comprobar que los archivos no están dañados. |

Para hacer una copia a mano en cualquier momento: `./nativo.sh copia` (necesita `DIRECTORIO_COPIAS`).

Restaurar **reemplaza todo lo que hay** en la base por el contenido de la copia: se pierde lo que se hizo después. Pasos:

```bash
$ php artisan down
$ cd <DIRECTORIO_COPIAS>/<AAAA-MM-DD_HHMM>
$ sha256sum -c SHA256SUMS
$ pg_restore --no-owner --clean --if-exists -h 172.18.222.232 -U testlab -d laboratorio base-de-datos.dump
$ tar -xzf archivos-publicos.tar.gz -C /var/www/laboratorio/storage/app/public
$ tar -xzf archivos-privados.tar.gz -C /var/www/laboratorio/storage/app/private
$ cd /var/www/laboratorio
```

(`pg_restore` pide la contraseña de `testlab`. Si se configuró un dueño separado, use ese usuario en `-U`.) Luego siga con 10.2 para dejar el código en la versión que corresponde a esa copia.

# 11. Verificar la instalación

## 11.1 Comprobación automática

```bash
$ ./nativo.sh verificar
```

| Comprobación | Si sale `[mal]` |
|---|---|
| PHP, extensiones, WebP, Composer, npm | Pedir el paquete que falta al administrador del servidor (4.1). |
| `.env` sin valores por llenar y `APP_DEBUG=false` | Editar el `.env` y correr `php artisan optimize`. |
| Conecta con la base | Ver «No conecta con la base» en la sección 12. |
| Dependencias instaladas y assets compilados | `./nativo.sh actualizar --sin-git`. |
| Configuración en caché | `php artisan optimize`. |
| Enlace `public/storage` | `php artisan storage:link`. |
| En mantenimiento (aviso) | `php artisan up`, si la actualización terminó bien. |
| `storage` y `bootstrap/cache` escribibles | Revisar permisos (4.3). |
| Cron instalado (aviso) | `./nativo.sh cron`. |
| `APP_URL/up` responde 200 | nginx no apunta a `public`, PHP-FPM está caído o `APP_URL` no es alcanzable desde el propio servidor. Con el túnel, esta comprobación puede fallar aunque la plataforma funcione; pruebe `curl -I http://localhost/up`. |

## 11.2 Comprobaciones manuales

Después de instalar o actualizar, por el navegador (con el túnel abierto):

1. La portada pública (`APP_URL`) se ve con estilos e imágenes.
2. `APP_URL/acceso`: se entra con un ADMIN y se ve la pantalla «Hoy».
3. `APP_URL/admin`: abre el panel de administración.
4. Subir una imagen en el panel de administración (por ejemplo, en la galería) y verla en la portada. Prueba los permisos de `storage`.
5. Correo: `php artisan correos:muestra <su-correo>` envía una muestra de cada correo. Si alguno falla, el comando dice cuál y por qué.
6. Cola: `crontab -l` muestra el bloque `# laboratorio (nativo.sh)`; los correos de la plataforma (no las muestras) llegan en menos de dos minutos.
7. Registros sin errores nuevos:

   ```bash
   $ tail -n 50 storage/logs/laravel-$(date +%F).log
   ```

# 12. Problemas comunes

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| `git pull no pudo traer la versión nueva` | Hay archivos cambiados a mano en el servidor, o el código está en una versión fija (10.2). | `git status` y `git diff` para ver qué cambió. Si el cambio no se necesita: `git checkout -- <archivo>`. Si está en versión fija: `git checkout main`. Nunca edite el código en el servidor: los cambios van por GitHub. |
| La plataforma se quedó «en mantenimiento» | Un paso de `actualizar` falló. | Leer el error en la terminal, corregir y `./nativo.sh actualizar --sin-git`. Abrir con `php artisan up` solo si se sabe que funciona. |
| `composer install` o `npm ci` fallan al descargar | Sin salida a internet, o GitHub/npm caídos. | Probar `curl -I https://github.com` y `curl -I https://registry.npmjs.org`. Reintentar más tarde. |
| `npm run build` se detiene con *JavaScript heap out of memory* | Poca memoria en el servidor. | `NODE_OPTIONS=--max-old-space-size=1024 ./nativo.sh actualizar --sin-git`. |
| La página sale sin estilos | Se entró por una dirección distinta de `APP_URL`, o falta `public/build`. | Entrar por `APP_URL` (sección 7). Si falta `public/build`: `./nativo.sh actualizar --sin-git`. |
| `502 Bad Gateway` | PHP-FPM está detenido o el socket de nginx no coincide. | `systemctl status php8.3-fpm` (con `sudo`) y revisar `fastcgi_pass` en nginx. |
| `500 Server Error` | Error de la aplicación. | `tail -n 100 storage/logs/laravel-$(date +%F).log`. Nunca ponga `APP_DEBUG=true` para verlo. |
| `Permission denied` en `storage/logs` o `bootstrap/cache` | Archivos creados por otro usuario. | `./nativo.sh actualizar --sin-git` ajusta los propios. Los de `www-data` solo los cambia el administrador con `sudo` (o mejor, agregar `deploy_dev` al grupo, 4.3). |
| No conecta con la base | Contraseña, `pg_hba.conf`, firewall o `DB_HOST`. | `psql -h 172.18.222.232 -U testlab -d laboratorio`. Si `psql` tampoco entra, el problema está en la base o la red, no en la aplicación. |
| Una migración falla | Datos que no cumplen una restricción nueva, o permisos del usuario. | Leer el mensaje: dice la tabla y la restricción. La plataforma queda en mantenimiento; corrija y repita, o vuelva atrás (sección 10). |
| Cambié el `.env` y no pasa nada | La configuración está en caché. | `php artisan optimize`. |
| `No application encryption key has been specified` | Falta `APP_KEY` en el `.env`. | Si es una instalación nueva: `./nativo.sh configurar`. Si ya había datos, **restaure el `.env` guardado**: una clave nueva no descifra los datos viejos. |
| Subir un video falla con `413` | `client_max_body_size` de nginx menor de 36M. | Corregir nginx (4.2) y recargarlo. |
| Subir un video falla de otra forma justo después de instalar | `public/.user.ini` tarda hasta 5 minutos en leerse. | Esperar 5 minutos y reintentar. |
| Los correos no salen | Falta el cron, la cola falló, o la contraseña de aplicación cambió. | `crontab -l`; `php artisan queue:failed`; `php artisan correos:muestra <correo>` dice el error SMTP. Ver el *Manual de operación y soporte*. |

# 13. Cuando haya dominio y `https`

Hoy el servidor no tiene dominio ni `https`, y eso es un pendiente del área de sistemas de la UFPS, no de la plataforma. Cuando lo haya, el `https` lo termina el proxy de la universidad (decisión 0006) y en el servidor se cambia solo el `.env`:

| Variable | Valor nuevo |
|---|---|
| `APP_URL` | `https://<dominio>` |
| `SESSION_SECURE_COOKIE` | `true` |
| `PROXIES_DE_CONFIANZA` | IP del proxy de la universidad |
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | Credenciales creadas en Google Cloud con la dirección de retorno `https://<dominio>/acceso/google/volver` |
| `GOOGLE_DOMINIO_INSTITUCIONAL` | `ufps.edu.co` |

Y después:

```bash
$ php artisan optimize
$ ./nativo.sh verificar
```

**Nota.** Compruebe la ruta de retorno exacta de Google con `php artisan route:list --path=acceso` antes de registrarla en Google Cloud.

Otros pendientes que tocan el despliegue, con su detalle en el *Documento de pendientes y traspaso*:

- Agregar `deploy_dev` al grupo `www-data` (4.3).
- Separar el dueño de la base del usuario de la aplicación (6.4).
- Copia de seguridad del servidor de base de datos `172.18.222.232`, que el área de sistemas aceptó programar, además de la que hace `nativo.sh`.
- Correo saliente desde una cuenta institucional o *no-reply* (6.6).

# 14. Glosario

| Término | Significado |
|---|---|
| `artisan` | La consola de Laravel: `php artisan <comando>`. |
| *Assets* | Los estilos (CSS) y el JavaScript compilados en `public/build`. |
| Caché de configuración | Copia del `.env` y de `config/` que Laravel guarda en `bootstrap/cache/` para no leerlos en cada petición. Por eso un cambio del `.env` necesita `php artisan optimize`. |
| Cola | Lista de tareas que se hacen en segundo plano, como enviar correos. La atiende `queue:work`, que lanza el cron. |
| Composer | Gestor de dependencias de PHP. Las instala en `vendor/`. |
| Cron | Programador de tareas de Linux. |
| *Detached HEAD* | Estado de Git cuando el código está en una versión fija y no en una rama. |
| Laravel | El *framework* de PHP con el que está hecha la plataforma. |
| Mantenimiento | Modo en que la plataforma responde «en mantenimiento» a todos (`php artisan down` / `up`). |
| Migración | Archivo que describe un cambio de estructura de la base (sección 9). |
| `nativo.sh` | Script del repositorio que instala y actualiza la plataforma sin Docker. |
| PHP-FPM | El proceso que ejecuta PHP detrás de nginx. |
| Programador | `schedule:run`: lanza las tareas con horario, como el aviso diario de las 6:00 a. m. |
| *Rollback* | Volver a una versión anterior. |
| Túnel SSH | Conexión que lleva un puerto del equipo propio a un puerto del servidor a través de SSH. |
| Vite | Herramienta que compila los *assets* (`npm run build`). |

# 15. Soporte y contacto

| Necesidad | A quién acudir |
|---|---|
| Servidor, paquetes, nginx, red, dominio, `https`, base de datos | Área de sistemas de la UFPS (administrador del servidor). |
| Errores del software o cambios en la plataforma | Quien mantenga el código. La documentación técnica está en el repositorio: `README.md`, `CLAUDE.md` y `docs/`. |
| Uso de la plataforma | Manual de usuario de cada rol. |

Al reportar un problema, incluya: qué comando corrió, la salida completa de la terminal, la versión (`git log -1 --oneline`) y las últimas líneas del registro de ese día. **Nunca envíe el `.env` ni contraseñas** por correo o chat.

# Anexo A. Referencia de `nativo.sh`

| Orden | Qué hace | Cuándo |
|---|---|---|
| `./nativo.sh configurar` | Crea el `.env` desde `.env.nativo.example`, genera `APP_KEY` y lista lo que falta. No toca un `.env` que ya existe. | Primera vez. |
| `./nativo.sh instalar` | Requisitos, dependencias, *assets*, migraciones, roles, caché, permisos y cron. | Primera vez; se puede repetir. |
| `./nativo.sh actualizar` | `git pull`, copia, mantenimiento, dependencias, migraciones, caché, permisos y abrir. | Cada versión nueva. |
| `./nativo.sh actualizar --sin-git` | Lo mismo sin traer código. | Tras cambiar el `.env`, repetir una actualización fallida o fijar otra versión. |
| `./nativo.sh verificar` | Revisa requisitos, `.env`, base, caché, permisos, cron y que responda. | Después de instalar o actualizar, y ante cualquier duda. |
| `./nativo.sh cron` | Escribe o reemplaza el bloque del `crontab` (cola, programador y copia). No toca otras líneas. | Si se borró el cron o cambió `DIRECTORIO_COPIAS`. |
| `./nativo.sh copia` | Copia de la base y los archivos subidos en `DIRECTORIO_COPIAS`. | Antes de un cambio riesgoso; a diario la corre el cron. |
| `./nativo.sh administrador <correo> ["Nombre"]` | Crea un ADMIN o da el rol a una cuenta existente. | Primer ADMIN, o si no queda ninguno. |

El bloque que escribe en el `crontab` (la ruta de PHP es la que encuentre `nativo.sh` en el servidor):

```
# laboratorio (nativo.sh)
* * * * * cd /var/www/laboratorio && flock -n storage/framework/cola.lock /usr/bin/php8.3 artisan queue:work --tries=3 --timeout=90 --max-time=3600 >/dev/null 2>&1
* * * * * cd /var/www/laboratorio && /usr/bin/php8.3 artisan schedule:run >/dev/null 2>&1
30 2 * * * /var/www/laboratorio/nativo.sh copia >>/var/www/laboratorio/storage/logs/copias.log 2>&1
```

La última línea solo aparece si `DIRECTORIO_COPIAS` está definido.

# Anexo B. Configuración completa de nginx

```nginx
server {
    listen 80;
    server_name _;
    root /var/www/laboratorio/public;
    index index.php;
    charset utf-8;
    server_tokens off;
    client_max_body_size 36M;      # tope de los videos de la portada

    location / { try_files $uri $uri/ /index.php?$query_string; }
    location ^~ /build/ { expires 1y; add_header Cache-Control "public, immutable"; }
    location ^~ /storage/ { try_files $uri =404; expires 30d; add_header X-Content-Type-Options nosniff; }
    location ~ \.php$ {
        try_files $uri =404;
        include fastcgi_params;
        fastcgi_pass unix:/run/php/php8.3-fpm.sock;
        fastcgi_param SCRIPT_FILENAME $realpath_root$fastcgi_script_name;
        fastcgi_read_timeout 120;
    }
    location ~ /\.(?!well-known).* { deny all; }
}
```

**Nota.** La plataforma mide su rendimiento con el tiempo de cada petición en el registro de nginx. La versión con Docker (`docker/produccion/nginx.conf`) define el formato `con_tiempos` (`rt=$request_time`), un tope de peticiones por IP y compresión; en el servidor nativo son opcionales y se pueden copiar de ese archivo.

# Anexo C. Listas de chequeo

## C.1 Instalación

- [ ] Paquetes de 4.1 instalados; `php8.3 -v` muestra 8.3.36 o superior.
- [ ] Sitio de nginx con `root /var/www/laboratorio/public` y `client_max_body_size 36M`; `nginx -t` sin errores.
- [ ] `/var/www/laboratorio` es de `deploy_dev`.
- [ ] `psql` entra a la base desde el servidor.
- [ ] `./nativo.sh configurar` y `.env` completo.
- [ ] Copia del `.env` guardada fuera del servidor.
- [ ] `./nativo.sh instalar` terminó en «Instalada».
- [ ] Primer ADMIN creado y con contraseña.
- [ ] `./nativo.sh verificar` terminó en «Todo en orden».
- [ ] Comprobaciones manuales de 11.2 hechas.

## C.2 Actualización

- [ ] Usuarios avisados.
- [ ] Versión actual anotada (`git log -1`).
- [ ] `git status` limpio.
- [ ] Copia de seguridad hecha (automática o a mano).
- [ ] `./nativo.sh actualizar` terminó en «Actualizada».
- [ ] `./nativo.sh verificar` en orden.
- [ ] Comprobaciones manuales de 11.2 hechas.

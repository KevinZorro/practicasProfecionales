---
title: "Manual del desarrollador"
subtitle: "Plataforma del Laboratorio de Simulación Clínica"
organizacion: "Facultad de Ciencias de la Salud · Universidad Francisco de Paula Santander"
version: "1.0"
fecha: "1 de diciembre de 2026"
lang: es-CO
---

# Información del documento

## Identificación

| Campo | Valor |
|---|---|
| Título | Manual del desarrollador |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.0 |
| Versión del software descrita | Rama `main` a 1 de diciembre de 2026 |
| Público | Quien mantenga y mejore el código: el Ing. Arturo Zambrano Contreras o el desarrollador que la universidad designe |
| Autor | Kevin David Zorro Hernández, practicante de Ingeniería de Sistemas |
| Normas de referencia | ISO/IEC/IEEE 14764:2022 (mantenimiento del software); ISO/IEC/IEEE 26514:2022 (estructura) |

## Control de versiones

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 1.0 | 01/12/2026 | Kevin David Zorro Hernández | Primera versión. |

## Cómo mantener este manual al día

La fuente es `docs/manual-desarrollador/manual-del-desarrollador.md`. El Word y el PDF se generan con `docs/manuales/construir.py` (capítulo 11). Si cambia el entorno de desarrollo, la CI o una regla del proyecto, actualice la sección, suba la versión y anótelo arriba.

# 1. Para qué sirve este manual

La plataforma tiene que poder mantenerse y mejorarse durante años sin su autor. Este manual es el punto de partida para quien herede el código: cómo tomar posesión del repositorio, cómo montar el entorno en su equipo, cómo está organizado el código, cómo agregar una funcionalidad sin romper las reglas del laboratorio, cómo probar y cómo publicar el cambio en el servidor.

Se asume que el lector programa en PHP y conoce lo básico de Git y SQL. No se asume que conozca Laravel, Livewire ni Filament: el capítulo 5 explica lo que hace falta y dónde aprender el resto.

**Lo que este manual no repite.** Las reglas del proyecto (arquitectura por capas, reglas de negocio, convenciones de código, antipatrones prohibidos) están en `CLAUDE.md`, en la raíz del repositorio. **Léalo completo antes de tocar el código**: cada regla salió de una reunión con el laboratorio o de un error que ya ocurrió. Este manual remite a sus secciones (§) en lugar de copiarlas.

# 2. Mapa de la documentación técnica

| Documento | Qué responde |
|---|---|
| `CLAUDE.md` | Reglas del proyecto: dominio, roles, vocabulario, stack, capas, las 13 reglas de negocio, convenciones, antipatrones y pruebas. |
| `README.md` | Entorno Docker de desarrollo y producción con Docker. |
| `docs/requerimientos.md` | El enunciado de cada requerimiento (RF y RNF). Si el código y el enunciado no coinciden, manda el enunciado. |
| `docs/trazabilidad.md` | Estado de cada requerimiento contra el código, decisiones por defecto (D) y preguntas al laboratorio (P, Q). |
| `docs/decisions/` | Las decisiones de arquitectura (ADR 0001 a 0011) con su porqué. Una decisión no se edita: se escribe otra que la reemplaza. |
| `docs/escenarios-de-calidad.md`, `docs/seguridad/`, `docs/rendimiento/`, `docs/auditoria-arquitectura.md` | Atributos de calidad, informe de seguridad, rendimiento y auditoría. |
| `DESIGN.md`, `PRODUCT.md` | Diseño visual de la portada pública y contexto de producto. |
| Manuales técnicos (`docs/manual-*`) | Instalación y despliegue, operación y soporte, base de datos, este manual. |
| Manuales de usuario | Uno por rol. Sirven para saber cómo se usa lo que se va a cambiar. |
| `docs/pendientes-y-traspaso/` | Qué falta y de quién depende. |

# 3. Tomar posesión del código

El código se entregó en un archivo `.zip` que contiene el código fuente y un *bundle* de Git con todo el historial (acta de entrega, sección 2). El repositorio original está en la cuenta personal de GitHub del autor (`KevinZorro/practicasProfecionales`, público). Lo recomendable es que la universidad tenga su propio repositorio y deje de depender de esa cuenta.

## 3.1 Recuperar el repositorio desde el bundle

```bash
git bundle verify practicasProfecionales-historial-completo.bundle
git clone practicasProfecionales-historial-completo.bundle laboratorio
cd laboratorio
git branch -a            # main y las demás ramas
git log --oneline -5
```

## 3.2 Crear el repositorio institucional

Cualquier servicio de Git sirve (GitHub, GitLab, el servidor Git de la universidad). Cree un repositorio vacío y súbale el historial:

```bash
git remote rename origin bundle
git remote add origin <dirección del repositorio nuevo>
git push -u origin --all
git push origin --tags
```

**Importante.** La integración continua (capítulo 7) está escrita para GitHub Actions (`.github/workflows/tests.yml`). En GitHub funciona sola al subir el código. En otro servicio no corre: ejecute las mismas comprobaciones en su equipo antes de publicar (sección 7.2), o tradúzcalas al sistema de CI de ese servicio.

## 3.3 Apuntar el servidor al repositorio nuevo

El servidor sandbox clonó el código de GitHub y `./nativo.sh actualizar` hace `git pull` de ahí. Mientras el repositorio original exista y sea público, eso sigue funcionando sin cuenta. Cuando la universidad tenga el suyo:

```bash
cd /var/www/laboratorio
git remote set-url origin <dirección del repositorio nuevo>
git fetch origin && git status      # debe decir «up to date with origin/main»
```

Si el repositorio nuevo es privado, el servidor necesita una credencial de solo lectura (una *deploy key* SSH o un token), y la dirección pasa a ser la SSH.

## 3.4 Publicar sin servicio de Git

Si un día no hay repositorio en línea, se puede llevar una versión al servidor con un bundle:

```bash
# En el equipo de desarrollo
git bundle create actualizacion.bundle main
scp actualizacion.bundle deploy_dev@172.18.223.17:~

# En el servidor
cd /var/www/laboratorio
git pull --ff-only ~/actualizacion.bundle main
./nativo.sh actualizar --sin-git
```

# 4. El entorno de desarrollo

Nunca se desarrolla en el servidor: los cambios se hacen y se prueban en un equipo propio, con datos inventados, y llegan al servidor por el repositorio. **No copie datos reales a un equipo de desarrollo** (Ley 1581).

## 4.1 Opción recomendada: Docker

Es el mismo entorno que usa la CI, con PHP 8.3, PostgreSQL 16 y Node 22 ya instalados. En Windows se usa Docker Desktop con WSL2, y el repositorio se clona **dentro** de WSL (no en `C:\`), o todo irá muy lento.

Los pasos están en `README.md`, sección «Levantar el proyecto por primera vez». En resumen:

```bash
cp .env.example .env
sed -i "s/^UID=.*/UID=$(id -u)/;s/^GID=.*/GID=$(id -g)/" .env
docker compose build
docker compose up -d
docker compose exec app composer install
docker compose exec app php artisan key:generate
docker compose exec app php artisan migrate --seed
docker compose exec app php artisan storage:link
```

La aplicación queda en `http://localhost`. Con Docker, todo comando de este manual que empieza por `php`, `composer` o `vendor/bin` se escribe precedido de `docker compose exec app`.

## 4.2 Opción sin Docker

En Debian o Ubuntu, con los paquetes de PHP 8.3 de la sección 4.1 del manual de instalación más `postgresql-16`:

```bash
sudo -u postgres psql -c "CREATE USER laboratorio WITH PASSWORD 'secret';"
sudo -u postgres psql -c "CREATE DATABASE laboratorio_simulacion OWNER laboratorio;"
sudo -u postgres psql -c "CREATE DATABASE laboratorio_simulacion_testing OWNER laboratorio;"

cp .env.example .env
sed -i 's/^DB_HOST=.*/DB_HOST=127.0.0.1/' .env
composer install
php artisan key:generate
php artisan migrate --seed
php artisan storage:link
npm ci

php artisan serve          # en una terminal: http://127.0.0.1:8000
npm run dev                # en otra: recarga los estilos al guardar
php artisan queue:listen   # en otra, solo si va a probar correos
```

## 4.3 Entrar a la aplicación en desarrollo

`php artisan migrate --seed` carga el `DatosPruebaSeeder`: personas, materias, casos, salas, inventario y solicitudes inventados, con todos los roles. Con `APP_ENV=local` existe la pantalla `/desarrollo/acceso`, que deja entrar como cualquiera de esas personas sin contraseña. En producción esa ruta no existe.

Los correos no salen: con `MAIL_MAILER=log` quedan escritos en `storage/logs/laravel.log`, con sus enlaces.

Para empezar de cero: `php artisan migrate:fresh --seed`. **Solo en su equipo**: en el servidor borra todo.

# 5. Cómo está hecho

## 5.1 Tecnologías

| Pieza | Para qué | Dónde aprender |
|---|---|---|
| Laravel 12 | El framework: rutas, base de datos (Eloquent), colas, correo, consola | laravel.com/docs/12.x |
| Livewire 3 | Pantallas interactivas del panel sin escribir JavaScript: una clase PHP más una vista Blade | livewire.laravel.com/docs |
| Filament 3 | Las pantallas de alta, baja y edición del ADMIN en `/admin` | filamentphp.com/docs/3.x |
| Tailwind CSS 3 | Estilos con clases utilitarias | v3.tailwindcss.com |
| spatie/laravel-permission | Roles y permisos | spatie.be/docs/laravel-permission |
| Pest | Pruebas automatizadas | pestphp.com/docs |
| PostgreSQL 16 | Base de datos, también para sesiones, caché y cola | postgresql.org/docs/16 |

## 5.2 Estructura del repositorio

| Carpeta | Qué hay |
|---|---|
| `app/Services/` | **Toda la lógica de negocio.** Un servicio por tema (`SolicitudService`, `InventarioService`…). La tabla de `CLAUDE.md` §3 dice qué decide cada uno. |
| `app/Livewire/` | Las pantallas del panel `/panel`, agrupadas por módulo (`Solicitud/`, `Inventario/`, `Preparacion/`…). Reciben, delegan al servicio y pintan. |
| `app/Filament/` | El panel `/admin`: recursos (`Resources/`), formularios de imagen y video y la clase base `RecursoDelAdmin`. |
| `app/Policies/` | Quién puede hacer qué. Una por modelo, con el mismo nombre (`ItemInventario` → `ItemInventarioPolicy`). |
| `app/Models/` | Modelos de Eloquent: relaciones, *casts* y *scopes*, sin reglas de negocio. |
| `app/Enums/` | Estados y tipos (`EstadoSolicitud`, `Rol`, `AccionAuditada`…). Nunca textos sueltos. |
| `app/Events/`, `app/Listeners/`, `app/Mail/` | Correos: un evento dispara un listener que encola el correo. Los listeners se registran a mano en `AppServiceProvider`. |
| `app/Http/` | Controladores (entrada, portada, descargas), middleware y el único Form Request. |
| `app/Exports/` | Hojas de Excel de los reportes. |
| `app/Support/` | Piezas pequeñas compartidas. |
| `database/migrations/` | La estructura de la base, en orden. |
| `database/seeders/` | `RolSeeder` (en todo entorno) y `DatosPruebaSeeder` (solo desarrollo). |
| `resources/views/` | Vistas Blade: `livewire/` (pantallas), `components/` (piezas reutilizables), `portada/`, `mail/`. |
| `routes/web.php` | Todas las rutas. `routes/console.php`: comandos de consola y tareas programadas. |
| `lang/es/` | Traducciones al español, escritas a mano. |
| `config/laboratorio.php` | Los valores propios del laboratorio (topes, sincronización, reportes). |
| `tests/` | `Feature/` (flujos completos), `Unit/` (servicios), `Concurrencia/` (carreras con dos sesiones reales). |
| `nativo.sh` | Instalación y actualización sin Docker (el servidor actual). |
| `docker/`, `docker-compose*.yml`, `produccion.sh` | Desarrollo con Docker y la alternativa de producción con Docker. |
| `rendimiento/` | Pruebas de carga, fuera de la suite. |
| `docs/` | Documentación (capítulo 2). |

## 5.3 El recorrido de una petición

```
Ruta (routes/web.php) → middleware → componente Livewire o controlador
      → Policy (¿puede?) → Service (decide y escribe, en una transacción)
      → Modelo → PostgreSQL
      → Evento → Listener → correo en la cola (lo envía el cron)
```

Un ejemplo real, aprobar una solicitud: el botón **Aprobar** de `app/Livewire/Solicitud/ExpedienteDeSolicitud.php` pregunta a `SolicitudPolicy` si el rol activo puede aprobar (`$this->authorize('aprobar', $solicitud)`) y llama a `SolicitudService::aprobar()`. Dentro de una transacción, el servicio relee la fila con `lockForUpdate()`, valida que esté `revisada`, exige observaciones si faltan unidades de inventario, cambia el estado, crea la preparación y escribe en la bitácora. Después de confirmar dispara el evento `SolicitudAprobada`, y su listener (registrado en `AppServiceProvider`) encola el correo al docente.

**Las dos ideas que más cuestan al llegar:**

- **El servicio decide, la pantalla no.** Si una regla se escribe en el componente, no rige cuando la misma acción llega desde la consola, la cola o una prueba. `CLAUDE.md` §3 y §5 lo explican.
- **El rol activo manda, y un usuario puede tener varios.** Nunca compare roles con un `if`: pregunte a la Policy (`$usuario->can('aprobar', $solicitud)`). `CLAUDE.md` §1 (roles) y regla 13.

# 6. Agregar o cambiar una funcionalidad

## 6.1 Antes de programar

1. Busque el requerimiento en `docs/requerimientos.md` y su estado en `docs/trazabilidad.md`.
2. Si la petición es ambigua, pregunte al laboratorio antes de programar y anote la respuesta en la matriz.
3. Revise si alguna regla de `CLAUDE.md` §4 la toca.
4. Si la decisión es de arquitectura (una dependencia nueva, otro servicio externo, cambiar cómo se despliega), escriba un ADR en `docs/decisions/`.

## 6.2 La receta

Un ejemplo que está pendiente de verdad: **sumar unidades a un ítem del inventario que ya existe** (llega una caja nueva de sondas). El servicio ya sabe hacerlo, `InventarioService::reponerUnidades()`, con cantidad, motivo y responsable, pero ninguna pantalla lo llama.

| Paso | Qué se hace | En el ejemplo |
|---|---|---|
| 1. Base de datos | Si hace falta una tabla o columna: `php artisan make:migration agrega_<lo_que_hace>`. Nunca edite una migración ya aplicada. | No hace falta: el movimiento queda en `cambios_estado_item`. |
| 2. Enum | Todo estado o tipo nuevo, en `app/Enums/`. | Ya existe `EstadoItemInventario`. |
| 3. Policy | El permiso, en la Policy del modelo. | `ItemInventarioPolicy::cambiarEstadoFuncional()` ya lo cubre. |
| 4. Service | La regla y la escritura, en una transacción. Quien actúa llega como parámetro `User $actor`, nunca con `Auth::user()`. | Existe `reponerUnidades()`. |
| 5. Pantalla | Una acción en el componente Livewire que valide el formato, llame al servicio y capture su excepción de dominio. | Un botón **Reponer** en `app/Livewire/Inventario/ListadoInventario.php`, con un diálogo como el de `pedirCambioDeEstado()`, y su vista en `resources/views/livewire/inventario/`. |
| 6. Textos | Nombre legible de cada campo en `lang/es/validation.php` (`attributes`). | `cantidad` y `motivo` ya están. |
| 7. Pruebas | Camino feliz y caminos negativos (sección 7.1). | Que el administrativo repone y el historial cuadra; que el docente recibe 403; que una cantidad 0 o negativa se rechaza. |
| 8. Documentación | Manual del rol que usa la pantalla y, si aplica, la matriz de trazabilidad. | Manual del administrativo, capítulo de inventario. |

## 6.3 Casos frecuentes

| Quiere… | Cómo | Lo que no se puede olvidar |
|---|---|---|
| Una pantalla nueva en `/panel` | Componente en `app/Livewire/<Módulo>/`, ruta en `routes/web.php`, entrada en el menú. | Si la ruta lleva un id: patrón numérico en `Route::pattern` y caso en `AccesosNegadosTest`. Agregarla a `PresupuestoDeConsultasTest` con su número de consultas. |
| Una pantalla de alta y edición para el ADMIN | Recurso de Filament que herede de `App\Filament\RecursoDelAdmin`. | La Policy del modelo **antes** que el recurso; sin ella Filament permite todo. Imágenes con `CampoDeImagen`, videos con `CampoDeVideo`. `CLAUDE.md` §2. |
| Un correo nuevo | Evento, listener y `Mailable` con el trait `EsperaEntreReintentos`. Registrar el listener en `AppServiceProvider`. | Una muestra en `app/Support/MuestrasDeCorreo.php` para `correos:muestra`. En la prueba, `Mail::assertSent(X::class, 1)` con el número exacto. |
| Una tarea programada | `Schedule::command(...)` en `routes/console.php`. | La corre el cron del servidor cada minuto; no hay que tocar el servidor. |
| Un comando de consola | `Artisan::command(...)` en `routes/console.php`, que llame a un servicio. | Documentarlo en el manual de operación si lo usa el área de sistemas. |
| Una acción que quede en la bitácora | Caso nuevo en `AccionAuditada` y `BitacoraService` dentro de la transacción del servicio. | Nunca desde el componente. |
| Un middleware que decida quién entra | Registrarlo en la ruta **y** con `Livewire::addPersistentMiddleware()`. | Probarlo con una petición HTTP real a `/livewire/update` (`CLAUDE.md` §6). |
| Cambiar el tope de un video | `VideoPublicoService::TAMANO_MAXIMO_KB` o el del hero. | También `php.ini`/`public/.user.ini`, `client_max_body_size` de nginx y `config/livewire.php`. `ConfiguracionLandingTest` falla si uno queda corto. |
| Conectar la base institucional (pendiente P-02) | Una clase que implemente `FuenteInstitucional` y elegirla en `AppServiceProvider` con `SINCRONIZACION_FUENTE`. | El manual de base de datos, sección 11.3, trae la clase de ejemplo y la vista con `postgres_fdw`. |
| Cambiar la portada pública | Vistas de `resources/views/portada/` y tokens `portada-*` de Tailwind. | Exactamente seis animaciones acordadas (`DESIGN.md`); ningún recurso de otro sitio (rompe la CSP). |

# 7. Pruebas y calidad

## 7.1 La suite

Hay unas 1.900 pruebas. **Una funcionalidad sin prueba no está terminada.**

```bash
php artisan test                                   # todo (unos minutos)
php artisan test --filter=EstadoFuncionalInventarioTest
php artisan test tests/Feature/InventarioTest.php
```

Usan la base `laboratorio_simulacion_testing`, que se migra de cero: nunca tocan los datos de desarrollo. **No corra dos suites a la vez contra la misma base**: PostgreSQL aborta transacciones y saltan fallos falsos.

Para escribir una prueba, copie el estilo de una vecina del mismo módulo: factories para los datos, nombres que describen el comportamiento (`un docente no puede evaluar sin escenario aprobado`) y caminos negativos. Hay pruebas que recorren el código y fallan solas si se olvida algo; cuando una de ellas falle, lea su mensaje: dice qué falta.

| Prueba | Falla si… |
|---|---|
| `PoliciesDescubiertasTest` | Una Policy no se llama como su modelo. |
| `ListenersRegistradosTest` | Un listener no está registrado, o lo está dos veces. |
| `MiddlewarePersistenteLivewireTest` | Un middleware de autorización no es persistente en Livewire. |
| `AccesosNegadosTest` | Una ruta con id no tiene su caso de acceso negado. |
| `RecursosDelAdminTest` | Un recurso de Filament no hereda de `RecursoDelAdmin` o su modelo no tiene Policy. |
| `IdiomaDeLaAplicacionTest` | Falta una traducción. |
| `ReintentosDeLaColaTest` | Un listener o correo no usa `EsperaEntreReintentos`. |
| `Rendimiento/PresupuestoDeConsultasTest` | Una pantalla hace consultas N+1. |

## 7.2 Antes de publicar un cambio

Lo mismo que hace la CI en cada *pull request*:

```bash
composer audit --locked                            # avisos de seguridad de las dependencias
./vendor/bin/pint --test                           # estilo (sin --test, lo corrige)
./vendor/bin/phpstan analyse --memory-limit=1G     # análisis estático
php artisan test
php artisan migrate:fresh --seed && php artisan migrate:reset   # migraciones y seeders, ida y vuelta
```

El análisis estático tiene una línea base (`phpstan-baseline.neon`) con errores viejos congelados. La regla: nunca se agregan errores nuevos a la línea base; si arregla uno, regenérela (`CLAUDE.md` §7).

## 7.3 La CI

`.github/workflows/tests.yml` tiene tres trabajos:

| Trabajo | Qué comprueba |
|---|---|
| PHP 8.3 · PostgreSQL 16 | Auditoría de dependencias, estilo, análisis estático, suite, migraciones y su reversión. |
| Docker · build y arranque | Que el entorno de desarrollo levanta, que nginx sirve la aplicación y los archivos, y que la cola procesa. |
| Producción · imágenes, cabeceras y copias | La instalación con Docker, las cabeceras de seguridad y una copia que se daña y se restaura. |

Si la CI cae sin que el código haya cambiado, casi siempre es `composer audit`: salió un aviso de seguridad de una dependencia. Se arregla actualizando esa dependencia (sección 8.2).

# 8. Dependencias

## 8.1 Reglas

- **No agregue dependencias sin justificarlo.** Cada paquete es algo más que aprender y actualizar. Si se resuelve con Laravel, se hace con Laravel.
- **PHP 8.3 fijo.** `composer.json` declara `config.platform.php = 8.3.0`, así que Composer no instala nada que exija 8.4. No lo cambie mientras el servidor tenga 8.3.
- **El lock se versiona.** `composer.lock` y `package-lock.json` van en el repositorio: el servidor instala exactamente lo que se probó.

## 8.2 Actualizar

```bash
composer outdated --direct            # qué hay nuevo
composer update <paquete> --with-dependencies
npm outdated
npm update <paquete>
```

Después, la sección 7.2 completa. En GitHub, Dependabot abre solo un *pull request* por actualización:

- **Versiones de parche o menores** (6.1.21 → 6.1.22): se fusionan si la CI está en verde.
- **Versiones mayores** (Tailwind 3 → 4, Vite 6 → 8, Laravel 12 → 13, Filament 3 → 4): **no se fusionan tal cual**. Cambian configuración o código y piden un trabajo planeado con su propia rama y pruebas manuales.

Laravel 12 recibe parches de seguridad hasta febrero de 2027; Filament 3 y Livewire 3 siguen recibiendo parches. Planee el salto a la siguiente versión mayor antes de que se acabe ese soporte, siguiendo la guía de actualización oficial de cada uno.

# 9. Publicar un cambio

1. Trabaje en una rama: `git checkout -b feat/reponer-unidades`.
2. Commits pequeños, en español, con prefijo: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`.
3. Sección 7.2 en verde.
4. Suba la rama y abra un *pull request* (o, sin servicio de Git, fusione en `main` localmente).
5. CI en verde y revisión del cambio. Fusione en `main`.
6. En el servidor: `./nativo.sh actualizar` (hace copia de la base, migra y recarga). Si algo sale mal, el manual de instalación, capítulo 10, explica cómo volver atrás.
7. Actualice el manual que corresponda y regenere el Word y el PDF (capítulo 11).

Las migraciones corren solas en el paso 6. Una migración que transforma datos tiene que funcionar con los datos que ya hay en el servidor: pruébela antes con una copia restaurada en una base de prueba (manual de base de datos, sección 9.3).

# 10. Errores que ya ocurrieron

Todos están explicados en `CLAUDE.md` §6; estos son los que más tiempo costaron.

| Síntoma | Causa | Arreglo |
|---|---|---|
| Un botón da 403 a quien sí debería poder | La Policy no se llama como el modelo y Laravel no la encuentra, sin dar error. | Renombrarla. `PoliciesDescubiertasTest` lo detecta. |
| Cada aprobación manda dos correos | El listener quedó registrado dos veces. | Un solo registro en `AppServiceProvider`. |
| Un correo nunca sale | El listener no está registrado (el descubrimiento automático está apagado a propósito). | Registrarlo. |
| Quien perdió el rol sigue pulsando botones de una pantalla abierta | El middleware no era persistente en Livewire. | `Livewire::addPersistentMiddleware()`. |
| Pruebas que fallan al azar con `QueryException` | Dos suites corriendo a la vez contra la misma base. | Una suite cada vez. |
| La página sale sin estilos en el servidor | Se entró por una dirección distinta de `APP_URL`. | Entrar por `APP_URL` (manual de instalación, capítulo 7). |
| Un borde de Tailwind no se ve | `border-gray-300` es el color; falta `border`. | `border border-gray-300`. |

# 11. Regenerar los manuales en Word y PDF

Todos los manuales se escriben en Markdown dentro de `docs/` y se convierten con un solo programa:

```bash
python3 docs/manuales/construir.py            # todos
python3 docs/manuales/construir.py base-de-datos operacion   # solo esos
```

Necesita `pandoc`, LibreOffice, `python-docx` y Pillow. Toma los estilos y la portada de `docs/manuales/plantilla.docx` y deja el `.docx` y el `.pdf` junto a cada fuente. La lista de manuales, con su título y su público, está al principio del programa.

El diccionario de datos y los diagramas del manual de base de datos se generan aparte cuando cambia el esquema: `python3 docs/manual-base-de-datos/herramientas/generar.py` (necesita Graphviz). Las capturas de los manuales por rol, con `docs/manuales-por-rol/herramientas/capturas.js` (Playwright), siempre contra una base de desarrollo.

# 12. Glosario

| Término | Significado |
|---|---|
| ADR | Registro de una decisión de arquitectura, con su contexto y sus consecuencias. |
| Bundle | Archivo de Git que contiene un repositorio completo con su historial. |
| CI | Integración continua: las comprobaciones automáticas de cada cambio. |
| Factory | Clase que fabrica datos de prueba para un modelo. |
| Filament | Paquete con el que está hecho el panel `/admin`. |
| Livewire | Paquete con el que están hechas las pantallas del panel `/panel`. |
| Migración | Archivo que cambia la estructura de la base de forma ordenada y repetible. |
| N+1 | Error de rendimiento: una consulta por cada fila de una lista en lugar de una sola. |
| Policy | Clase que decide si un usuario puede hacer una acción sobre un modelo. |
| *Pull request* | Propuesta de cambio que se revisa y se prueba antes de fusionarla en `main`. |
| Seeder | Clase que carga datos iniciales en la base. |
| Service | Clase de `app/Services/` donde vive la lógica de negocio. |

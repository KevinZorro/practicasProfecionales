---
title: "Estado, pendientes y traspaso del sistema"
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
| Título | Estado, pendientes y traspaso del sistema |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.0 |
| Estado del sistema descrito | Rama principal del repositorio y servidor sandbox a 30 de noviembre de 2026 |
| Público | Ing. Arturo Zambrano Contreras (jefe inmediato y administrador del servidor), coordinación del laboratorio y División de Sistemas de la UFPS |
| Autor | Kevin David Zorro Hernández, practicante de Ingeniería de Sistemas |
| Revisión | Ing. Arturo Zambrano Contreras |
| Normas de referencia | ISO/IEC/IEEE 12207:2017, proceso de transición (6.4.10); ISO/IEC/IEEE 14764:2022, traspaso al mantenimiento; ISO/IEC/IEEE 26514:2022 y 26511, estructura de la información para usuarios |

## Control de versiones

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 1.0 | 30/11/2026 | Kevin David Zorro Hernández | Primera versión, al cierre de la práctica. |

## Cómo mantener este documento al día

Este documento es la lista viva de lo que falta. Cuando se cierre un pendiente, cambie su estado en la ficha y en la matriz del capítulo 7, anote la fecha y suba la versión del documento. La fuente es `docs/pendientes-y-traspaso/estado-pendientes-y-traspaso.md` en el repositorio; las versiones en Word y PDF se generan a partir de ella.

# 1. Introducción

## 1.1 Propósito

Este documento deja constancia del estado en que se entrega la plataforma del Laboratorio de Simulación Clínica al terminar la práctica empresarial. Responde cuatro preguntas:

1. Qué quedó terminado y funcionando.
2. Qué quedó pendiente, por qué no se pudo cerrar y de quién depende cada pendiente.
3. Qué hay que hacer, paso a paso, para cerrar cada pendiente cuando llegue lo que falta.
4. Qué se entrega (código, servidor, accesos y documentación) y a quién acudir.

Su objetivo es que el laboratorio pueda operar y mantener la plataforma sin depender de la presencia del autor. El autor seguirá disponible para consultas (capítulo 10), pero nada de lo que sigue exige su intervención.

## 1.2 Alcance

Cubre la plataforma web (aplicación, base de datos y servidor sandbox `labSCPreApp`), su repositorio de código y su documentación. No reemplaza a los manuales: cada pendiente remite al manual que explica el procedimiento completo (índice en el capítulo 9).

## 1.3 Público

Está escrito para el ingeniero responsable del servidor y para quien coordine el laboratorio. Las fichas del capítulo 4 sirven también para tramitar cada pendiente con la División de Sistemas de la UFPS: dicen exactamente qué se necesita de ella.

## 1.4 Cómo leer los estados y responsables

| Término | Significado |
|---|---|
| **Terminado** | Hecho, probado y desplegado en el servidor. |
| **Listo, a la espera** | La parte del software está hecha; falta algo que entrega otra área. Cuando llegue, se cierra siguiendo los pasos de la ficha. |
| **Pendiente de operación** | Una tarea corta que hace el administrador en el servidor o en la plataforma. No requiere programar. |
| **Fase siguiente** | Funcionalidad que no entró en el alcance de esta práctica. Requiere desarrollo. |
| **Responsable** | Quien tiene que actuar para cerrar el pendiente. |
| **Depende de** | Lo que debe existir antes. |

# 2. Resumen del estado al cierre

La plataforma está **terminada, desplegada y en funcionamiento** en el servidor sandbox de la UFPS desde el 24 de noviembre de 2026. Cubre 70 de los 75 requerimientos funcionales, con unas 1.900 pruebas automatizadas en verde, evaluación de seguridad, auditoría de arquitectura y pruebas de rendimiento documentadas.

Lo que queda se divide así:

| Tipo | Cantidad | Depende de |
|---|---:|---|
| Listo, a la espera de otra área | 6 | División de Sistemas UFPS, ingeniero del servidor y laboratorio |
| Pendiente de operación | 5 | Administrador de la plataforma |
| Fase siguiente | 6 | Un desarrollador en una etapa futura |

**Ninguno de los pendientes externos depende del practicante.** En los seis casos el software ya está preparado y lo que falta es un recurso institucional: un dominio con `https`, el acceso a la base de datos institucional, la programación de copias en el servidor de base de datos, una cuenta de correo institucional, el permiso de grupo en el servidor y un ajuste de configuración de Nginx que requiere privilegios de administrador. Todos se solicitaron durante la práctica.

# 3. Lo que se entrega terminado

## 3.1 La plataforma

| Módulo | Estado |
|---|---|
| Portada pública administrable (escenarios, talleres, eventos, certificaciones, docentes, galería, equipamiento, video del hero) | Terminado |
| Entrada con correo y contraseña, recuperación por correo, sesión que vence a los 60 min sin actividad y a las 24 h | Terminado |
| Entrada con Google institucional | Terminado en el código; se activa con el dominio (P-01) |
| Solicitudes de escenario en dos fases (revisión y aprobación), con cruces de horario, capacidad y faltantes de inventario | Terminado |
| Preparación de escenarios, asignación de una a tres salas y aviso al docente por correo | Terminado |
| Inventario con estado funcional por unidades, historial y lista de reposición | Terminado |
| Evaluación de habilidades con checklist e intentos | Terminado |
| Formato de confidencialidad (carga, verificación, entrega en físico, retención de dos semestres) | Terminado |
| Periodo académico, bloqueos, sesiones apartadas, reprogramación y sustitución de docentes | Terminado |
| Usuarios y roles, roles con fecha de fin, docente supervisor | Terminado |
| Reportes en pantalla, PDF y Excel; bitácora de auditoría | Terminado |
| Sincronización con la base institucional (RF20) | Listo con datos simulados; espera la fuente real (P-02) |
| Código de sala opcional (PR 93) | Terminado y fusionado el 25/11/2026 |

## 3.2 El servidor

| Elemento | Estado |
|---|---|
| Servidor de aplicación `labSCPreApp` (Debian 13), usuario `deploy_dev` | Instalado |
| Aplicación en `/var/www/laboratorio`, Nginx con raíz en `public/`, PHP 8.3-FPM | Funcionando desde el 24/11/2026 |
| Base de datos PostgreSQL en `172.18.222.232` (base `laboratorio`, usuario `testlab`) | Migrada |
| Cron del usuario `deploy_dev`: cola de correos, tareas programadas y copia diaria | Instalado |
| Correo saliente | Funcionando y probado el 24/11/2026; sale de una cuenta provisional (P-04) |
| Cuentas de administrador | Kevin Zorro y Arturo Zambrano (la de Arturo sin contraseña aún, P-05) |
| Acceso | Por túnel SSH (`localhost:8080`) mientras no haya dominio (P-01) |

## 3.3 La documentación

Toda la documentación técnica vive en el repositorio y viaja con el código: `README.md`, `CLAUDE.md` (reglas del proyecto), 11 decisiones de arquitectura (`docs/decisions/`), requerimientos y matriz de trazabilidad, escenarios de calidad, guías de instalación (Docker y nativa), informe de seguridad, auditoría de arquitectura e informe de rendimiento. A eso se suman los cinco manuales del capítulo 9.

## 3.4 Herramientas para probar en el servidor

| Comando | Para qué |
|---|---|
| `./nativo.sh verificar` | Revisa la instalación: PHP, extensiones, conexión a la base, permisos, cron. |
| `php artisan correos:muestra correo@dominio` | Envía un ejemplar de cada uno de los 9 correos de la plataforma a un buzón real. |
| `php artisan demo:preparar correo@dominio --en-produccion` | Crea cuentas, materias, casos, salas y solicitudes de demostración para probar el flujo completo. Se borran con `--limpiar` (P-09). |

# 4. Pendientes que dependen de otras áreas

Cada ficha dice qué falta, por qué no se pudo cerrar durante la práctica, quién lo resuelve, qué quedó listo y qué pasos seguir.

## P-01. Dominio con `https`

| Campo | Detalle |
|---|---|
| Estado | Listo, a la espera |
| Responsable | División de Sistemas de la UFPS |
| Qué falta | Un dominio o subdominio (por ejemplo, `laboratorio.ufps.edu.co`) apuntando al servidor, con certificado `https` (en el proxy de la universidad o en el propio servidor, ADR 0006). |
| Por qué no se cerró | La asignación de dominios y certificados es de Sistemas; se solicitó y no se entregó antes del fin de la práctica. |
| Impacto mientras tanto | Solo se entra por túnel SSH. La entrada con Google no funciona (Google no acepta direcciones IP). La recuperación de contraseña funciona, pero el enlace del correo solo abre desde un equipo con el túnel. |
| Qué quedó listo | La entrada con correo y contraseña (ADR 0011) para no bloquear el uso; la configuración de `https`, cookies seguras y proxies de confianza solo espera los valores. |

**Pasos para cerrarlo** (detalle en el manual de instalación y despliegue):

1. Sistemas crea el dominio y el certificado.
2. En el `.env` del servidor: `APP_URL=https://<dominio>`, `SESSION_SECURE_COOKIE=true` y `PROXIES_DE_CONFIANZA=<IP del proxy>` si el `https` lo pone un proxy.
3. Para la entrada con Google: crear las credenciales OAuth en Google Cloud con la dirección de retorno `https://<dominio>/acceso/google/volver`, y llenar `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` y `GOOGLE_DOMINIO_INSTITUCIONAL=ufps.edu.co`.
4. Ejecutar `./nativo.sh actualizar` para recargar la configuración y `./nativo.sh verificar`.
5. Abrir `https://<dominio>`: la portada debe verse con estilos y `/acceso` debe mostrar el botón de Google.

## P-02. Datos institucionales para la sincronización de usuarios (RF20)

| Campo | Detalle |
|---|---|
| Estado | Listo, a la espera |
| Responsable | División de Sistemas de la UFPS, con el ingeniero del servidor |
| Qué falta | 1) el motor de la base institucional; 2) ruta de red desde el servidor; 3) un usuario de **solo lectura**; 4) la estructura de los datos: personas (correo, documento, código), programa y vigencia de matrícula o contrato. |
| Por qué no se cerró | Los datos institucionales son de Sistemas y no se entregó el acceso ni su formato durante la práctica. |
| Impacto mientras tanto | Las cuentas se crean a mano desde **Usuarios y roles** (manual del administrador, sección 6). La plataforma funciona igual; solo no se actualiza sola la vigencia de estudiantes y docentes. |
| Qué quedó listo | La sincronización completa (`usuarios:sincronizar`): altas, cambios, desactivación sin borrar, reactivación, roles permanentes y un freno que no aplica nada si una pasada fuera a desactivar demasiadas cuentas. Probada con una fuente simulada. |
| Propuesta técnica | Si la base institucional es PostgreSQL, conectarla con `postgres_fdw` desde `172.18.222.232` y exponer una vista de solo lectura. Así la aplicación lee de su propia base y no hace falta instalar otro controlador en el servidor de aplicación. |

**Pasos para cerrarlo** (detalle en el manual de base de datos):

1. Sistemas entrega los cuatro datos de la fila «Qué falta».
2. Un desarrollador escribe una clase que implemente `FuenteInstitucional` (traduce las columnas de la universidad a `PersonaInstitucional`) y la elige con `SINCRONIZACION_FUENTE`. El resto del código no cambia.
3. Probar a mano con `php artisan usuarios:sincronizar` y revisar el resultado.
4. Activar la pasada programada con `SINCRONIZACION_PROGRAMADA=true`.

## P-03. Copia de seguridad del servidor de base de datos

| Campo | Detalle |
|---|---|
| Estado | Listo, a la espera |
| Responsable | Ing. Arturo Zambrano Contreras (aceptó programarla) |
| Qué falta | Programar la copia de la base `laboratorio` en `172.18.222.232` y llevarla a un destino fuera del servidor. |
| Por qué no se cerró | El practicante no tiene acceso de administrador a esa máquina. |
| Impacto mientras tanto | Si el servidor de base de datos falla, se puede perder información. Es el pendiente de mayor riesgo. |
| Qué quedó listo | `./nativo.sh copia` hace un volcado (`pg_dump -Fc`) más los archivos públicos y privados, con sumas de verificación, y el cron lo corre a las 02:30 si `DIRECTORIO_COPIAS` está definido en el `.env`. |

**Pasos para cerrarlo** (detalle en el manual de operación y soporte):

1. Definir `DIRECTORIO_COPIAS` en el `.env` del servidor de aplicación, o programar `pg_dump` en el servidor de base de datos.
2. Copiar las copias a otra máquina (ADR 0007). Contienen datos personales (Ley 1581): carpeta de acceso restringido.
3. **Guardar el `.env` aparte de las copias.** Sin la `APP_KEY` no se pueden leer los documentos cifrados.
4. Hacer una restauración de prueba. Una copia que no se ha restaurado nunca no es una copia confiable.

## P-04. Correo institucional para los envíos (no-reply)

| Campo | Detalle |
|---|---|
| Estado | Listo, a la espera |
| Responsable | Laboratorio y División de Sistemas |
| Qué falta | Una cuenta institucional del laboratorio (idealmente `no-reply` o la del laboratorio) con verificación en dos pasos y una **contraseña de aplicación**. Si la universidad no permite contraseñas de aplicación, autorizar la IP del servidor en el relay de Google Workspace (`smtp-relay.gmail.com`). |
| Por qué no se cerró | No se entregó una cuenta institucional. Para poder probar y poner en marcha la plataforma, los correos salen **provisionalmente desde la cuenta personal de Gmail del practicante**. |
| Impacto mientras tanto | Los correos llegan, pero con un remitente personal. Si esa contraseña de aplicación se revoca, los correos dejan de salir sin aviso. **No debe quedar así en producción.** |
| Qué quedó listo | Todo se configura con las variables `MAIL_*`; cambiar de cuenta no requiere programar. |

**Pasos para cerrarlo:**

1. Obtener la cuenta y su contraseña de aplicación.
2. En el `.env`: `MAIL_USERNAME`, `MAIL_PASSWORD`, `MAIL_FROM_ADDRESS` y, si aplica, `MAIL_HOST=smtp-relay.gmail.com`.
3. `./nativo.sh actualizar` y luego `php artisan correos:muestra <un buzón de prueba>` para confirmar.
4. Avisar al practicante para que revoque la contraseña de aplicación de su cuenta personal.

## P-05. Contraseña del administrador Arturo Zambrano

| Campo | Detalle |
|---|---|
| Estado | Pendiente de operación |
| Responsable | Ing. Arturo Zambrano Contreras |
| Qué falta | Que el ingeniero fije la contraseña de su cuenta de administrador (`arturozc@ufps.edu.co`). |
| Por qué no se cerró | Por seguridad, el practicante no fija contraseñas ajenas. Se acordó que el ingeniero la ponga él mismo con «¿Olvidó su contraseña?» cuando haya dominio. |
| Opciones | **Ahora:** con el túnel abierto, entrar a `/acceso/recuperar` y seguir el enlace del correo, o desde la consola: `php artisan usuarios:contrasena arturozc@ufps.edu.co`. **Con dominio:** desde `/acceso/recuperar` en cualquier equipo. |

## P-06. Usuario del servidor en el grupo `www-data`

| Campo | Detalle |
|---|---|
| Estado | Listo, a la espera |
| Responsable | Administrador del servidor (requiere `sudo`) |
| Qué falta | `usermod -aG www-data deploy_dev`, y después `./nativo.sh actualizar`. |
| Por qué no se cerró | `deploy_dev` no tiene `sudo`. |
| Impacto mientras tanto | Las carpetas `storage` y `bootstrap/cache` quedan escribibles por todos los usuarios del servidor, y la configuración en caché (con contraseñas) es legible por cualquier usuario. Aceptable en un sandbox, no en producción. |

## P-07. Límite de subida de archivos en Nginx

| Campo | Detalle |
|---|---|
| Estado | Listo, a la espera |
| Responsable | Administrador del servidor |
| Qué falta | Poner `client_max_body_size 36M;` en el bloque `server` de Nginx y recargarlo. |
| Por qué no se cerró | La configuración de Nginx requiere privilegios de administrador. |
| Impacto mientras tanto | Al subir un video (máximo 30 MB, 15 MB el del hero) Nginx responde «413 Request Entity Too Large». Las fotos sí suben. |

## P-08. Espacio en disco y destino de las copias

| Campo | Detalle |
|---|---|
| Estado | Listo, a la espera |
| Responsable | División de Sistemas |
| Qué falta | Confirmar el espacio disponible para videos y copias, y un destino fuera del servidor para las copias (va con P-03). |
| Impacto mientras tanto | Ninguno inmediato. Los videos de la portada y las copias son lo que más espacio ocupará con el tiempo. |

# 5. Pendientes de operación antes de cargar datos reales

Son tareas cortas del administrador. Ninguna requiere programar.

| ID | Tarea | Cómo | Cuándo |
|---|---|---|---|
| P-09 | Borrar los datos de demostración | `php artisan demo:preparar --limpiar --en-produccion`. Borra solo lo marcado `DEMO-` o `[Demo]`, incluido su rastro en la bitácora. Las alertas diarias de las 6 a. m. («Una sesión próxima no tiene formato intramural») vienen de esos datos y dejan de llegar. | **Antes** de cargar datos reales. Una cuenta demo que actuó sobre datos reales queda deshabilitada en vez de borrarse. |
| P-10 | Confirmar que el servidor tiene la última versión | `cd /var/www/laboratorio && ./nativo.sh actualizar && ./nativo.sh verificar` (incluye el código de sala opcional, PR 93). | Una vez, y después de cada cambio en GitHub. |
| P-11 | Abrir el periodo académico | En el panel, **Periodo académico › Abrir** (manual del administrador). Sin periodo abierto no se reciben formatos de confidencialidad. | Al empezar el semestre. |
| P-12 | Cargar el contenido real de la portada | Fotos, videos y textos desde `/admin` (manual del administrador, capítulo 7). Hoy la portada muestra su estado sin foto. | Cuando el laboratorio tenga el material. |
| P-13 | Crear las cuentas reales | Mientras no exista P-02, desde **Usuarios y roles**. | Antes de abrir el uso a docentes y estudiantes. |

# 6. Funcionalidades para una fase siguiente

No entraron en el alcance de la práctica. Están descritas en `docs/trazabilidad.md` con lo que hay hecho y lo que falta.

| Requerimiento | Qué falta |
|---|---|
| RF17 y RF08 | Galería de videos subidos al servidor (pantalla del ADMIN y sección en la portada). La subida de un video por bloque (RF76) ya existe. |
| RF09 | Formulario de información por taller. Hoy «Pedir información» abre un correo al laboratorio. Necesita además la cuenta de P-04. |
| RF30 (parcial) | En la revisión, avisar de cruces de horario y del estado del espacio físico (hoy avisa de faltantes de inventario). |
| Cambio de contraseña desde el panel | Hoy se cambia con «¿Olvidó su contraseña?». |
| Pruebas en el servidor real | Repetir las pruebas de rendimiento en el servidor institucional, probar en Firefox y Edge (RNF08) y montar un monitor externo de disponibilidad (RNF02). |
| Actualizaciones de dependencias | Dependabot abre PR solos. Los de versión menor se pueden fusionar si la CI está en verde. **No fusionar sin migración manual** los saltos mayores: Tailwind 3→4 (#97) y Vite 6→8 (#103). |

También siguen abiertas las preguntas de producto Q1 (tope de días del PDF de reportes) y Q3 (dirección de la política de datos), y las decisiones por defecto D2–D18 de `docs/trazabilidad.md`, que se aplican mientras el laboratorio no las corrija.

# 7. Matriz de pendientes y responsables

| ID | Pendiente | Tipo | Responsable | Depende de | Prioridad |
|---|---|---|---|---|---|
| P-03 | Copia de seguridad de la base | Externo | Ing. Zambrano | — | **Alta** |
| P-04 | Correo institucional | Externo | Laboratorio y Sistemas | — | **Alta** |
| P-09 | Borrar datos de demostración | Operación | Administrador | — | **Alta**, antes de datos reales |
| P-01 | Dominio con `https` | Externo | Sistemas UFPS | — | Alta |
| P-06 | Grupo `www-data` | Externo | Administrador del servidor | — | Media |
| P-07 | Límite de subida en Nginx | Externo | Administrador del servidor | — | Media |
| P-05 | Contraseña del ADMIN Zambrano | Operación | Ing. Zambrano | P-01 (opcional) | Media |
| P-02 | Datos institucionales (RF20) | Externo | Sistemas UFPS | Desarrollo corto | Media |
| P-10 | Última versión en el servidor | Operación | Administrador | — | Media |
| P-11 | Abrir el periodo académico | Operación | Administrador | — | Al empezar el semestre |
| P-12 | Contenido real de la portada | Operación | Laboratorio | Material | Baja |
| P-13 | Cuentas reales | Operación | Administrador | P-09 | Al abrir el uso |
| P-08 | Espacio en disco | Externo | Sistemas UFPS | — | Baja |

# 8. Traspaso

## 8.1 Qué se entrega y dónde está

| Elemento | Dónde | Observación |
|---|---|---|
| Código fuente | Repositorio GitHub `KevinZorro/practicasProfecionales`, rama `main` | Es público y está en la cuenta del practicante. **Recomendación:** que la UFPS lo copie a una cuenta u organización institucional, o que el practicante agregue al ingeniero como colaborador con permisos de administración. |
| Aplicación desplegada | `labSCPreApp`, `/var/www/laboratorio` | Actualizar siempre con `./nativo.sh actualizar`. |
| Configuración y secretos | `/var/www/laboratorio/.env` en el servidor | **Nunca** se suben al repositorio. Contiene `APP_KEY`, la contraseña de la base y la del correo. Guardar una copia segura fuera del servidor. |
| Base de datos | `172.18.222.232`, base `laboratorio`, usuario `testlab` | Contraseña solo en el `.env`. |
| Tareas programadas | Crontab de `deploy_dev` (`crontab -l`) | Cola de correos y programador cada minuto; copia a las 02:30. |
| Registros | `/var/www/laboratorio/storage/logs/` | Uno por día, se guardan 14 días. |
| Cuentas de administrador | Kevin Zorro y Arturo Zambrano | Ver P-05. Recomendación: retirar el rol ADMIN al practicante cuando el ingeniero ya haya entrado. |
| Correo saliente | Cuenta personal provisional | Ver P-04. |
| Documentación | Repositorio (`docs/`) y carpeta de manuales del proyecto | Índice en el capítulo 9. |

## 8.2 Lista de verificación del traspaso

| Verificación | Hecho |
|---|---|
| El ingeniero entra al servidor con `deploy_dev` y ejecuta `./nativo.sh verificar` sin errores. | ☐ |
| El ingeniero tiene una copia segura del `.env` fuera del servidor. | ☐ |
| El ingeniero entra a la plataforma con su propia cuenta de administrador (P-05). | ☐ |
| El ingeniero tiene acceso de administración al repositorio, o una copia institucional de él. | ☐ |
| El ingeniero tiene los cinco manuales del capítulo 9. | ☐ |
| Se acordó la fecha para programar la copia de la base (P-03). | ☐ |
| Se acordó quién solicita a Sistemas el dominio (P-01), los datos institucionales (P-02) y la cuenta de correo (P-04). | ☐ |

# 9. Índice de la documentación entregada

| Documento | Para quién | Qué cubre |
|---|---|---|
| Manual de usuario del administrador (v1.0) | ADMIN | Todas las funciones del rol ADMIN, paso a paso, con capturas. |
| Manual técnico de instalación y despliegue | Administrador del servidor | Servidor, PHP-FPM, Nginx, `nativo.sh`, el `.env`, actualizar desde GitHub y volver a una versión anterior. |
| Manual de operación y soporte | Administrador del servidor | Reiniciar servicios, registros, cron y alertas, correo, copias y restauración, dominio y `https`, y «si pasa X, haga Y». |
| Manuales de usuario por rol | Coordinación, administrativos, docentes, estudiantes y supervisores | Uso diario de la plataforma por cada rol. |
| Manual de base de datos | Administrador del servidor y desarrolladores | Tablas principales, conexión, limpieza de datos de demostración e integración con datos institucionales. |
| Este documento | Jefe inmediato y Sistemas | Estado, pendientes y traspaso. |

Además, en el repositorio: `README.md`, `CLAUDE.md`, `docs/despliegue-nativo.md`, `docs/requerimientos.md`, `docs/trazabilidad.md`, `docs/decisions/` (ADR 0001 a 0011), `docs/seguridad/`, `docs/auditoria-arquitectura.md` y `docs/rendimiento/`.

Las versiones en Word y PDF de los manuales se entregan en la carpeta `manuales/` del proyecto; sus fuentes están en `docs/` del repositorio.

# 10. Soporte y contacto

| Necesidad | A quién acudir |
|---|---|
| Uso de la plataforma | Manual del rol correspondiente; después, el administrador de la plataforma. |
| Servidor, dominio, `https`, red, copias, cuentas institucionales | División de Sistemas de la UFPS e Ing. Arturo Zambrano Contreras. |
| Errores del software o cambios | Quien mantenga el código, con la documentación del repositorio. |
| Consultas al autor | Kevin David Zorro Hernández. Sus datos de contacto (correo y teléfono) figuran en la versión firmada de este documento; no se publican en el repositorio. |

El autor se compromete a atender consultas por teléfono y, en lo posible, en persona. Este documento y los manuales existen para que la plataforma no dependa de esa disponibilidad.

Al reportar un problema, indique qué estaba haciendo, con qué rol, la fecha y hora, el mensaje exacto y, si puede, una captura. **Nunca envíe contraseñas** por correo ni por chat.

# 11. Acta de entrega

Con la firma de este documento se deja constancia de que la plataforma se entrega en el estado descrito, y de que los pendientes de los capítulos 4 a 6 quedan a cargo de los responsables indicados.

| | Entrega | Recibe |
|---|---|---|
| Nombre | Kevin David Zorro Hernández | Ing. Arturo Zambrano Contreras |
| Cargo | Practicante de Ingeniería de Sistemas | Jefe inmediato, Laboratorio de Simulación Clínica |
| Fecha | | |
| Firma | | |

# Anexo A. Comandos de referencia en el servidor

Se ejecutan como `deploy_dev` desde `/var/www/laboratorio`.

| Tarea | Comando |
|---|---|
| Actualizar a la última versión de GitHub | `./nativo.sh actualizar` |
| Revisar la instalación | `./nativo.sh verificar` |
| Reinstalar el cron | `./nativo.sh cron` |
| Hacer una copia ahora | `./nativo.sh copia` |
| Nombrar un administrador | `./nativo.sh administrador correo [nombre]` |
| Fijar o generar una contraseña | `php artisan usuarios:contrasena correo [--generar]` |
| Enviar los correos de muestra | `php artisan correos:muestra correo` |
| Borrar los datos de demostración | `php artisan demo:preparar --limpiar --en-produccion` |
| Ver los registros de hoy | `tail -n 100 storage/logs/laravel-$(date +%F).log` |

# Anexo B. Cronología de las entregas finales

| PR | Fecha | Entrega |
|---|---|---|
| 82 | 23/11/2026 | Instalación con un comando (Docker) y primer ADMIN desde la consola |
| 84 | 24/11/2026 | Despliegue nativo sin Docker (`nativo.sh`, ADR 0010) |
| 85, 86 | 24/11/2026 | Entrada con correo y contraseña, recuperación y enlaces con `APP_URL` (ADR 0011) |
| 87 | 24/11/2026 | `nativo.sh` no se queda en mantenimiento por archivos de PHP-FPM |
| 88 | 24/11/2026 | Vencimiento de la sesión (60 min sin actividad, 24 h máximo) |
| 89 | 24/11/2026 | Comando `correos:muestra` |
| 90, 91 | 24/11/2026 | Comando `demo:preparar` |
| 92 | 24/11/2026 | Ningún enlace sale sin el puerto de `APP_URL` |
| 93 | 25/11/2026 | Código de sala opcional |
| 94 | 26/11/2026 | Manual de usuario del administrador |
| 95 | 26/11/2026 | Actualización de `league/csv` por aviso de seguridad |
| 96 | 26/11/2026 | Capturas de la aplicación |

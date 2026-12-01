---
title: "Acta de entrega formal del software"
subtitle: "Plataforma del Laboratorio de Simulación Clínica"
organizacion: "Facultad de Ciencias de la Salud · Universidad Francisco de Paula Santander"
version: "1.3"
fecha: "1 de diciembre de 2026"
lang: es-CO
---

# Información del documento

## Identificación

| Campo | Valor |
|---|---|
| Título | Acta de entrega formal del software |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.3 |
| Entrega | Kevin David Zorro Hernández, practicante de Ingeniería de Sistemas |
| Recibe | Ing. Arturo Zambrano Contreras, jefe inmediato y administrador del servidor |
| Documento relacionado | Estado, pendientes y traspaso del sistema (v1.1) |
| Normas de referencia | ISO/IEC/IEEE 12207:2017, proceso de transición (6.4.10); ISO/IEC/IEEE 14764:2022, traspaso al mantenimiento |

## Control de versiones

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 1.0 | 30/11/2026 | Kevin David Zorro Hernández | Primera versión. |
| 1.1 | 01/12/2026 | Kevin David Zorro Hernández | El código y los manuales se entregan en un archivo zip, porque el ingeniero no usa GitHub. |
| 1.2 | 01/12/2026 | Kevin David Zorro Hernández | Nuevo capítulo 1: guardar el `.env` y la `APP_KEY` es el primer paso de la entrega. |
| 1.3 | 01/12/2026 | Kevin David Zorro Hernández | Se retira el capítulo 1: hoy la base solo tiene datos de prueba. La configuración y el correo se tratan en el capítulo 4. |

# 1. Propósito y alcance

Esta acta formaliza la entrega de la plataforma del Laboratorio de Simulación Clínica a la Universidad Francisco de Paula Santander. Hace tres cosas:

1. Explica **cómo se entrega el código fuente**: en un archivo zip con todo su historial, porque el ingeniero que lo recibe no tiene cuenta de GitHub.
2. Lista **todo lo que se entrega**: código, documentación, servidor, base de datos, configuración y cuentas, con un espacio para marcar cada elemento al recibirlo.
3. Deja **constancia firmada** de la entrega.

Lo que queda pendiente y de quién depende está en el documento *Estado, pendientes y traspaso del sistema*; esta acta no lo repite.

# 2. Cómo se entrega el código

El código se desarrolló en un repositorio de GitHub de la cuenta personal del practicante (`KevinZorro/practicasProfecionales`, público, unos 380 commits en `main` y 112 *pull requests* desde el 3 de septiembre de 2026). Como el ingeniero no usa GitHub, la entrega es un **archivo zip** que se envía por correo y no depende de ninguna cuenta:

| Contenido del zip | Qué es |
|---|---|
| `codigo/` | El código fuente completo de la rama `main`, listo para instalar o abrir en un editor. |
| `practicasProfecionales-historial-completo.bundle` | Una copia de Git con todas las ramas y todo el historial. Con ella se recupera el repositorio sin GitHub. |
| `manuales/` | Todos los manuales en Word y PDF. |
| `LEAME.md` | Qué contiene el zip y por dónde empezar. |
| `SHA256SUMS` | Sumas para comprobar que nada llegó dañado. |

El zip **no** contiene el `.env`, contraseñas ni datos de personas, ni las carpetas que se regeneran al instalar (`vendor/`, `node_modules/`). El `.env` se queda en el servidor (capítulo 4).

## 2.1 Comprobar lo recibido

```bash
unzip entrega-laboratorio-simulacion.zip -d entrega && cd entrega
sha256sum -c SHA256SUMS
git bundle verify practicasProfecionales-historial-completo.bundle
git clone practicasProfecionales-historial-completo.bundle laboratorio
```

En Windows, las mismas órdenes funcionan en *Git Bash*, que se instala con Git para Windows.

## 2.2 Dónde vivirá el código

| Opción | Qué implica |
|---|---|
| **A. Repositorio institucional** (recomendada) | La universidad crea un repositorio en el servicio que prefiera (una organización de GitHub, GitLab o un servidor Git propio) y le sube el historial del bundle. El servidor se apunta a él. Así el código deja de depender de la cuenta del practicante. Pasos: *Manual del desarrollador*, capítulo 3. |
| **B. Seguir con el repositorio actual** | El servidor sandbox actualiza hoy con `git pull` desde el repositorio público del practicante, y eso funciona sin cuenta mientras exista. Sirve mientras se arma la opción A. |
| **C. Solo el bundle** | Sin servicio de Git: las versiones nuevas se llevan al servidor en un bundle (*Manual del desarrollador*, sección 3.4). Funciona, pero sin revisión ni pruebas automáticas en línea. |

**Recomendación:** opción B desde hoy, para no detener nada, y opción A en cuanto la universidad elija dónde alojar el código. Si más adelante el ingeniero crea una cuenta de GitHub, el practicante puede **transferirle** el repositorio original (*Settings › Danger Zone › Transfer ownership*), lo que conserva además los *pull requests* y su discusión.

Guarde el zip en un medio de la universidad (unidad institucional o disco del laboratorio), no en una cuenta personal.

# 3. Inventario de lo que se entrega

Marque cada elemento al recibirlo. Los elementos con contraseñas **no** llevan la contraseña escrita: se entregan como indica el capítulo 4.

## 3.1 Código fuente

| Elemento | Detalle | Recibido |
|---|---|---|
| Zip de entrega | `entrega-laboratorio-simulacion.zip`, sha256: `____________` | ☐ |
| Código fuente | Carpeta `codigo/` del zip; último commit de `main`: `____________` | ☐ |
| Copia con historial | `practicasProfecionales-historial-completo.bundle` dentro del zip | ☐ |
| Dónde vivirá el código | Opción de la sección 2.2: ____ | ☐ |
| Integración continua | `.github/workflows/tests.yml`: pruebas, análisis estático, construcción Docker y copias. Corre sola en GitHub; en otro servicio se ejecutan las mismas comprobaciones a mano (*Manual del desarrollador*, sección 7.2). | ☐ |

## 3.2 Documentación

Todos los documentos están en Word y PDF en la carpeta `manuales/` del zip, y su fuente en Markdown en `docs/` del código.

| Documento | Recibido |
|---|---|
| Manual de usuario del administrador | ☐ |
| Manuales de usuario por rol (coordinador, administrativo, docente, supervisor, estudiante) | ☐ |
| Manual técnico de instalación y despliegue | ☐ |
| Manual de operación y soporte | ☐ |
| Manual técnico de la base de datos | ☐ |
| Manual del desarrollador | ☐ |
| Estado, pendientes y traspaso del sistema | ☐ |
| Documentación técnica del código: `README.md`, `CLAUDE.md`, `docs/` (requerimientos, trazabilidad, 11 ADR, seguridad, arquitectura, rendimiento) | ☐ |

## 3.3 Servidor y base de datos

| Elemento | Detalle | Recibido |
|---|---|---|
| Servidor de aplicación | `labSCPreApp` (172.18.223.17), Debian 13, usuario `deploy_dev` | ☐ |
| Aplicación instalada | `/var/www/laboratorio`, Nginx (raíz `public/`), PHP 8.3-FPM | ☐ |
| Tareas programadas | Crontab de `deploy_dev`: cola de correos, programador y, si `DIRECTORIO_COPIAS` está definido, copia diaria | ☐ |
| Base de datos | PostgreSQL en 172.18.222.232, base `laboratorio`, usuario `testlab` | ☐ |
| Archivo de configuración `.env` | `/var/www/laboratorio/.env` en el servidor, se queda en el servidor (capítulo 4) | ☐ |
| Archivos subidos | `storage/app/public` (portada) y `storage/app/private` (formatos firmados) | ☐ |

## 3.4 Cuentas y accesos

| Elemento | Situación | Acción al entregar | Hecho |
|---|---|---|---|
| Cuenta ADMIN del ingeniero en la plataforma | Creada, sin contraseña | El ingeniero la fija (pendiente P-05). | ☐ |
| Cuenta ADMIN del practicante en la plataforma | Activa | La universidad decide si se le retira el rol o se deshabilita la cuenta después de la entrega. | ☐ |
| Repositorio en GitHub | Cuenta del practicante, público | Según la opción de la sección 2.2. Si se crea el repositorio institucional, el practicante puede archivar o borrar el suyo cuando el servidor ya no lo use. | ☐ |
| Correo saliente | Contraseña de aplicación de la cuenta personal del practicante | Cambiar a una cuenta institucional (pendiente P-04) y avisar al practicante para revocarla. | ☐ |
| Usuario `deploy_dev` del servidor | Lo administra el ingeniero | Sin cambios. Si el practicante tenía acceso por clave SSH, el ingeniero la retira de `~/.ssh/authorized_keys`. | ☐ |
| Usuario `testlab` de la base | Lo administra el ingeniero | Recomendado: cambiar su contraseña después de la entrega y actualizar `DB_PASSWORD` en el `.env`. | ☐ |
| Credenciales de Google para la entrada institucional | No existen todavía | Se crean con el dominio (pendiente P-01), en una cuenta de la universidad. | ☐ |

# 4. Configuración, datos y correo

- **Los datos que hay hoy son de prueba.** Cuentas, solicitudes y formatos se crearon para probar el flujo; los de demostración se borran con `php artisan demo:preparar --limpiar --en-produccion` antes de cargar datos reales (pendiente P-09). Nada de lo que hay hoy se necesita conservar.
- **El `.env` se queda en el servidor**, en `/var/www/laboratorio/.env`, y no se envía por correo ni chat. Cuando haya datos reales, conviene guardar una copia aparte y no cambiar su `APP_KEY` (*Manual de operación*, sección 10.1).
- **El correo saliente usa hoy la cuenta personal del practicante.** Después de la entrega, el practicante revocará esa contraseña de aplicación y la plataforma dejará de enviar correos hasta que se configure una cuenta de la UFPS en el `.env` (*Manual de operación*, sección 9.3; pendiente P-04).
- Las contraseñas que conoció el practicante (la de `testlab` y la del correo) se cambian después de la entrega.

# 5. Constancia de la entrega

Con la firma de esta acta, las partes dejan constancia de que:

1. Se entregaron los elementos marcados en el inventario del capítulo 3.
2. El código, la documentación y la configuración de la plataforma quedan bajo la custodia de la Universidad Francisco de Paula Santander, a través del Laboratorio de Simulación Clínica.
3. Los pendientes descritos en el documento *Estado, pendientes y traspaso del sistema* quedan a cargo de los responsables allí indicados.
4. El funcionamiento y el mantenimiento de la plataforma no dependen del practicante, que no seguirá en el laboratorio.

**Observaciones:**

______________________________________________________________________________

______________________________________________________________________________

______________________________________________________________________________

| | Entrega | Recibe |
|---|---|---|
| Nombre | Kevin David Zorro Hernández | Ing. Arturo Zambrano Contreras |
| Cargo | Practicante de Ingeniería de Sistemas | Jefe inmediato, Laboratorio de Simulación Clínica |
| Documento de identidad | | |
| Fecha | | |
| Firma | | |

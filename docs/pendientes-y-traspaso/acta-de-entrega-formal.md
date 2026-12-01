---
title: "Acta de entrega formal del software"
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
| Título | Acta de entrega formal del software |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.0 |
| Entrega | Kevin David Zorro Hernández, practicante de Ingeniería de Sistemas |
| Recibe | Ing. Arturo Zambrano Contreras, jefe inmediato y administrador del servidor |
| Documento relacionado | Estado, pendientes y traspaso del sistema (v1.0) |
| Normas de referencia | ISO/IEC/IEEE 12207:2017, proceso de transición (6.4.10); ISO/IEC/IEEE 14764:2022, traspaso al mantenimiento |

## Control de versiones

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 1.0 | 30/11/2026 | Kevin David Zorro Hernández | Primera versión. |

# 1. Propósito y alcance

Esta acta formaliza la entrega de la plataforma del Laboratorio de Simulación Clínica a la Universidad Francisco de Paula Santander. Hace tres cosas:

1. Explica **cómo accede la universidad al código fuente**, que hoy está en la cuenta personal de GitHub del practicante, y recomienda la forma de hacerlo.
2. Lista **todo lo que se entrega**: código, documentación, servidor, base de datos, configuración y cuentas, con un espacio para marcar cada elemento al recibirlo.
3. Deja **constancia firmada** de la entrega.

Lo que queda pendiente y de quién depende está en el documento *Estado, pendientes y traspaso del sistema*; esta acta no lo repite.

# 2. Dónde está el código hoy

| Dato | Valor |
|---|---|
| Plataforma | GitHub |
| Repositorio | `KevinZorro/practicasProfecionales` (https://github.com/KevinZorro/practicasProfecionales) |
| Propietario | Cuenta personal del practicante (`KevinZorro`) |
| Visibilidad | Público |
| Rama principal | `main`. Es la que está desplegada en el servidor. |
| Historial | Unos 440 commits y más de 100 pull requests, desde el 27 de agosto de 2026 |
| Secretos en el repositorio | Ninguno. Las contraseñas y claves solo están en el `.env` del servidor. La integración continua no usa secretos. |

**El problema que resuelve esta acta:** mientras el repositorio esté solo en la cuenta personal del practicante, la universidad depende de esa cuenta para modificar el código. La sección 3 explica cómo cambiar eso.

# 3. Cómo accede la universidad al código

Hay tres formas. No se excluyen entre sí.

| Opción | Qué obtiene la universidad | Ventajas | Desventajas |
|---|---|---|---|
| **A. Transferir el repositorio** a una cuenta u organización de la UFPS | La propiedad completa: historial, pull requests, configuración y control de acceso. | La universidad es la dueña. No depende de nadie. Los enlaces antiguos siguen funcionando porque GitHub redirige. | Requiere que exista la cuenta u organización de destino. |
| **B. Agregar al ingeniero como colaborador** | Puede subir cambios, fusionar pull requests y crear ramas. | Inmediato: se hace en dos minutos. | El dueño sigue siendo el practicante. En una cuenta personal, un colaborador no puede cambiar la configuración del repositorio, borrarlo ni transferirlo. |
| **C. Copia completa con historial** (archivo *bundle* de Git) | Una copia fiel del código y de todo su historial, sin depender de GitHub. | Sirve de respaldo aunque se pierda el acceso a GitHub. | No incluye pull requests, comentarios ni configuración de GitHub. No se actualiza sola. |

## 3.1 Recomendación

**Hacer las tres, en este orden:**

1. **Hoy, opción B**, para que el ingeniero tenga acceso inmediato.
2. **Hoy, opción C**, como respaldo físico que se entrega con esta acta.
3. **En cuanto exista la cuenta u organización de la UFPS, opción A.** Es la única que deja la propiedad en la universidad. Después de transferirlo, el practicante puede quedar como colaborador para dar soporte, si la universidad lo autoriza.

Si la universidad no va a crear una organización, la alternativa es transferir el repositorio a la cuenta de GitHub del ingeniero.

## 3.2 Opción A: transferir el repositorio

**Antes de empezar**, la universidad crea el destino:

- **Organización** (recomendado): en GitHub, el ingeniero entra con su cuenta y va a su foto › **Your organizations** › **New organization**, elige el plan gratuito y le pone un nombre, por ejemplo `ufps-laboratorio-simulacion`. Así varias personas pueden administrar el repositorio, y nadie depende de una cuenta personal.
- **O una cuenta personal** del ingeniero, si se prefiere.

**Pasos del practicante** (dueño actual):

1. Si el destino es una organización, el ingeniero lo invita como miembro con permiso para crear repositorios, o le da el rol de *Owner* durante la transferencia.
2. Entrar a https://github.com/KevinZorro/practicasProfecionales › **Settings** › **General**.
3. Bajar hasta **Danger Zone** › **Transfer ownership** › **Transfer**.
4. Escribir el nombre de la organización o de la cuenta de destino y confirmar escribiendo `KevinZorro/practicasProfecionales`.
5. Si el destino es una cuenta personal, el ingeniero recibe un correo de GitHub y debe **aceptar la transferencia** desde ese correo.

**Después de la transferencia**, el nuevo dueño revisa:

| Revisión | Dónde |
|---|---|
| El repositorio aparece en el destino y la dirección antigua redirige. | https://github.com/KevinZorro/practicasProfecionales |
| Quién tiene acceso, y si el practicante queda como colaborador o no. | **Settings** › **Collaborators and teams** |
| Que GitHub Actions esté habilitado y la CI corra en el siguiente pull request. | **Settings** › **Actions** › **General** |
| Que Dependabot siga activo. | **Settings** › **Code security** |
| Cambiar la dirección de origen en el servidor (ver abajo). | Consola del servidor |

En el servidor, el código se descargó de la dirección antigua. GitHub redirige, pero conviene apuntar a la nueva:

```bash
cd /var/www/laboratorio
git remote set-url origin https://github.com/<organizacion>/practicasProfecionales.git
git remote -v                      # debe mostrar la dirección nueva
./nativo.sh verificar
```

**Visibilidad:** hoy el repositorio es público y no contiene secretos. La universidad puede volverlo privado en **Settings** › **General** › **Danger Zone** › **Change visibility**. Si lo hace, el servidor necesitará una credencial de solo lectura (una *deploy key*) para `./nativo.sh actualizar`, que la puede configurar el ingeniero en **Settings** › **Deploy keys**.

## 3.3 Opción B: agregar al ingeniero como colaborador

1. El ingeniero crea una cuenta en https://github.com si no la tiene, y le da su nombre de usuario al practicante.
2. El practicante entra a https://github.com/KevinZorro/practicasProfecionales › **Settings** › **Collaborators** › **Add people**, busca el usuario del ingeniero y pulsa **Add to repository**.
3. El ingeniero recibe un correo y acepta la invitación. También la ve en https://github.com/notifications.
4. Comprobación: el ingeniero puede crear una rama y fusionar un pull request.

## 3.4 Opción C: copia completa con historial

Con esta acta se entrega el archivo `practicasProfecionales-historial-completo.bundle`, que contiene todas las ramas y todo el historial del repositorio. Es un archivo de Git estándar.

**Para comprobar que el archivo está completo:**

```bash
git bundle verify practicasProfecionales-historial-completo.bundle
```

**Para recuperar el código desde el archivo:**

```bash
git clone -b main practicasProfecionales-historial-completo.bundle laboratorio
cd laboratorio
git log --oneline | head     # muestra los últimos cambios
```

**Para regenerarlo el día de la firma** (así incluye los últimos cambios), desde cualquier copia del repositorio:

```bash
git clone --mirror https://github.com/KevinZorro/practicasProfecionales.git
cd practicasProfecionales.git
git bundle create ../practicasProfecionales-historial-completo.bundle --branches --tags
sha256sum ../practicasProfecionales-historial-completo.bundle
```

Anote en el inventario (sección 4.1) el código del último commit de `main` (`git rev-parse main`) y la suma `sha256` del archivo. Guarde la copia en un medio de la universidad (unidad institucional o disco del laboratorio), no en una cuenta personal.

# 4. Inventario de lo que se entrega

Marque cada elemento al recibirlo. Los elementos con contraseñas **no** llevan la contraseña escrita: se entregan como indica la sección 5.

## 4.1 Código fuente

| Elemento | Detalle | Recibido |
|---|---|---|
| Repositorio en GitHub | `KevinZorro/practicasProfecionales`, acceso según la sección 3 (opción: ____) | ☐ |
| Rama desplegada | `main`, último commit a la fecha de la firma: `____________` | ☐ |
| Copia con historial | `practicasProfecionales-historial-completo.bundle`, sha256: `____________` | ☐ |
| Integración continua | GitHub Actions (`.github/workflows/tests.yml`): pruebas, análisis estático, construcción Docker y copias | ☐ |

## 4.2 Documentación

| Documento | Dónde | Recibido |
|---|---|---|
| Manual de usuario del administrador (v1.0) | Carpeta `manual-admin/` del proyecto y `docs/manual-administrador/` | ☐ |
| Manual técnico de instalación y despliegue | Carpeta `manuales/` del proyecto y `docs/` | ☐ |
| Manual de operación y soporte | Carpeta `manuales/` del proyecto y `docs/` | ☐ |
| Manuales de usuario por rol | Carpeta `manuales/` del proyecto y `docs/` | ☐ |
| Manual de base de datos | Carpeta `manuales/` del proyecto y `docs/` | ☐ |
| Estado, pendientes y traspaso del sistema | Carpeta `manuales/` del proyecto y `docs/pendientes-y-traspaso/` | ☐ |
| Documentación técnica del repositorio | `README.md`, `CLAUDE.md`, `docs/` (requerimientos, trazabilidad, 11 ADR, seguridad, arquitectura, rendimiento, despliegue nativo) | ☐ |
| Capturas de la aplicación | `docs/capturas/` | ☐ |

## 4.3 Servidor y base de datos

| Elemento | Detalle | Recibido |
|---|---|---|
| Servidor de aplicación | `labSCPreApp` (172.18.223.17), Debian 13, usuario `deploy_dev` | ☐ |
| Aplicación instalada | `/var/www/laboratorio`, Nginx (raíz `public/`), PHP 8.3-FPM | ☐ |
| Tareas programadas | Crontab de `deploy_dev`: cola de correos, programador y copia diaria | ☐ |
| Base de datos | PostgreSQL en 172.18.222.232, base `laboratorio`, usuario `testlab` | ☐ |
| Archivo de configuración `.env` | `/var/www/laboratorio/.env` en el servidor, más una copia segura fuera de él (sección 5) | ☐ |
| Archivos subidos | `storage/app/public` (portada) y `storage/app/private` (formatos firmados) | ☐ |

## 4.4 Cuentas y accesos

| Elemento | Situación | Acción al entregar | Hecho |
|---|---|---|---|
| Cuenta ADMIN del ingeniero en la plataforma | Creada, sin contraseña | El ingeniero la fija (pendiente P-05). | ☐ |
| Cuenta ADMIN del practicante en la plataforma | Activa | La universidad decide si se le retira el rol o se deshabilita la cuenta después de la entrega. | ☐ |
| Repositorio en GitHub | Cuenta del practicante | Opciones A, B y C de la sección 3. | ☐ |
| Correo saliente | Contraseña de aplicación de la cuenta personal del practicante | Cambiar a una cuenta institucional (pendiente P-04) y avisar al practicante para revocarla. | ☐ |
| Usuario `deploy_dev` del servidor | Lo administra el ingeniero | Sin cambios. Si el practicante tenía acceso por clave SSH, el ingeniero la retira de `~/.ssh/authorized_keys`. | ☐ |
| Usuario `testlab` de la base | Lo administra el ingeniero | Recomendado: cambiar su contraseña después de la entrega y actualizar `DB_PASSWORD` en el `.env`. | ☐ |
| Credenciales de Google para la entrada institucional | No existen todavía | Se crean con el dominio (pendiente P-01), en una cuenta de la universidad. | ☐ |

# 5. Entrega segura de la configuración y las contraseñas

El archivo `.env` contiene la clave de la aplicación (`APP_KEY`), la contraseña de la base de datos y la del correo. **Sin la `APP_KEY` no se pueden leer los documentos cifrados**, así que perderla es perder datos.

1. **No enviar el `.env` ni contraseñas por correo, WhatsApp ni chat**, y no escribirlas en esta acta.
2. El ingeniero ya tiene acceso al servidor: puede copiar el `.env` él mismo con `scp deploy_dev@172.18.223.17:/var/www/laboratorio/.env .` o abrirlo en la consola.
3. Guardar una copia del `.env` en un lugar seguro de la universidad, **separado de las copias de la base de datos**: un gestor de contraseñas institucional, o una memoria USB cifrada guardada bajo llave.
4. Después de la entrega, cambiar las credenciales que conoció el practicante: la contraseña de `testlab` (pendiente para Sistemas) y la del correo, cuando se pase a la cuenta institucional. **No cambiar la `APP_KEY`.**

# 6. Constancia de la entrega

Con la firma de esta acta, las partes dejan constancia de que:

1. Se entregaron los elementos marcados en el inventario de la sección 4.
2. El código, la documentación y la configuración de la plataforma quedan bajo la custodia de la Universidad Francisco de Paula Santander, a través del Laboratorio de Simulación Clínica.
3. Los pendientes descritos en el documento *Estado, pendientes y traspaso del sistema* quedan a cargo de los responsables allí indicados.
4. El practicante queda disponible para consultas en los términos que acuerden las partes, sin que el funcionamiento de la plataforma dependa de él.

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

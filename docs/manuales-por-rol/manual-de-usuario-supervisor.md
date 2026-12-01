---
title: "Manual de usuario: Docente supervisor"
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
| Título | Manual de usuario: Docente supervisor |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.0 |
| Versión del software descrita | Rama principal del repositorio a 30 de noviembre de 2026 |
| Rol en la plataforma | Docente supervisor |
| Público | Docentes a quienes el administrador de la plataforma les asignó la supervisión de otros docentes |
| Autor | Kevin David Zorro Hernández, practicante de Ingeniería de Sistemas |
| Revisión | Ing. Arturo Zambrano Contreras, jefe inmediato |
| Normas de referencia | ISO/IEC/IEEE 26514:2022 (diseño y desarrollo de información para usuarios), ISO/IEC/IEEE 26511 y 26512 (gestión y adquisición de información para usuarios) |

## Control de versiones

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 1.0 | 30/11/2026 | Kevin David Zorro Hernández | Primera versión, escrita a partir del código de la plataforma y con capturas tomadas de la aplicación con datos de prueba. |

## Cómo mantener este manual al día

Este manual describe la plataforma tal como está en el código. Cuando cambie una pantalla o una regla que aquí se explica, actualice la sección correspondiente, suba la versión del documento y anote el cambio en la tabla de control de versiones. La fuente está en la carpeta `docs/manuales-por-rol/` del repositorio; las versiones en Word y PDF se generan a partir de ella (ver el `README.md` de esa carpeta).

Las capturas se tomaron con datos de prueba: los nombres de personas, materias y fechas que aparecen en ellas son inventados.

# 1. Introducción

## 1.1 Propósito

Este manual explica cómo usar la plataforma del Laboratorio de Simulación Clínica con el rol de **Docente supervisor**: consultar, en pantalla, PDF y Excel, los resultados de las evaluaciones de habilidades que hicieron los docentes a su cargo.

## 1.2 Alcance

Cubre todo lo que puede hacer el rol Docente supervisor, que es de solo consulta. Si usted también dicta clases, sus tareas como docente están en el *Manual de usuario: Docente*.

## 1.3 Público objetivo

Docentes supervisores de la Facultad de Ciencias de la Salud. Solo se asume que saben usar un navegador y el correo.

## 1.4 Cómo está organizado

| Capítulo | Contenido |
|---|---|
| 2. Convenciones | Cómo leer los pasos y avisos. |
| 3. Antes de empezar | Requisitos y dirección de acceso. |
| 4. El rol Docente supervisor | Qué hace, qué no hace y su menú. |
| 5. Entrar, salir y la sesión | Entrada, contraseña, sesión y cambio de rol. |
| 6. Pantalla «Hoy» | Sus docentes a cargo. |
| 7. Evaluaciones de mis docentes | Consultar, filtrar y descargar. |
| 8. Mensajes y solución de problemas | Mensajes frecuentes. |
| 9. Preguntas frecuentes | Respuestas cortas. |
| 10. Glosario | Términos del laboratorio. |
| 11. Soporte y contacto | A quién acudir. |

# 2. Convenciones del manual

| Convención | Significado |
|---|---|
| **Negrita** | Nombre de un botón, enlace, campo o sección tal como aparece en la pantalla. Ejemplo: pulse **Guardar**. |
| `Texto monoespaciado` | Algo que se escribe tal cual: una dirección o un valor. |
| Menú › Opción | Camino de navegación en el menú lateral. |
| *Nota* | Información útil que no cambia el resultado. |
| *Importante* | Algo que, si se ignora, produce un error o una pérdida de datos. |
| Pasos numerados | Se hacen en orden. Cada procedimiento dice al final qué resultado debe ver. |

# 3. Antes de empezar

## 3.1 Requisitos

- Un computador o celular con un navegador actual (Chrome, Edge, Firefox o Safari, en sus versiones de los últimos dos años).
- Conexión a la red desde la que se alcanza el servidor de la plataforma.
- Una cuenta en la plataforma con el rol de **Docente supervisor**. La cuenta la crea el laboratorio (o llega desde la base de datos de la universidad cuando esa conexión exista); nadie se registra por su cuenta.
- Acceso al correo de esa cuenta, para elegir o recuperar la contraseña y recibir los avisos.
- Que el administrador de la plataforma le haya asignado los docentes que supervisa.

## 3.2 Dirección de acceso

La plataforma se abre en la dirección que entregue el laboratorio. Mientras el servidor no tenga dominio propio con `https`, se entra por la dirección que indique el área de sistemas. *Importante:* use siempre la dirección exacta que le dieron; si la abre por otra (por ejemplo, por la IP sin el puerto), la página puede salir sin estilos.

| Dirección | Qué es |
|---|---|
| `/` | Portada pública del laboratorio. No pide sesión. |
| `/acceso` | Pantalla de entrada. |
| `/panel` | Panel interno: la pantalla **Hoy** y el menú lateral. |

# 4. El rol Docente supervisor

## 4.1 Qué hace

El docente supervisor **consulta los resultados de las evaluaciones** que hicieron los docentes que el administrador de la plataforma le asignó, y los **descarga en PDF o Excel**.

**No** solicita escenarios, no evalúa, no ve el calendario ni el inventario y no firma el formato de confidencialidad con este rol. Tampoco elige a quién supervisa: eso lo hace el administrador de la plataforma.

## 4.2 Menú del docente supervisor

| Opción | Para qué | Capítulo |
|---|---|---|
| Hoy | Sus docentes a cargo y el enlace a sus evaluaciones. | 6 |
| Evaluaciones de mis docentes | Los resultados, con filtros y descargas. | 7 |

Si además tiene el rol Docente, cambie de rol con el selector del final del menú (sección 5.5).

# 5. Entrar, salir y la sesión

## 5.1 Entrar con correo y contraseña

![Pantalla de entrada en un computador.](img/acceso-escritorio.png)

1. Abra la dirección de la plataforma y pulse **Entrar**, o vaya directamente a `/acceso`.
2. En **Correo**, escriba el correo de su cuenta.
3. En **Contraseña**, escriba su contraseña.
4. Pulse **Entrar**.

**Resultado:** se abre el panel en la pantalla **Hoy**. Si había intentado abrir otra página antes de entrar, la plataforma lo lleva a esa página.

*Nota:* solo entran quienes ya tienen cuenta en la plataforma. Tener un correo de la universidad no basta.

## 5.2 Entrar con Google

Cuando el laboratorio tenga dominio con `https` y la entrada con Google esté configurada, la pantalla de entrada muestra también **Entrar con Google**, para entrar con la cuenta institucional. Mientras no esté configurada, ese botón no aparece y se entra con correo y contraseña.

## 5.3 Elegir o recuperar la contraseña

Sirve para quien olvidó su contraseña y para quien nunca ha tenido una (por ejemplo, una cuenta recién creada).

1. En la pantalla de entrada, pulse **¿Olvidaste tu contraseña?**.
2. Escriba el correo de la cuenta y pulse **Enviar el enlace**.
3. Abra el correo **Recupera tu contraseña** y pulse el enlace. Si no lo ve en uno o dos minutos, revise las carpetas de spam y promociones.
4. En **Contraseña nueva**, escriba una contraseña de **12 a 72 caracteres**. Una frase de varias palabras es fácil de recordar y difícil de adivinar.
5. Repítala en **Repítela** y pulse **Guardar la contraseña**.

**Resultado:** aparece el mensaje «Tu contraseña quedó guardada. Ya puedes entrar con ella.» y le llega el correo **Tu contraseña cambió**.

- El enlace vale **60 minutos** y sirve **una sola vez**. Si pide otro, el anterior deja de servir.
- Entre un envío y otro hay que esperar, y la espera crece con cada envío (1, 3, 5, 10… minutos).
- Al cambiar la contraseña se cierran las demás sesiones abiertas de esa cuenta.

## 5.4 Duración de la sesión

| Regla | Qué pasa |
|---|---|
| 60 minutos sin actividad | La sesión vence y hay que volver a entrar. |
| 24 horas desde que entró | La sesión se cierra aunque se esté usando. |
| Cuenta deshabilitada o sin vigencia institucional | Se cierra la sesión en la siguiente acción. |

*Nota:* si deja una pantalla abierta mucho tiempo y al pulsar un botón aparece un error de «página expirada» (419), recargue la página y, si hace falta, vuelva a entrar.

## 5.5 Cambiar de rol

Si su cuenta tiene más de un rol (por ejemplo, coordinación y docente), al final del menú lateral aparece un selector:

1. Abra el selector de rol.
2. Elija el rol con el que quiere trabajar y pulse **Cambiar**.

**Resultado:** el menú y los permisos cambian a los de ese rol. Si el rol es temporal, el menú muestra «Rol temporal · hasta el dd/mm/aaaa». Al entrar, la plataforma abre siempre con su rol permanente.

## 5.6 Salir

Pulse **Salir** al final del menú lateral. Cierre siempre la sesión en equipos compartidos.

# 6. Pantalla «Hoy»

![Pantalla «Hoy» del docente supervisor.](img/supervisor-01-hoy.png)

La tarjeta **Tus docentes supervisados** lista a los docentes que tiene a cargo, con el enlace **Ver sus evaluaciones**. Si dice «Todavía no tienes docentes a cargo», el administrador de la plataforma aún no se los ha asignado.

# 7. Evaluaciones de mis docentes

![Resultados de las evaluaciones de los docentes supervisados, con todo el historial.](img/supervisor-02-evaluaciones-de-mis-docentes.png)

## 7.1 Consultar

1. Abra **Evaluaciones de mis docentes**.
2. En **Periodo académico**, elija **Vigente** (el que está abierto), un periodo anterior o **Todo el historial**.
3. En **Docente**, deje **Todos los que superviso** o elija uno.

**Resultado:** debajo aparece cuántos resultados hay y cuántos docentes tiene a cargo, y una tarjeta por estudiante evaluado con:

- El nombre del estudiante, el tipo de evaluación, la materia y el número de **intento**.
- Quién evaluó y en qué fecha.
- El resultado (**Aprobado** o **No aprobado**).
- El checklist con los ítems que cumplió y las **Observaciones del docente**.

Solo aparecen evaluaciones **finalizadas**. Las que el docente tiene en borrador no se ven.

*Nota:* si una sesión cambió de docente, la evaluación es de quien la dictó.

## 7.2 Descargar

Con los filtros elegidos, pulse **Excel** o **PDF**. La descarga trae exactamente lo que ve en pantalla. Cada descarga queda registrada en la bitácora del laboratorio.

*Nota:* el PDF tiene un tope de filas porque el servidor tarda en generarlo; si el reporte es muy grande, descargue el Excel.

# 8. Mensajes y solución de problemas

## 8.1 Al entrar

| Mensaje o síntoma | Causa | Qué hacer |
|---|---|---|
| «El correo o la contraseña no son correctos.» | Correo o contraseña mal escritos, o la cuenta todavía no tiene contraseña. | Revise el correo. Si no recuerda la contraseña o nunca la eligió, use «¿Olvidaste tu contraseña?». |
| «Demasiados intentos. Vuelve a intentarlo en N segundos.» | Más de 5 intentos por minuto, o más de 20 en 15 minutos. | Espere el tiempo indicado. Si no fue usted, cambie la contraseña. |
| «Tu cuenta está deshabilitada en la plataforma…» | El administrador de la plataforma la deshabilitó. | Hable con el laboratorio. |
| «Tu vinculación con la institución no está vigente…» | La universidad ya no lo registra como vinculado. | Se corrige en la universidad, no en la plataforma. |
| «Este enlace ya no sirve» | El enlace de recuperación venció (60 minutos) o ya se usó. | Pulse **Pedir otro enlace**. |
| No llega el correo de recuperación. | Spam, espera entre envíos o el correo del servidor no está funcionando. | Revise spam y promociones; espere unos minutos. Si sigue sin llegar, avise al laboratorio. |
| La página sale sin estilos o los botones no responden. | Se abrió por una dirección distinta a la oficial. | Use la dirección oficial de la plataforma. |
| Error 419 (página expirada). | La pantalla estuvo abierta mucho tiempo, o hay dos cuentas en el mismo navegador. | Recargue y vuelva a entrar. Use una cuenta por navegador. |
| Error 403 (acceso negado). | El rol activo no tiene permiso para esa pantalla o acción. | Si tiene varios roles, cambie al rol correcto (sección 5.5). El intento queda registrado. |

## 8.2 En la consulta

| Mensaje o síntoma | Qué hacer |
|---|---|
| «Todavía no tienes docentes a tu cargo» | Pida al administrador de la plataforma que le asigne los docentes. |
| «No hay evaluaciones finalizadas» | Elija **Todo el historial** o un periodo anterior: puede que en el periodo vigente aún no haya evaluaciones finalizadas. |
| Falta un docente que usted supervisa. | Solo el administrador de la plataforma asigna o retira docentes supervisados. |

# 9. Preguntas frecuentes

**¿Puedo corregir un resultado?**
No. El rol es de solo consulta. El resultado lo decide el docente que evaluó y, una vez finalizada, la evaluación no se modifica.

**¿Por qué no veo una evaluación que ya se hizo?**
Porque el docente aún no la finaliza, o porque es de un periodo distinto al que está mirando.

**¿Puedo ver evaluaciones de docentes que no tengo asignados?**
No. Solo los que le asignó el administrador de la plataforma.

# 10. Glosario

| Término | Definición |
|---|---|
| Caso clínico / escenario clínico | La situación que se practica (atención de parto, herida por arma de fuego…). No es la sala. |
| Checklist | Lista de ítems que el docente marca al evaluar. |
| Docente supervisor | Docente que consulta los resultados de las evaluaciones de los docentes que el ADMIN le asignó. |
| Intento | Número de vez que un estudiante presenta la misma evaluación. |
| Periodo académico | Semestre que abre y cierra el laboratorio. Define la vigencia de los formatos de confidencialidad. |
| Rol activo | El rol con el que se trabaja en ese momento. |

# 11. Soporte y contacto

| Necesidad | A quién acudir |
|---|---|
| Dudas de uso de la plataforma | Este manual; después, el administrador de la plataforma del laboratorio. |
| Cuenta, roles, contraseña que no llega, cuenta deshabilitada | El administrador de la plataforma del laboratorio. |
| Servidor caído o correos que no salen | El administrador de la plataforma, que escala al área de sistemas de la UFPS. |

Al reportar un problema, indique: qué estaba haciendo, con qué rol, la fecha y hora, el mensaje exacto que vio y, si puede, una captura de pantalla. **Nunca envíe su contraseña** por correo ni por chat: nadie del laboratorio se la va a pedir.

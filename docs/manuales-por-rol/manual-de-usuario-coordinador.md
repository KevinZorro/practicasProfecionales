---
title: "Manual de usuario: Coordinación"
subtitle: "Plataforma del Laboratorio de Simulación Clínica"
organizacion: "Facultad de Ciencias de la Salud · Universidad Francisco de Paula Santander"
version: "1.1"
fecha: "1 de diciembre de 2026"
lang: es-CO
---

# Información del documento

## Identificación

| Campo | Valor |
|---|---|
| Título | Manual de usuario: Coordinación |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.1 |
| Versión del software descrita | Rama principal del repositorio a 30 de noviembre de 2026 |
| Rol en la plataforma | Coordinador |
| Público | Coordinación del laboratorio y personas a quienes se les delega el rol de coordinador |
| Autor | Kevin David Zorro Hernández, practicante de Ingeniería de Sistemas |
| Revisión | Ing. Arturo Zambrano Contreras, jefe inmediato |
| Normas de referencia | ISO/IEC/IEEE 26514:2022 (diseño y desarrollo de información para usuarios), ISO/IEC/IEEE 26511 y 26512 (gestión y adquisición de información para usuarios) |

## Control de versiones

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 1.0 | 30/11/2026 | Kevin David Zorro Hernández | Primera versión, escrita a partir del código de la plataforma y con capturas tomadas de la aplicación con datos de prueba. |
| 1.1 | 01/12/2026 | Kevin David Zorro Hernández | Las funciones heredadas del administrativo ya no se repiten: remiten a su manual. |

## Cómo mantener este manual al día

Este manual describe la plataforma tal como está en el código. Cuando cambie una pantalla o una regla que aquí se explica, actualice la sección correspondiente, suba la versión del documento y anote el cambio en la tabla de control de versiones. La fuente está en la carpeta `docs/manuales-por-rol/` del repositorio; las versiones en Word y PDF se generan a partir de ella (ver el `README.md` de esa carpeta).

Las capturas se tomaron con datos de prueba: los nombres de personas, materias y fechas que aparecen en ellas son inventados.

# 1. Introducción

## 1.1 Propósito

Este manual explica cómo usar la plataforma del Laboratorio de Simulación Clínica con el rol de **Coordinador**: aprobar o rechazar las solicitudes ya revisadas, bloquear el acceso al laboratorio, consultar las evaluaciones y la bitácora, y sacar reportes. Coordinación **hereda todo lo que hace el administrativo**; esas funciones están en el *Manual de usuario: Administrativo* y el capítulo 12 dice dónde.

## 1.2 Alcance

Cubre todo lo que puede hacer el rol Coordinador. Lo exclusivo del administrador de la plataforma (usuarios y roles, materias, casos clínicos, tipos de evaluación, salas, portada, nivel de fidelidad, depuración de datos) está en el *Manual de usuario del administrador*.

## 1.3 Público objetivo

La coordinación del laboratorio y quien reciba el rol de coordinador de forma temporal (por ejemplo, mientras la coordinadora está en consejo). Solo se asume que saben usar un navegador y el correo.

## 1.4 Cómo está organizado

| Capítulo | Contenido |
|---|---|
| 2 a 5 | Convenciones, requisitos, el rol y la entrada a la plataforma. |
| 6. Pantalla «Hoy» | Por aprobar, por revisar, escenarios de hoy y formatos. |
| 7. Aprobar o rechazar solicitudes | La decisión de coordinación. |
| 8. Bloqueos de acceso | Bloquear y levantar. |
| 9. Evaluaciones | Consultar todas las evaluaciones. |
| 10. Reportes | Uso, resultados, evaluaciones no registradas e insumos. |
| 11. Bitácora | Registro de auditoría. |
| 12. Lo que comparte con el administrativo | Dónde está cada función heredada y lo que solo coordinación puede hacer en ellas. |
| 13 a 17 | Correos, problemas, preguntas frecuentes, glosario y soporte. |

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
- Una cuenta en la plataforma con el rol de **Coordinador**. La cuenta la crea el laboratorio (o llega desde la base de datos de la universidad cuando esa conexión exista); nadie se registra por su cuenta.
- Acceso al correo de esa cuenta, para elegir o recuperar la contraseña y recibir los avisos.

## 3.2 Dirección de acceso

La plataforma se abre en la dirección que entregue el laboratorio. Mientras el servidor no tenga dominio propio con `https`, se entra por la dirección que indique el área de sistemas. *Importante:* use siempre la dirección exacta que le dieron; si la abre por otra (por ejemplo, por la IP sin el puerto), la página puede salir sin estilos.

| Dirección | Qué es |
|---|---|
| `/` | Portada pública del laboratorio. No pide sesión. |
| `/acceso` | Pantalla de entrada. |
| `/panel` | Panel interno: la pantalla **Hoy** y el menú lateral. |

# 4. El rol de coordinación

## 4.1 Qué hace

- **Aprueba o rechaza** las solicitudes que el personal administrativo ya revisó.
- **Bloquea** (y levanta el bloqueo) a estudiantes y docentes que no deben entrar al laboratorio.
- **Consulta** todas las evaluaciones de habilidades y la **bitácora**.
- **Saca reportes** en pantalla, PDF y Excel.
- Hace todo lo del **administrativo** y, además, **da de baja** unidades defectuosas y **cierra** la lista de insumos por pedir.

Lo que no hace: asignar o quitar roles, editar materias, casos clínicos, tipos de evaluación o salas, fijar el nivel de fidelidad ni depurar datos. Eso es del administrador de la plataforma.

## 4.2 El recorrido de una solicitud

1. El docente solicita: queda **Pendiente**.
2. El administrativo la revisa (**Revisada**) o la rechaza.
3. **Coordinación aprueba** (**Aprobada**) o rechaza. Si coordinación no está, puede hacerlo el administrador de la plataforma.
4. El administrativo asigna la sala y prepara el escenario.

**Sin revisión previa no aprueba nadie.** La única excepción son las sesiones apartadas antes del semestre, que nacen aprobadas.

## 4.3 Menú de coordinación

![Pantalla «Bloqueos de acceso», con el menú de coordinación y el selector de rol.](img/coordinador-03-bloqueos.png)

| Opción | Para qué | Capítulo |
|---|---|---|
| Hoy | Lo que espera su atención. | 6 |
| Calendario | Todas las sesiones. | 6 |
| Solicitudes | Bandeja: aprobar, rechazar y revisar. | 7 y 12 |
| Sesiones apartadas | Registro previo y formato intramural. | 16 |
| Preparaciones | Tablero del día. | 13 |
| Evaluaciones | Todas las evaluaciones registradas. | 9 |
| Inventario | Ítems, unidades, bajas y disponibilidad. | 17 |
| Insumos por pedir | Lista de reposición y su cierre. | 18 |
| Formatos de confidencialidad | Verificación y quién lo tiene al día. | 19 |
| Bloqueos de acceso | Bloquear y levantar. | 8 |
| Periodo académico | Abrir, cerrar y reabrir. | 20 |
| Bitácora | Registro de auditoría. | 11 |
| Reportes | Reportes en pantalla, PDF y Excel. | 10 |

Es común que la coordinadora tenga también el rol **Docente**: cambie de rol con el selector del final del menú (sección 5.5).

**Rol delegado.** Si el rol de coordinador se lo dieron con fecha de fin, el menú lo dice y vence solo al día siguiente de esa fecha. Lo que aprobó mientras lo tenía sigue aprobado.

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

# 6. Pantalla «Hoy» y calendario

![Pantalla «Hoy» de coordinación.](img/02-hoy-coordinacion.png)

Muestra lo que espera su atención:

- **Por aprobar:** solicitudes ya revisadas por un administrativo. Es lo primero.
- **Escenarios de hoy** y **Por revisar**, como el administrativo.
- **Formatos por verificar.**

El **Calendario** muestra todas las sesiones aprobadas del laboratorio; pulse una para ver su detalle.

# 7. Aprobar o rechazar solicitudes

![Expediente de una solicitud revisada, con el trámite y los botones Aprobar y Rechazar.](img/04-solicitud-por-aprobar.png)

## 7.1 Aprobar

1. Abra **Solicitudes** (filtro **Revisada**) o el bloque **Por aprobar** de **Hoy**, y pulse la solicitud.
2. Revise el detalle: docente, materia, escenario, fecha, estudiantes, equipos y el **Trámite** (quién la revisó y cuándo).
3. Si el expediente avisa que faltan unidades en esa franja, escriba en **Observaciones para el docente** qué falta. En ese caso son **obligatorias**; si no falta nada, son opcionales.
4. Pulse **Aprobar**.

**Resultado:** se crea la preparación del escenario, al docente le llega **Su solicitud de escenario fue aprobada** con las observaciones, y la aprobación queda en la bitácora.

## 7.2 Rechazar

1. En el expediente, pulse **Rechazar**.
2. Escriba el **Motivo del rechazo** (el docente lo ve en su historial y le llega por correo).
3. Pulse **Confirmar rechazo**.

Coordinación puede rechazar tanto una solicitud **Revisada** como una **Pendiente**.

*Nota:* una solicitud cuya fecha pasó sin resolverse está **vencida**: no se puede aprobar, solo rechazar para cerrarla.

*Nota:* si usted también es docente, puede aprobar su propia solicitud, porque siempre media la revisión administrativa.

# 8. Bloqueos de acceso

Quien está bloqueado **no puede ingresar al laboratorio ni ser evaluado**, y un docente bloqueado tampoco puede solicitar escenarios.

**Bloquear:**

1. Abra **Bloqueos de acceso**.
2. En **Buscar por nombre, correo o código**, escriba y pulse **Elegir** junto a la persona.
3. Escriba el **Motivo** (qué norma del reglamento incumplió, o la causal).
4. Pulse **Bloquear**.

**Resultado:** la persona aparece en **Bloqueos vigentes** y en las listas de sus sesiones como «Bloqueado por coordinación».

**Levantar:** pulse **Levantar** junto al bloqueo, escriba el motivo y confirme. Los bloqueos no se borran: quedan en el historial (casilla **Incluir los levantados**) y en la bitácora.

*Nota:* bloquear a un docente no cancela sus sesiones. Si hace falta, cambie el docente o reprograme la sesión (capítulo de novedades).

# 9. Evaluaciones

![Todas las evaluaciones registradas, vistas por coordinación.](img/coordinador-06-evaluaciones.png)

**Evaluaciones** muestra **Todas las evaluaciones** registradas por los docentes, con el tipo, el escenario, la materia, la fecha, el docente, cuántos estudiantes y el estado (**Borrador** o **Finalizada**). Pulse **Ver** para abrir una.

Coordinación consulta, pero no registra evaluaciones ni cambia resultados: el resultado lo decide siempre el docente, y una evaluación finalizada no se modifica.

# 10. Reportes

![Pantalla de reportes.](img/coordinador-05-reportes.png)

1. Abra **Reportes** y elija el reporte en las pastillas de arriba.
2. Elija **Desde** y **Hasta** y, si quiere, **Docente**, **Materia** y **Sala**.
3. Consulte el resultado en la tabla, o pulse **Descargar Excel** o **Descargar PDF**. **Quitar filtros** los limpia.

| Reporte | Contenido |
|---|---|
| Uso de escenarios clínicos | Sesiones, horas y estudiantes por docente, materia, caso clínico, sala y tipo de sesión. Solo solicitudes aprobadas. Las horas se cuentan a quien dictó. |
| Resultados de evaluación | Un renglón por estudiante evaluado, con su intento y su resultado. Solo evaluaciones finalizadas. |
| Evaluaciones no registradas | Sesiones de evaluación que ya pasaron y cuya evaluación no se registró o quedó en borrador. |
| Lista de insumos por pedir o reponer | Insumos de una lista cerrada. |

*Nota:* el **PDF** admite como máximo **31 días y 500 filas**. Para periodos más largos descargue el **Excel**, que no tiene ese tope. Cada exportación queda en la bitácora.

# 11. Bitácora

![Bitácora de auditoría.](img/coordinador-04-bitacora.png)

Registro de las acciones importantes: aprobaciones y rechazos, reprogramaciones, cambios de docente, retiros de estudiantes, retiros y bajas de unidades del inventario, bloqueos, cambios de roles, verificación, devolución y descarga de formatos, apertura y cierre de periodos, evaluaciones finalizadas, exportaciones de reportes y accesos negados.

Filtre por **Acción**, **Quién**, **Desde** y **Hasta**; **Limpiar filtros** los quita. Cada entrada muestra la acción, la fecha y hora, quién la hizo, la descripción y el motivo si lo hubo. La bitácora no se edita ni se borra desde la pantalla.

# 12. Lo que comparte con el administrativo

Coordinación hereda todos los permisos del administrativo: puede revisar solicitudes, preparar escenarios, gestionar el inventario, verificar formatos y el resto del trabajo operativo, aunque en el día a día lo hace el personal administrativo. Esas pantallas funcionan igual para los dos roles y están explicadas paso a paso en el *Manual de usuario: Administrativo*:

| Función | Manual del administrativo |
|---|---|
| Revisar solicitudes pendientes, rechazarlas y cerrar las vencidas | Capítulo 7 |
| Preparación de escenarios: asignar de una a tres salas, alistar el material, usarlo desde el celular | Capítulo 8 |
| Lista de una sesión: quién puede ingresar y por qué no | Capítulo 9 |
| Sustituir al docente o reprogramar una sesión aprobada | Capítulo 10 |
| Registrar sesiones apartadas antes del semestre y el formato intramural | Capítulo 11 |
| Inventario: ítems, unidades por estado y disponibilidad | Capítulo 12 |
| Insumos por pedir (lista de reposición) | Capítulo 13 |
| Verificar o devolver formatos de confidencialidad y registrar la entrega en papel | Capítulo 14 |
| Abrir, cerrar y reabrir el periodo académico | Capítulo 15 |

En esas pantallas, coordinación puede además lo siguiente, que el administrativo no puede:

- **Rechazar una solicitud ya revisada.** El administrativo rechaza en la primera fase; coordinación rechaza en las dos (capítulo 7 de este manual).
- **Dar de baja unidades defectuosas** en el inventario (botón **Dar de baja defectuoso**). La baja es definitiva: las unidades salen del total y no vuelven; el ítem no se borra porque el historial lo referencia.
- **Cerrar la lista de insumos por pedir.** Al cerrarla, las cifras quedan congeladas y no se puede volver a abrir. Solo las listas cerradas se descargan en Excel o PDF.
- **Decidir qué pasa con una sesión cuyo docente no puede ingresar** (formato vencido o bloqueo): la sesión no se cancela sola; coordinación decide si se reprograma o se sustituye al docente.

![Inventario visto por coordinación, con el botón para dar de baja unidades defectuosas.](img/coordinador-07-inventario-baja.png)

# 13. Correos de la plataforma

| Asunto | A quién | Cuándo |
|---|---|---|
| Su solicitud de escenario fue aprobada | Docente | Al aprobarla, con las observaciones. |
| Su solicitud de escenario fue rechazada | Docente | Al rechazarla (en cualquiera de las dos fases), con el motivo. |
| Sala asignada para su sesión / Cambió la sala de su sesión | Docente | Al asignar o cambiar la sala en la preparación. |
| Su sesión fue reprogramada | Docente | Al cambiar la fecha, la franja o el escenario. |
| Le asignaron una sesión por sustitución | Docente reemplazo | Al cambiar el docente de una sesión. |
| Una sesión próxima no tiene formato intramural (o «N sesiones próximas…») | Docente y administrativos activos | Cada día a las 6:00 a. m. |
| Recupera tu contraseña / Tu contraseña cambió | Dueño de la cuenta | Al pedir el enlace o cambiar la contraseña. |

Los correos se envían en segundo plano y suelen llegar en uno o dos minutos. Si un docente dice que no le llegó, pídale revisar spam; si el problema sigue, avise al administrador de la plataforma.

# 14. Mensajes y solución de problemas

## 14.1 Al entrar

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

## 14.2 Al aprobar, bloquear o sacar reportes

| Mensaje | Qué hacer |
|---|---|
| «Faltan unidades de algunos equipos en esa franja: escribe en las observaciones qué falta…» | Escriba en las observaciones qué falta y vuelva a pulsar **Aprobar**. |
| «El PDF admite rangos de hasta 31 días…» / «El reporte tiene más de 500 filas…» | Acorte el rango o descargue el Excel. |
| «Corrige los filtros para ver el reporte» | Revise que **Desde** no sea posterior a **Hasta**. |
| No encuentra a alguien para bloquear. | Solo aparecen estudiantes y docentes sin un bloqueo vigente. |

## 14.3 En la operación

| Mensaje | Qué hacer |
|---|---|
| «La fecha de esta solicitud (…) ya pasó: no se puede revisar ni aprobar…» | Recházela para cerrarla. |
| «… caben N personas y el grupo es de M estudiantes…» | Elija una sala más grande o únale otra (hasta tres). |
| «La sala … ya está ocupada el … por la solicitud #N.» | Elija otra sala libre en esa franja. |
| «Elige entre 1 y 3 salas…» | Marque al menos una sala y no más de tres. |
| «No se puede dar por preparado un escenario sin sala asignada.» | Asigne la sala primero. |
| «Solo se reprograma o se sustituye en una sesión aprobada que todavía no ha pasado.» | No aplica a esa sesión. |
| «Anote cómo y cuándo se le comunicó el cambio al docente.» | Llene la constancia de comunicación. |
| «Ese escenario clínico no está asociado a la materia de la sesión.» | Elija un escenario de esa materia, o pida al administrador de la plataforma que lo asocie. |
| «El formato intramural necesita al menos un insumo, equipo o simulador.» | Agregue al menos un elemento. |
| «Todo cambio de estado funcional necesita un motivo.» / «Hay que mover al menos una unidad.» | Escriba el motivo y una cantidad mayor que cero. |
| «El nivel de fidelidad de un simulador solo lo registra el ADMIN.» | Pídaselo al administrador de la plataforma. |
| «Esta lista ya está cerrada…» | Lo nuevo entra en la lista siguiente. |
| «La entrega en físico de este formato ya estaba registrada.» | Ya estaba recibida; no hay que hacer nada. |
| «El periodo … sigue abierto: ciérrelo antes de abrir otro.» | Cierre el periodo actual primero. |

# 15. Preguntas frecuentes

**Me voy de vacaciones. ¿Quién aprueba?**
El administrador de la plataforma puede aprobar las solicitudes revisadas, o delegar el rol de coordinador a otra persona con fecha de fin y motivo.

**¿Puedo aprobar una solicitud que nadie ha revisado?**
No. Aprobar exige que esté **Revisada**. Puede marcarla como revisada usted misma, porque coordinación hereda los permisos del administrativo, y luego aprobarla.

**¿Puedo cambiar el resultado de una evaluación?**
No. Lo decide el docente y, una vez finalizada, no se modifica.

**¿Puedo darle un rol a alguien?**
No. Asignar y quitar roles es solo del administrador de la plataforma.

**¿Cerrar la lista de insumos se puede deshacer?**
No. Al cerrarla, sus cifras quedan congeladas porque son el soporte de la carta de compra.

# 16. Glosario

| Término | Definición |
|---|---|
| Bitácora | Registro de auditoría de las acciones importantes. No se edita. |
| Bloqueo | Impedimento que pone coordinación o el ADMIN a un estudiante o docente para entrar al laboratorio. Se levanta, no se borra. |
| Caso clínico / escenario clínico | La situación que se practica (atención de parto, herida por arma de fuego…). No es la sala. |
| Checklist | Lista de ítems que el docente marca al evaluar. |
| Estado funcional | Situación de cada unidad del inventario: operativa, en revisión o defectuosa. |
| Formato de confidencialidad | Documento que firman estudiantes y docentes para entrar a las prácticas; incluye la autorización de captación de imágenes. Se renueva cada periodo académico. |
| Formato intramural | Documento de la sesión con los insumos, equipos y simuladores que usa. |
| Grupo | La parte de la clase que pasa a los simuladores en una sesión (A, B, C…). |
| Intento | Número de vez que un estudiante presenta la misma evaluación. |
| Periodo académico | Semestre que abre y cierra el laboratorio. Define la vigencia de los formatos de confidencialidad. |
| Preparación | Montaje físico del escenario antes de la clase. |
| Rol activo | El rol con el que se trabaja en ese momento. |
| Rol temporal | Rol con fecha de fin, que vence solo. |
| Sala | Espacio físico donde se monta el escenario. Una sesión usa de una a tres. |
| Sesión apartada | Sesión que se registra antes del semestre a partir del formato de coordinación; nace aprobada. |
| Simulador | Maniquí de baja, media o alta fidelidad. |
| Solicitud | Pedido de un docente para usar un escenario, de tipo práctica o evaluación. Estados: Pendiente, Revisada, Aprobada, Rechazada. |
| Vencida | Solicitud pendiente o revisada cuya fecha pasó sin resolverse. |

# 17. Soporte y contacto

| Necesidad | A quién acudir |
|---|---|
| Dudas de uso de la plataforma | Este manual; después, el administrador de la plataforma del laboratorio. |
| Cuenta, roles, contraseña que no llega, cuenta deshabilitada | El administrador de la plataforma del laboratorio. |
| Servidor caído o correos que no salen | El administrador de la plataforma, que escala al área de sistemas de la UFPS. |

Al reportar un problema, indique: qué estaba haciendo, con qué rol, la fecha y hora, el mensaje exacto que vio y, si puede, una captura de pantalla. **Nunca envíe su contraseña** por correo ni por chat: nadie del laboratorio se la va a pedir.

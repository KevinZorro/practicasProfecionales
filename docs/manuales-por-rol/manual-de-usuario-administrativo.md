---
title: "Manual de usuario: Administrativo"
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
| Título | Manual de usuario: Administrativo |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.0 |
| Versión del software descrita | Rama principal del repositorio a 30 de noviembre de 2026 |
| Rol en la plataforma | Administrativo |
| Público | Personal administrativo del laboratorio, incluidos pasantes con el rol temporal |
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

Este manual explica cómo usar la plataforma del Laboratorio de Simulación Clínica con el rol de **Administrativo**: revisar las solicitudes de los docentes, preparar los escenarios y asignar salas, registrar las sesiones apartadas, llevar el inventario y la lista de insumos por pedir, verificar los formatos de confidencialidad y abrir o cerrar el periodo académico.

## 1.2 Alcance

Cubre todo lo que puede hacer el rol Administrativo. Aprobar solicitudes, bloquear personas, ver la bitácora y sacar reportes es de coordinación y tiene su propio manual.

## 1.3 Público objetivo

Personal administrativo del laboratorio y pasantes que hacen ese trabajo (a quienes el administrador de la plataforma les da el rol con fecha de fin). Solo se asume que saben usar un navegador y el correo.

## 1.4 Cómo está organizado

| Capítulo | Contenido |
|---|---|
| 2 a 5 | Convenciones, requisitos, el rol y la entrada a la plataforma. |
| 6. Pantalla «Hoy» y calendario | Lo que espera su atención hoy. |
| 7. Revisar solicitudes | Bandeja, revisar, rechazar, vencidas. |
| 8. Preparación de escenarios | Sala, material y montaje. |
| 9. Lista de una sesión | Quién puede ingresar. |
| 10. Cambiar docente, fecha o escenario | Sustitución y reprogramación. |
| 11. Sesiones apartadas | Registro previo y formato intramural. |
| 12. Inventario | Ítems, unidades por estado y disponibilidad. |
| 13. Insumos por pedir | Lista de reposición y necesidades. |
| 14. Formatos de confidencialidad | Verificar, devolver y recibir en papel. |
| 15. Periodo académico | Abrir y cerrar el semestre. |
| 16 a 20 | Correos, problemas, preguntas frecuentes, glosario y soporte. |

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
- Una cuenta en la plataforma con el rol de **Administrativo**. La cuenta la crea el laboratorio (o llega desde la base de datos de la universidad cuando esa conexión exista); nadie se registra por su cuenta.
- Acceso al correo de esa cuenta, para elegir o recuperar la contraseña y recibir los avisos.

## 3.2 Dirección de acceso

La plataforma se abre en la dirección que entregue el laboratorio. Mientras el servidor no tenga dominio propio con `https`, se entra por la dirección que indique el área de sistemas. *Importante:* use siempre la dirección exacta que le dieron; si la abre por otra (por ejemplo, por la IP sin el puerto), la página puede salir sin estilos.

| Dirección | Qué es |
|---|---|
| `/` | Portada pública del laboratorio. No pide sesión. |
| `/acceso` | Pantalla de entrada. |
| `/panel` | Panel interno: la pantalla **Hoy** y el menú lateral. |

# 4. El rol Administrativo

## 4.1 Qué hace

El administrativo es quien mueve la operación diaria del laboratorio:

1. **Revisa** las solicitudes de los docentes: las acepta (pasan a coordinación) o las rechaza.
2. Cuando coordinación aprueba, **asigna la sala** (de una a tres), **alista el material** y **marca el montaje** como preparado.
3. **Reprograma** una sesión o **cambia su docente** cuando hace falta.
4. **Registra las sesiones apartadas** antes del semestre y su **formato intramural**.
5. **Lleva el inventario** por unidades y la **lista de insumos por pedir**.
6. **Verifica los formatos de confidencialidad** y recibe los que llegan en papel.
7. **Abre y cierra el periodo académico**.

Lo que no hace: aprobar solicitudes, dar de baja unidades defectuosas, cerrar la lista de reposición, fijar el nivel de fidelidad, bloquear personas, ver la bitácora ni sacar reportes.

## 4.2 Menú del administrativo

| Opción | Para qué | Capítulo |
|---|---|---|
| Hoy | Por revisar, escenarios de hoy y formatos por verificar. | 6 |
| Calendario | Todas las sesiones del laboratorio. | 6 |
| Solicitudes | Bandeja de solicitudes. | 7 |
| Sesiones apartadas | Registro previo al semestre y formato intramural. | 11 |
| Preparaciones | Tablero del día: sala, material y montaje. | 8 |
| Inventario | Ítems, unidades y disponibilidad. | 12 |
| Insumos por pedir | Lista de reposición. | 13 |
| Formatos de confidencialidad | Verificación y quién lo tiene al día. | 14 |
| Periodo académico | Abrir, cerrar y reabrir. | 15 |

**Rol temporal.** Si el rol se lo dieron con fecha de fin (por ejemplo, a un pasante), el menú lo dice: «Rol temporal · hasta el dd/mm/aaaa». Al día siguiente de esa fecha el rol deja de tener efecto solo. Lo que dejó a medias (por ejemplo, un montaje) lo continúa otro administrativo.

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

## 6.1 Pantalla «Hoy»

![Pantalla «Hoy» del administrativo.](img/administrativo-01-hoy.png)

Muestra lo que espera su atención:

- **Escenarios de hoy:** las sesiones aprobadas de hoy, con su hora, sala (o **Sin sala**) y estado del montaje, y el botón **Abrir el tablero**.
- **Por revisar:** solicitudes pendientes que esperan su revisión.
- **Formatos por verificar:** cuántos formatos de confidencialidad esperan, con el botón **Verificar**.

Si no hay nada, dice «Nada pendiente por ahora».

## 6.2 Calendario

![Calendario de escenarios aprobados.](img/03-calendario.png)

Muestra todas las sesiones aprobadas del laboratorio, de práctica y de evaluación. Pulse una para ver su detalle.

# 7. Revisar solicitudes

## 7.1 La bandeja

![Bandeja de solicitudes.](img/administrativo-02-bandeja.png)

**Solicitudes** muestra todas las solicitudes, ordenadas por la fecha de la práctica. Las pastillas filtran por **Todas**, **Pendiente**, **Revisada**, **Aprobada**, **Rechazada** y **Vencidas**.

Avisos que pueden aparecer arriba:

- «Hay N solicitudes vencidas…» con el enlace **Verlas**: su fecha pasó sin resolverse.
- «Hay N prácticas aprobadas sin unidades suficientes…»: algún equipo dejó de estar operativo después de aprobarlas. Están marcadas en la lista; qué hacer con ellas lo decide el laboratorio.

## 7.2 Revisar una solicitud pendiente

![Expediente de una solicitud pendiente, con los botones para revisarla o rechazarla.](img/administrativo-03-revisar.png)

1. Pulse la solicitud para abrir su expediente.
2. Revise el escenario, la fecha y hora, los **Equipos solicitados** (marcados si faltan unidades en esa franja), los **Estudiantes de la sesión** y las **Observaciones del docente**.
3. Si todo cuadra, pulse **Marcar como revisada**.

**Resultado:** la solicitud queda **Revisada** y pasa a coordinación para que la apruebe.

*Nota:* si el expediente avisa que «Se pidieron más unidades de las que quedan libres en esa franja», puede revisarla igual; coordinación decide si aprueba diciéndole al docente qué falta.

## 7.3 Rechazar una solicitud

1. En el expediente, pulse **Rechazar**.
2. Escriba el **Motivo del rechazo** (opcional, pero el docente lo verá en su historial y le llegará por correo).
3. Pulse **Confirmar rechazo**.

Usted solo rechaza solicitudes **Pendientes**. Una que ya marcó como revisada la resuelve coordinación (o el administrador de la plataforma).

## 7.4 Solicitudes vencidas

Una solicitud **Pendiente** o **Revisada** cuya fecha ya pasó está **vencida**: no se puede revisar ni aprobar. Si no se dictó, recházela para cerrarla. Use el filtro **Vencidas** de la bandeja para encontrarlas.

# 8. Preparación de escenarios

Cuando coordinación aprueba una solicitud, se crea su preparación. El tablero **Preparaciones** muestra lo aprobado para un día, por hora, y es donde se asigna la sala, se alista el material y se marca el montaje. Está pensado para usarse desde el celular mientras se prepara.

## 8.1 El tablero del día

1. Abra **Preparaciones**. Por defecto muestra hoy; cambie la **Fecha** o pulse **Hoy** para volver.
2. Cada tarjeta muestra la franja, el escenario, el docente que dicta, la materia, el tipo de sesión, el estado del montaje (**Pendiente**, **En preparación**, **Preparado**), los estudiantes, la sala y el avance del **Material alistado**.
3. Avisos de la tarjeta:
   - «El docente no puede ingresar» o «N estudiantes no pueden ingresar», con **Ver quiénes** (capítulo de la lista de la sesión).
   - «N elementos requieren al ingeniero (alta fidelidad)»: hay que llamarlo antes de montar.

## 8.2 Asignar la sala y preparar

![Tablero de preparación con el panel de montaje abierto.](img/administrativo-04-preparacion.png)

1. Pulse **Preparar escenario** en la tarjeta. Se abre el panel de montaje.
2. En **Sala**, marque una sala libre en esa franja. Si el grupo no cabe en una, marque **hasta tres** salas vecinas: se unen abriendo la cortina y la capacidad se suma. Las salas recomendadas para ese escenario lo dicen.
3. Pulse **Asignar** (o **Cambiar** si ya tenía sala).
   **Resultado:** al docente le llega el correo con la sala.
4. Pulse **Empezar el montaje**. El estado pasa a **En preparación**.
5. En **Material**, marque cada elemento a medida que lo alista. Lo que requiere al ingeniero va aparte y primero.
6. Si hay algo que el docente deba saber al llegar, escríbalo en **Observaciones del alistamiento** y pulse **Guardar observaciones**.
7. Cuando todo esté listo, pulse **Marcar como preparado**.

**Resultado:** el montaje queda **Preparado**, con la fecha y hora. Si hay que corregir algo, **Volver a en preparación**.

*Importante:* no se puede marcar como preparado un escenario sin sala asignada.

*Nota:* una preparación sin terminar la puede continuar cualquier otro administrativo: no queda "tomada" por quien la empezó.

## 8.3 Desde el celular

![Preparación de escenarios desde un celular.](img/09-celular-preparacion.png)

En el celular cada elemento del material ocupa todo el ancho, para marcarlo con el pulgar.

# 9. Lista de una sesión: quién puede ingresar

Desde el expediente de una solicitud (**Quién puede ingresar y quién no**) o desde el tablero (**Ver quiénes**) se abre la lista de la sesión. Muestra al docente y a cada estudiante con **Puede ingresar** o **No puede ingresar**, y el motivo: «No tiene el formato de confidencialidad al día» o «Bloqueado por coordinación».

- **Verificar formatos de esta sesión** lleva a la lista de firmantes filtrada por esa sesión, para revisar o recibir formatos antes de la clase.
- **Cambiar el docente** lleva a las novedades de la sesión (capítulo siguiente).
- **Agregar un estudiante** y **Retirar** (con motivo) funcionan igual que para el docente: el retirado sigue en la lista, tachado, con el motivo.

*Nota:* si el docente no puede ingresar, la sesión no se cancela sola: coordinación decide si se reprograma o se sustituye al docente.

# 10. Cambiar el docente, la fecha o el escenario

![Novedades de una sesión aprobada: cambio de docente y reprogramación.](img/administrativo-07-novedades.png)

En una sesión **aprobada** que todavía no ha pasado se abre con **Cambiar docente o fecha** (en el tablero de preparación, en las sesiones apartadas o en la lista de la sesión).

## 10.1 Cambiar el docente (sustitución)

1. En **Docente que la dictará**, elija al reemplazo. Para devolvérsela al docente original, elíjalo de nuevo.
2. Escriba el **Motivo del cambio**.
3. Pulse **Cambiar el docente**.

**Resultado:** al reemplazo le llega el correo **Le asignaron una sesión por sustitución**. Desde ese momento es quien gestiona la lista, evalúa y suma las horas en los reportes. Si la plataforma muestra «Ten en cuenta…», son avisos (por ejemplo, un cruce de horario); puede registrar el cambio igual.

## 10.2 Reprogramar

1. Cambie la **Fecha**, el **Inicio** y el **Fin**, o el **Escenario clínico**.
2. Escriba el **Motivo** y la **Constancia de comunicación con el docente** (cómo, cuándo y con quién se habló).
3. Pulse **Guardar el cambio**.

**Resultado:** la sesión sigue aprobada y al docente le llega **Su sesión fue reprogramada**. Si cambia la fecha o la hora, la sala se vuelve a asignar al preparar. Si cambia el escenario, hay que volver a registrar el formato intramural.

La tarjeta **Cambios hechos a esta sesión** guarda cada reprogramación y sustitución, con quién la hizo y el motivo. No se borra.

# 11. Sesiones apartadas y formato intramural

Antes de empezar el semestre, coordinación entrega en papel las sesiones que ya apartó para cada docente. Se registran aquí y **nacen aprobadas**, sin pasar por la revisión.

## 11.1 Registrar una sesión apartada

![Sesiones apartadas.](img/administrativo-05-sesiones-apartadas.png)

1. Abra **Sesiones apartadas**.
2. En **Registrar una sesión apartada**, elija el **Docente**, la **Materia**, el **Escenario clínico** y el **Tipo de sesión**; escriba cuántos **Estudiantes**, el **Grupo** (si viene), la **Fecha**, el **Inicio** y el **Fin**.
3. Si aparece «Cruces en esa franja», revíselos: puede registrarla igual.
4. Pulse **Registrar sesión**.

**Resultado:** la sesión queda **Aprobada** y aparece en la lista de abajo con **Sin formato intramural**. La sala se asigna al preparar.

La casilla **Solo las que no tienen formato intramural** filtra lo que falta.

## 11.2 Registrar el formato intramural

El formato intramural es el documento de la sesión con los insumos, equipos y simuladores que usa.

![Registro del formato intramural de una sesión apartada.](img/administrativo-06-formato-intramural.png)

1. En la sesión, pulse **Registrar insumos** (o **Ver insumos** si ya lo tiene).
2. Ajuste lo precargado al formato en papel: cantidades, **Quitar**, o **Agregar otro** y **Agregar**.
3. Pulse **Guardar formato intramural**.

**Resultado:** la sesión queda **Con formato intramural**. Si algo no alcanza en esa franja, la pantalla lo dice, pero queda guardado.

*Nota:* cada día a las 6:00 a. m. la plataforma envía el correo **Una sesión próxima no tiene formato intramural** al docente y a los administrativos por las sesiones próximas que aún no lo tienen. La antelación la fija el administrador de la plataforma.

# 12. Inventario

## 12.1 La lista del inventario

![Inventario con las unidades por estado funcional.](img/administrativo-08-inventario.png)

**Inventario** lista simuladores, accesorios, equipos e insumos. Filtre con **Buscar por nombre**, **Tipo**, **Estado** (por ejemplo, **Con unidades no operativas**) y **Fidelidad**; **Limpiar filtros** los quita.

Cada ítem muestra su total de **Unidades** y el **Desglose** por estado funcional: operativas, en revisión y defectuosas. De ocho sondas, dos pueden estar en revisión y seis seguir operativas: el estado es de las unidades, no del ítem.

## 12.2 Registrar o editar un ítem

1. Pulse **Registrar ítem** (o **Editar** en un ítem).
2. Escriba el **Nombre**, elija el **Tipo** (si es un accesorio o repuesto, elija **De qué simulador**), las **Unidades** (solo al registrar; todas entran operativas), la **Descripción** y marque **Activo en el inventario**.
3. Pulse **Guardar**.

*Nota:* el **Nivel de fidelidad** de un simulador solo lo registra el administrador de la plataforma; usted lo ve pero no lo cambia. Un ítem inactivo deja de ofrecerse.

## 12.3 Mover unidades entre estados

![Formulario para mover unidades de un ítem entre estados.](img/administrativo-09-mover-unidades.png)

1. En el ítem, pulse el botón del movimiento. Los posibles son **operativo → en revisión**, **en revisión → operativo**, **en revisión → defectuoso** y **defectuoso → operativo** (solo aparecen los que tienen unidades en el estado de origen).
2. Escriba **Cuántas unidades** y el **Motivo** (qué les pasa).
3. Pulse **Mover las unidades**.

**Resultado:** los contadores cambian y el movimiento queda en **Historial de unidades**, con la cantidad, el motivo, quién y cuándo. El historial no se edita.

Dar de baja unidades defectuosas (sacarlas del total para siempre) lo hacen coordinación y el administrador de la plataforma; usted no ve ese botón.

Si una práctica aprobada se queda sin unidades suficientes por un cambio de estado, la bandeja de solicitudes lo avisa.

## 12.4 Consultar disponibilidad

![Consulta de disponibilidad de un ítem en una franja.](img/administrativo-10-disponibilidad.png)

1. En **Inventario**, pulse **Disponibilidad**.
2. Elija el **Ítem**, la **Fecha** y la franja (**Desde**, **Hasta**) y pulse **Consultar**.

**Resultado:** cuántas unidades quedan libres en esa franja, descontando lo comprometido en solicitudes aprobadas que se cruzan. Los docentes no ven esta información.

# 13. Insumos por pedir (lista de reposición)

![Lista de insumos por pedir.](img/administrativo-11-reposicion.png)

Es el soporte de la carta de solicitud de compra que el laboratorio presenta una vez al semestre. Junta lo que salió del inventario en el periodo y lo que se pidió y no había.

1. Abra **Insumos por pedir**. La primera lista elige **Desde**; las siguientes arrancan solas donde terminó la anterior. Elija **Hasta**.
2. En **Insumos por pedir o reponer** se ve la previsualización. Mientras no se cierre, las cifras cambian con el inventario.
3. Para anotar algo que hizo falta, pulse **Anotar una necesidad**, elija el **Ítem del inventario** (o «No está en el inventario» y escriba **Qué es**), **Cuántas** y **Por qué hizo falta**, y pulse **Anotar**.
4. Cuando una necesidad llegue, pulse **Marcar como atendida** y escriba por qué deja de pedirse. *Nota:* atenderla no toca el inventario.

**Cerrar la lista** lo hacen coordinación y el administrador de la plataforma. Al cerrarla, las cifras quedan congeladas y no se puede volver a abrir. Solo las listas cerradas se descargan (**Descargar Excel**, **Descargar PDF**); las anteriores están en **Listas cerradas**.

# 14. Formatos de confidencialidad

Estudiantes y docentes suben su formato firmado cada periodo. El personal administrativo lo verifica a diario; coordinación y el administrador de la plataforma conservan el permiso. Quien verifica no firma el formato.

## 14.1 Verificar o devolver

![Bandeja de formatos de confidencialidad por verificar.](img/administrativo-12-formatos.png)

1. Abra **Formatos de confidencialidad**. Filtre por estado (**Pendiente**, **Cargado**, **Verificado**) y por **Periodo**.
2. En una entrega **Cargada**, pulse **Ver documento** y léalo. No se aprueba lo que no se lee.
3. Si está bien, pulse **Verificar**.
4. Si no, pulse **Devolver**, escriba el **Motivo de la devolución** (opcional) y pulse **Devolver el formato**. Quien lo entregó ve el motivo y puede subirlo de nuevo; el archivo devuelto se borra.

*Importante:* cada descarga de un formato firmado queda en la bitácora con quién y cuándo. Un formato verificado ya no se reemplaza.

## 14.2 Quién lo tiene al día y entrega en papel

![Lista de firmantes y su situación en el periodo.](img/administrativo-13-quien-lo-tiene-al-dia.png)

1. Pulse **Ver quién lo tiene al día**.
2. Filtre con **Buscar** (nombre, correo o código), **Periodo**, **Situación** (**Les falta**, **Al día**), **Materia** y **Programa**.
3. Si alguien entrega el formato firmado en papel, búsquelo y pulse **Recibí el formato en físico**.

**Resultado:** queda **Entregado en físico**, con quién lo recibió y cuándo, y **puede ingresar** a las prácticas. Falta que suba el escaneo para cerrar el trámite. La entrega en papel no se borra nunca.

# 15. Periodo académico

![Periodo académico.](img/administrativo-14-periodo-academico.png)

El periodo académico decide qué formatos de confidencialidad están vigentes. Lo abre y lo cierra el laboratorio; la plataforma nunca lo deduce del calendario.

**Abrir un periodo:** escriba el **Nombre del periodo** (por ejemplo, `2027-1`) y pulse **Abrir el periodo**. *Importante:* al abrirlo, todos deben entregar de nuevo el formato.

**Cerrar el periodo:** pulse **Cerrar el periodo** y confirme, cuando termine el semestre. Lo entregado sigue valiendo hasta que se abra el siguiente, pero no se reciben formatos nuevos.

Solo se puede **reabrir** el último periodo cerrado, y no se abre uno nuevo mientras otro siga abierto. El **Historial** lista los periodos con quién los abrió y los cerró.

# 16. Correos de la plataforma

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

# 17. Mensajes y solución de problemas

## 17.1 Al entrar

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

## 17.2 En la operación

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

# 18. Preguntas frecuentes

**¿Puedo aprobar una solicitud?**
No. Usted la revisa; la aprueba coordinación o, si no está, el administrador de la plataforma.

**Ya marqué una solicitud como revisada y me di cuenta de que había un error. ¿La puedo rechazar?**
No. Avise a coordinación: puede rechazarla en la segunda fase.

**El docente no puede ingresar porque no tiene el formato. ¿Se cancela la clase?**
No. La plataforma avisa, pero no cancela. Coordinación decide si se reprograma o se cambia el docente.

**¿Cómo registro unidades nuevas que llegaron?**
Si el elemento no existía, con **Registrar ítem**. La pantalla de edición no cambia las unidades de un ítem que ya existe (para que todo movimiento quede con cantidad, motivo y responsable): si necesita sumar unidades a un ítem existente, avise al administrador de la plataforma.

**Un estudiante trajo el formato firmado en papel. ¿Qué hago?**
**Formatos de confidencialidad › Ver quién lo tiene al día**, búsquelo y pulse **Recibí el formato en físico**.

**¿Por qué no veo un botón que otra persona sí ve?**
Los botones dependen del rol. Dar de baja unidades y cerrar la lista de reposición son de coordinación.

# 19. Glosario

| Término | Definición |
|---|---|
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

# 20. Soporte y contacto

| Necesidad | A quién acudir |
|---|---|
| Dudas de uso de la plataforma | Este manual; después, la coordinación del laboratorio. |
| Cuenta, roles, contraseña que no llega, cuenta deshabilitada | El administrador de la plataforma del laboratorio. |
| Servidor caído o correos que no salen | El administrador de la plataforma, que escala al área de sistemas de la UFPS. |

Al reportar un problema, indique: qué estaba haciendo, con qué rol, la fecha y hora, el mensaje exacto que vio y, si puede, una captura de pantalla. **Nunca envíe su contraseña** por correo ni por chat: nadie del laboratorio se la va a pedir.

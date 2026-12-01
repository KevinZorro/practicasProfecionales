---
title: "Manual de usuario: Docente"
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
| Título | Manual de usuario: Docente |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.0 |
| Versión del software descrita | Rama principal del repositorio a 30 de noviembre de 2026 |
| Rol en la plataforma | Docente |
| Público | Docentes que usan el laboratorio para prácticas y evaluaciones de habilidades |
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

Este manual explica cómo usar la plataforma del Laboratorio de Simulación Clínica con el rol de **Docente**: pedir un escenario para una práctica o una evaluación, seguir su trámite, manejar la lista de estudiantes de la sesión, registrar las evaluaciones de habilidades y entregar el formato de confidencialidad.

## 1.2 Alcance

El manual cubre todo lo que puede hacer el rol Docente en el panel interno. No cubre las tareas del laboratorio (revisar y aprobar solicitudes, asignar salas, inventario), que tienen sus propios manuales.

## 1.3 Público objetivo

Docentes de la Facultad de Ciencias de la Salud. Se asume que saben usar un navegador web y el correo electrónico; no se asume ningún conocimiento técnico.

## 1.4 Cómo está organizado

| Capítulo | Contenido |
|---|---|
| 2. Convenciones | Cómo leer los pasos y avisos. |
| 3. Antes de empezar | Requisitos y dirección de acceso. |
| 4. El rol Docente | Qué hace, el recorrido de una solicitud y el menú. |
| 5. Entrar, salir y la sesión | Entrada, contraseña, duración de la sesión, cambio de rol. |
| 6. Pantalla «Hoy» y calendario | Lo que espera su atención y sus sesiones. |
| 7. Solicitar un escenario | El formulario, paso a paso. |
| 8. Seguir sus solicitudes | Estados, expediente, rechazo y aprobación. |
| 9. Estudiantes de la sesión | Quién puede ingresar, agregar y retirar estudiantes. |
| 10. Evaluaciones de habilidades | Registrar, marcar el checklist, decidir el resultado y finalizar. |
| 11. Formato de confidencialidad | Descargar, firmar y subir su formato. |
| 12. Correos que recibe | Qué correos llegan y cuándo. |
| 13. Mensajes y solución de problemas | Mensajes frecuentes y qué hacer. |
| 14. Preguntas frecuentes | Respuestas cortas. |
| 15. Glosario | Términos del laboratorio. |
| 16. Soporte y contacto | A quién acudir. |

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
- Una cuenta en la plataforma con el rol de **Docente**. La cuenta la crea el laboratorio (o llega desde la base de datos de la universidad cuando esa conexión exista); nadie se registra por su cuenta.
- Acceso al correo de esa cuenta, para elegir o recuperar la contraseña y recibir los avisos.

## 3.2 Dirección de acceso

La plataforma se abre en la dirección que entregue el laboratorio. Mientras el servidor no tenga dominio propio con `https`, se entra por la dirección que indique el área de sistemas. *Importante:* use siempre la dirección exacta que le dieron; si la abre por otra (por ejemplo, por la IP sin el puerto), la página puede salir sin estilos.

| Dirección | Qué es |
|---|---|
| `/` | Portada pública del laboratorio. No pide sesión. |
| `/acceso` | Pantalla de entrada. |
| `/panel` | Panel interno: la pantalla **Hoy** y el menú lateral. |

# 4. El rol Docente

## 4.1 Qué hace

El docente **solicita escenarios** (de práctica o de evaluación), **dice qué estudiantes van** a cada sesión, **registra las evaluaciones de habilidades** de sus sesiones de evaluación y **entrega su propio formato de confidencialidad**, porque también entra a la práctica.

Lo que el docente **no** hace: no elige la sala (la asigna el laboratorio al preparar el escenario), no ve cuántas unidades del inventario quedan libres y no aprueba solicitudes.

## 4.2 El recorrido de una solicitud

1. **Usted solicita** el escenario. La solicitud queda **Pendiente**.
2. **El personal administrativo la revisa:** la acepta (queda **Revisada**) o la rechaza con un motivo.
3. **Coordinación la aprueba** (queda **Aprobada**) o la rechaza. Le llega un correo en los dos casos.
4. **El laboratorio asigna la sala** y prepara el escenario. Le llega un correo con la sala.
5. **El día de la sesión**, si es de evaluación, usted registra la evaluación en la plataforma.

Si la fecha de una solicitud pasa sin que se resuelva, queda **vencida** y el laboratorio la cierra.

## 4.3 Menú del docente

![Pantalla «Hoy» de un docente, con el menú lateral.](img/docente-01-hoy.png)

| Opción | Para qué | Capítulo |
|---|---|---|
| Hoy | Sus próximas sesiones, sus solicitudes en trámite, sesiones por evaluar y el estado de su formato. | 6 |
| Calendario | Sus sesiones aprobadas en un calendario. | 6 |
| Mis solicitudes | Todas sus solicitudes, con su estado; desde aquí se pide un escenario nuevo. | 7 y 8 |
| Evaluaciones | Sesiones de evaluación por registrar y evaluaciones ya registradas. | 10 |
| Mi formato | Su formato de confidencialidad del periodo. | 11 |

Al final del menú están su nombre, el rol activo, el selector de rol (si tiene más de uno) y **Salir**.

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

Es la primera pantalla después de entrar. Reúne lo que espera su atención:

- **Tus próximas sesiones:** las aprobadas de hoy en adelante, con fecha, hora y sala. Desde aquí está el botón **Solicitar escenario**.
- **Tus solicitudes en trámite:** las pendientes y revisadas, con una línea que muestra en qué paso van. **Ver todas** lleva a **Mis solicitudes**.
- **Sesiones por evaluar:** sesiones de evaluación aprobadas que todavía no tienen evaluación registrada.
- **Tu formato de confidencialidad:** su estado en el periodo (Pendiente, En revisión, Entregado en papel o Al día) y el botón **Ir a mi formato**.

Si no hay nada, dice «Nada pendiente por ahora».

## 6.2 Calendario

Muestra en un calendario sus sesiones (las que solicitó y las que dicta en reemplazo de otro docente). Los colores distinguen **Práctica** y **Evaluación**. Pulse una sesión para ver su detalle.

![Calendario del docente.](img/docente-09-calendario.png)

# 7. Solicitar un escenario

![Formulario de solicitud de escenario, con el escenario elegido y los equipos precargados.](img/docente-03-nueva-solicitud.png)

1. Abra **Mis solicitudes** y pulse **Solicitar escenario** (también está en **Hoy**).
2. En **1 · Escenario y horario**:
   - **Tipo de sesión:** Práctica o Evaluación. Elija **Evaluación** solo si en esa sesión va a calificar a los estudiantes con un checklist: sin una sesión de evaluación aprobada no se puede registrar ninguna evaluación.
   - **Materia** y luego **Escenario clínico** (la lista muestra los escenarios de esa materia). Al elegir el escenario se precargan los equipos que necesita.
   - **Fecha**, **Hora de inicio** y **Hora de fin**.
   - **Grupo:** la letra de la parte de la clase que va a esa sesión (A, B, C…).
3. En **2 · Estudiantes que van a la sesión**, agregue a los estudiantes de una de estas dos formas:
   - Escriba en **Buscar por nombre o código** y pulse **Agregar** junto a cada estudiante.
   - O pegue los códigos en **O pega los códigos del grupo** (separados por comas, espacios o uno por línea) y pulse **Agregar los códigos**. Si algún código no es de un estudiante activo, la pantalla lo dice.
   Arriba se ve cuántos estudiantes lleva y, si el escenario tiene un máximo, cuántos admite.
4. En **3 · Equipos a solicitar**, revise los equipos precargados: ajuste las cantidades, quite lo que no necesite con **Quitar** o agregue otros con **Agregar otro equipo** y **Agregar**.
5. En **4 · Observaciones para el laboratorio**, escriba cualquier detalle que el laboratorio deba saber (opcional).
6. Pulse **Enviar solicitud**.

**Resultado:** la solicitud queda **Pendiente** y aparece en **Mis solicitudes** y en **Hoy**.

Reglas que conviene conocer:

- **La sala no se elige aquí.** La asigna el laboratorio al preparar el escenario, poco antes de la clase, y le llega por correo.
- **No ve existencias del inventario.** Puede pedir lo que necesite; si algo no alcanza, coordinación lo dirá en las observaciones de la aprobación.
- **Un escenario puede tener un máximo de estudiantes**, que registra el administrador de la plataforma. Si lo pasa, la plataforma no deja enviar.
- **Nadie puede estar en dos sesiones a la vez:** ni usted con dos solicitudes que se cruzan, ni un estudiante en dos sesiones a la misma hora.
- Si tiene un **bloqueo vigente**, el formulario lo avisa arriba y no deja enviar. Consulte con la coordinación del laboratorio.

# 8. Seguir sus solicitudes

## 8.1 Mis solicitudes

![Lista de solicitudes del docente, con su estado.](img/docente-02-mis-solicitudes.png)

**Mis solicitudes** lista todas sus solicitudes, de la más próxima a la más lejana. Las pastillas de arriba filtran por estado: **Todas**, **Pendiente**, **Revisada**, **Aprobada** y **Rechazada**. Cada fila muestra el escenario, la materia, la fecha y hora, los estudiantes y el grupo, y una línea con el paso en que va.

Debajo de cada fila puede aparecer:

- **Motivo del rechazo**, si se rechazó.
- «Sala por asignar: se asigna al preparar el escenario», si ya está aprobada pero todavía sin sala.
- «La dictas en reemplazo de…» o «La dicta … en tu reemplazo», si hubo un cambio de docente.

## 8.2 El expediente de una solicitud

Pulse una solicitud para abrir su expediente.

![Expediente de una solicitud pendiente, visto por el docente.](img/docente-04-expediente.png)

El expediente muestra:

- Sus **observaciones**, los **equipos solicitados** y los **estudiantes de la sesión**.
- El **Trámite**: quién la solicitó, quién la revisó, quién la aprobó o rechazó, con fecha y hora, y **Lo que sigue** (por ejemplo, «Espera la revisión del laboratorio»).
- Si fue aprobada con observaciones, el aviso **Observaciones de la aprobación** (por ejemplo, un equipo que no alcanza).
- Si fue rechazada, el **Motivo del rechazo**.
- El enlace **Quién puede ingresar y quién no**, que lleva a la lista de la sesión (capítulo 9).

*Nota:* una solicitud enviada no se edita. Si necesita cambiar algo, hable con el laboratorio: el personal administrativo puede reprogramar una sesión aprobada (fecha, hora o escenario) o asignarla a otro docente, y en ese caso le llega un correo.

## 8.3 Cuando la dicta otro docente

Si usted no puede dictar una sesión aprobada, el laboratorio puede asignarla a otro docente (sustitución). Desde ese momento, quien la dicta es quien gestiona la lista de estudiantes, registra la evaluación y suma las horas en los reportes. El docente que la recibe ve la sesión en sus listas con «La dictas en reemplazo de…».

# 9. Estudiantes de la sesión

Abra el expediente de la solicitud y pulse **Quién puede ingresar y quién no**.

![Lista de quién puede ingresar a una sesión, vista por el docente.](img/docente-05-participantes.png)

La pantalla muestra:

- **Docente:** usted, con **Puede ingresar** o **No puede ingresar**. El docente también firma el formato de confidencialidad.
- **Estudiantes:** cada uno con **Puede ingresar** o **No puede ingresar**, y el motivo:
  - «No tiene el formato de confidencialidad al día».
  - «Bloqueado por coordinación».

Quien no puede ingresar tampoco puede ser evaluado. Pídale al estudiante que entregue su formato (o que lo lleve firmado en papel al laboratorio) antes de la sesión.

**Agregar un estudiante:** escriba su nombre o código en **Agregar un estudiante** y pulse **Agregar**.

**Retirar a un estudiante:**

1. Pulse **Retirar** junto al estudiante.
2. Escriba el **Motivo del retiro**.
3. Pulse **Confirmar retiro**.

**Resultado:** el estudiante sigue en la lista, tachado, con la fecha, quién lo retiró y el motivo. No cuenta para la sesión.

*Nota:* la lista ya no se puede cambiar cuando la sesión pasó o fue rechazada.

# 10. Evaluaciones de habilidades

Solo se evalúa en una **sesión de evaluación aprobada** que usted dicta. El checklist de cada tipo de evaluación lo define el administrador de la plataforma; usted marca los ítems y **decide el resultado**.

## 10.1 Registrar una evaluación

![Pantalla de evaluaciones del docente.](img/docente-06-evaluaciones.png)

1. Abra **Evaluaciones**. En **Sesiones de evaluación por registrar** aparecen sus sesiones de evaluación aprobadas sin evaluación.
2. En la sesión, elija el **tipo de evaluación** (por ejemplo, «Toma de signos vitales»).
3. Pulse **Registrar evaluación**.

**Resultado:** se abre la evaluación en estado **Borrador**, con el checklist de ese tipo copiado.

*Nota:* si aparece «La materia no tiene tipos de evaluación activos», pida al administrador de la plataforma que los defina.

## 10.2 Calificar a los estudiantes

![Evaluación en borrador: checklist, resultado y botón para finalizar.](img/docente-07-registro-evaluacion.png)

1. En **Estudiantes de la sesión por agregar**, pulse **Agregar** junto a cada estudiante, o **Agregar a todos los que pueden ingresar**. Quien no tiene el formato al día o está bloqueado aparece con **No se puede evaluar**.
2. En la tarjeta de cada estudiante, marque los ítems del checklist que cumplió.
3. En **Resultado**, pulse **Aprobado** o **No aprobado**.
4. Si quiere, escriba **Observaciones** (se guardan al salir del campo).
5. Para quitar a alguien que agregó por error, pulse **Quitar de la evaluación**.

*Importante:* **el resultado lo decide usted.** Marcar ítems del checklist no aprueba ni reprueba a nadie: un estudiante puede cumplir todos los ítems y no aprobar, o al revés.

Todo se guarda al momento. Puede cerrar la pantalla y continuar después desde **Evaluaciones › Mis evaluaciones › Continuar**.

## 10.3 Finalizar la evaluación

1. Revise que todos los estudiantes tengan resultado (la barra de abajo dice cuántos faltan).
2. Pulse **Finalizar evaluación** y confirme.

**Resultado:** la evaluación pasa a **Finalizada**, ya no se puede modificar y los estudiantes ven su resultado en **Mis resultados**.

*Importante:* finalizar no se deshace. Revise antes de confirmar.

**Intentos.** Si un estudiante presenta otra vez la misma evaluación, la plataforma cuenta el intento sola (intento 1, 2, 3…).

# 11. Formato de confidencialidad

El formato de confidencialidad autoriza la grabación de las prácticas. Lo firma todo el que entra a la práctica, **docentes incluidos**, y **se renueva cada periodo académico**: el del semestre pasado no vale para el actual.

![Pantalla «Mi formato», con los pasos para descargar y subir el documento.](img/docente-08-mi-formato.png)

1. Abra **Mi formato**. Arriba ve el periodo y su estado: **Pendiente**, **Cargado** (lo está revisando el laboratorio) o **Verificado**.
2. En **1 · Descarga el documento**, pulse **Descargar el formato**. Léalo y fírmelo.
3. En **2 · Sube el documento firmado**, elija el archivo en **Archivo firmado**. Solo PDF, hasta 5 MB. Si lo escaneó con el celular en varias fotos, únalas en un solo PDF.
4. Pulse **Enviar para verificación**.

**Resultado:** el estado pasa a **Cargado**. El personal administrativo lo revisa y lo marca **Verificado**. Con **Descargar lo que subí** puede ver el archivo que entregó.

- Si el laboratorio se lo **devuelve**, aparece el aviso «Tu documento anterior fue devuelto» con el motivo. Corríjalo y súbalo de nuevo.
- Un formato **verificado** ya no se reemplaza.
- Si dice «El laboratorio todavía no ha abierto el periodo», espere a que lo abra: entre semestres no se reciben formatos.
- Si no puede subirlo, puede llevar el formato firmado en papel al laboratorio; el personal lo registra como **Entregado en papel** y con eso puede ingresar.

# 12. Correos que recibe

| Asunto | Cuándo |
|---|---|
| Su solicitud de escenario fue aprobada | Al aprobarse, con las observaciones de coordinación si las hay. |
| Su solicitud de escenario fue rechazada | Al rechazarse, con el motivo. |
| Sala asignada para su sesión / Cambió la sala de su sesión | Cuando el laboratorio asigna o cambia la sala. |
| Su sesión fue reprogramada | Cuando el laboratorio cambia la fecha, la franja o el escenario. |
| Le asignaron una sesión por sustitución | Cuando le asignan la sesión de otro docente. |
| Una sesión próxima no tiene formato intramural | Aviso diario a las 6:00 a. m. para sesiones apartadas a las que el laboratorio aún no les registró los insumos. |
| Recupera tu contraseña / Tu contraseña cambió | Al pedir el enlace o cambiar la contraseña. |

Los correos se envían en segundo plano y suelen llegar en uno o dos minutos. Revise spam y promociones si no los ve.

# 13. Mensajes y solución de problemas

## 13.1 Al entrar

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

## 13.2 Al solicitar o evaluar

| Mensaje | Qué hacer |
|---|---|
| «Indique qué estudiantes van a la sesión.» | Agregue al menos un estudiante. |
| «Solo se pueden incluir estudiantes con cuenta activa…» | Quite de la lista a quienes se nombran; si deberían tener cuenta, avise al laboratorio. |
| «… ya tiene otra sesión que se cruza…» | Usted u otro estudiante ya están en otra sesión a esa hora. Cambie la franja o la lista. |
| «No puede solicitar escenarios mientras tenga un bloqueo vigente…» | Hable con la coordinación del laboratorio. |
| «La lista de estudiantes ya no se puede cambiar: la sesión pasó o fue rechazada.» | No hay nada que hacer en esa sesión. |
| «Escriba el motivo del retiro.» | El retiro exige motivo. |
| «No se puede evaluar a …: No tiene el formato de confidencialidad al día.» | El estudiante debe entregar su formato antes de ser evaluado. |
| «No se puede finalizar: N estudiante(s) sin resultado registrado.» | Ponga **Aprobado** o **No aprobado** a todos, o quite a quien no se presentó. |
| «Una evaluación finalizada no se modifica.» | Es definitivo. Si hubo un error, avise a coordinación. |
| «El formato debe entregarse en PDF…» / «… supera el máximo…» | Convierta el archivo a PDF o redúzcalo por debajo de 5 MB. |
| «Este formato ya está verificado y no se reemplaza…» | Su formato ya está al día. No tiene que hacer nada. |

# 14. Preguntas frecuentes

**¿Puedo elegir la sala?**
No. La asigna el laboratorio según el tamaño del grupo y las salas libres, y le llega por correo.

**¿Por qué no veo cuántos equipos hay disponibles?**
Por decisión del laboratorio, la disponibilidad solo la ve el personal. Pida lo que necesite: si algo falta, se lo dirán al aprobar.

**Me equivoqué en la solicitud. ¿Cómo la corrijo?**
Si todavía no se ha resuelto, pida al laboratorio que la rechace y envíe otra. Si ya está aprobada, el laboratorio puede reprogramarla.

**¿Puedo registrar una evaluación en una sesión de práctica?**
No. Solo en sesiones de tipo **Evaluación** aprobadas. Si la necesita, solicite el escenario como evaluación.

**El estudiante cumplió todo el checklist. ¿Queda aprobado solo?**
No. El resultado siempre lo marca usted.

**¿Por qué me piden el formato de confidencialidad si soy docente?**
Porque usted también está dentro de la práctica y la autorización de captación de imágenes lo cubre igual.

**Tengo también otro rol. ¿Por qué no veo «Mis solicitudes»?**
Revise el rol activo al final del menú y cambie a **Docente**.

# 15. Glosario

| Término | Definición |
|---|---|
| Bloqueo | Impedimento que pone coordinación o el ADMIN a un estudiante o docente para entrar al laboratorio. Se levanta, no se borra. |
| Caso clínico / escenario clínico | La situación que se practica (atención de parto, herida por arma de fuego…). No es la sala. |
| Checklist | Lista de ítems que el docente marca al evaluar. |
| Formato de confidencialidad | Documento que firman estudiantes y docentes para entrar a las prácticas; incluye la autorización de captación de imágenes. Se renueva cada periodo académico. |
| Grupo | La parte de la clase que pasa a los simuladores en una sesión (A, B, C…). |
| Intento | Número de vez que un estudiante presenta la misma evaluación. |
| Periodo académico | Semestre que abre y cierra el laboratorio. Define la vigencia de los formatos de confidencialidad. |
| Rol activo | El rol con el que se trabaja en ese momento. |
| Sala | Espacio físico donde se monta el escenario. Una sesión usa de una a tres. |
| Sesión de evaluación | Solicitud aprobada de tipo evaluación: la única en la que se registra una evaluación de habilidades. |
| Simulador | Maniquí de baja, media o alta fidelidad. |
| Solicitud | Pedido de un docente para usar un escenario, de tipo práctica o evaluación. Estados: Pendiente, Revisada, Aprobada, Rechazada. |
| Sustitución | Cambio del docente que dicta una sesión aprobada. Quien la dicta es quien evalúa y gestiona la lista. |

# 16. Soporte y contacto

| Necesidad | A quién acudir |
|---|---|
| Dudas de uso de la plataforma | Este manual; después, el personal administrativo o la coordinación del laboratorio. |
| Cuenta, roles, contraseña que no llega, cuenta deshabilitada | El administrador de la plataforma del laboratorio. |
| Servidor caído o correos que no salen | El administrador de la plataforma, que escala al área de sistemas de la UFPS. |

Al reportar un problema, indique: qué estaba haciendo, con qué rol, la fecha y hora, el mensaje exacto que vio y, si puede, una captura de pantalla. **Nunca envíe su contraseña** por correo ni por chat: nadie del laboratorio se la va a pedir.

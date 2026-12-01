---
title: "Manual de usuario: Estudiante"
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
| Título | Manual de usuario: Estudiante |
| Sistema | Plataforma web del Laboratorio de Simulación Clínica |
| Organización | Laboratorio de Simulación Clínica, Facultad de Ciencias de la Salud, UFPS (Cúcuta) |
| Versión del documento | 1.0 |
| Versión del software descrita | Rama principal del repositorio a 30 de noviembre de 2026 |
| Rol en la plataforma | Estudiante |
| Público | Estudiantes que hacen prácticas y evaluaciones en el laboratorio |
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

Este manual explica cómo usar la plataforma del Laboratorio de Simulación Clínica con el rol de **Estudiante**: entregar el formato de confidencialidad, ver sus sesiones y consultar los resultados de sus evaluaciones.

## 1.2 Alcance

Cubre todo lo que puede hacer el rol Estudiante. El estudiante no solicita escenarios: lo inscribe el docente en cada sesión.

## 1.3 Público objetivo

Estudiantes de la Facultad de Ciencias de la Salud. Solo se asume que saben usar un navegador y el correo.

## 1.4 Cómo está organizado

| Capítulo | Contenido |
|---|---|
| 2. Convenciones | Cómo leer los pasos y avisos. |
| 3. Antes de empezar | Requisitos y dirección de acceso. |
| 4. El rol Estudiante | Qué hace y su menú. |
| 5. Entrar, salir y la sesión | Entrada, contraseña y duración de la sesión. |
| 6. Pantalla «Hoy» y calendario | Su resumen y sus sesiones. |
| 7. Formato de confidencialidad | Descargar, firmar y subir el formato, o entregarlo en papel. |
| 8. Mis resultados | Resultados de sus evaluaciones. |
| 9. Mensajes y solución de problemas | Mensajes frecuentes. |
| 10. Preguntas frecuentes | Respuestas cortas. |
| 11. Glosario | Términos del laboratorio. |
| 12. Soporte y contacto | A quién acudir. |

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
- Una cuenta en la plataforma con el rol de **Estudiante**. La cuenta la crea el laboratorio (o llega desde la base de datos de la universidad cuando esa conexión exista); nadie se registra por su cuenta.
- Acceso al correo de esa cuenta, para elegir o recuperar la contraseña y recibir los avisos.

## 3.2 Dirección de acceso

La plataforma se abre en la dirección que entregue el laboratorio. Mientras el servidor no tenga dominio propio con `https`, se entra por la dirección que indique el área de sistemas. *Importante:* use siempre la dirección exacta que le dieron; si la abre por otra (por ejemplo, por la IP sin el puerto), la página puede salir sin estilos.

| Dirección | Qué es |
|---|---|
| `/` | Portada pública del laboratorio. No pide sesión. |
| `/acceso` | Pantalla de entrada. |
| `/panel` | Panel interno: la pantalla **Hoy** y el menú lateral. |

# 4. El rol Estudiante

## 4.1 Qué hace

El estudiante **entrega su formato de confidencialidad** cada periodo académico, **ve en el calendario las sesiones** a las que su docente lo inscribió y **consulta sus resultados** cuando el docente finaliza una evaluación.

*Importante:* **sin el formato de confidencialidad al día no puede entrar a las prácticas ni ser evaluado.** Tampoco si coordinación le puso un bloqueo.

## 4.2 Menú del estudiante

![Pantalla «Hoy» de un estudiante.](img/estudiante-01-hoy.png)

| Opción | Para qué | Capítulo |
|---|---|---|
| Hoy | Sus últimos resultados y el estado de su formato. | 6 |
| Calendario | Las sesiones a las que está inscrito. | 6 |
| Mis resultados | Todos sus resultados de evaluación, con el checklist. | 8 |
| Mi formato | Su formato de confidencialidad del periodo. | 7 |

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

Esta sección solo aplica si su cuenta tiene más de un rol, lo que no es común en estudiantes.

Si su cuenta tiene más de un rol (por ejemplo, coordinación y docente), al final del menú lateral aparece un selector:

1. Abra el selector de rol.
2. Elija el rol con el que quiere trabajar y pulse **Cambiar**.

**Resultado:** el menú y los permisos cambian a los de ese rol. Si el rol es temporal, el menú muestra «Rol temporal · hasta el dd/mm/aaaa». Al entrar, la plataforma abre siempre con su rol permanente.

## 5.6 Salir

Pulse **Salir** al final del menú lateral. Cierre siempre la sesión en equipos compartidos.

# 6. Pantalla «Hoy» y calendario

## 6.1 Pantalla «Hoy»

Muestra:

- **Tus últimos resultados:** las evaluaciones finalizadas más recientes, con **Aprobado** o **No aprobado**. **Ver todos tus resultados** lleva a **Mis resultados**.
- **Tu formato de confidencialidad:** el periodo y su estado (**Pendiente**, **En revisión**, **Entregado en papel** o **Al día**), con el botón **Ir a mi formato** si falta algo.

## 6.2 Calendario

Muestra las sesiones aprobadas a las que su docente lo inscribió, con su escenario, fecha y hora. Los colores distinguen **Práctica** y **Evaluación**. Pulse una sesión para ver su detalle.

![Calendario del estudiante.](img/estudiante-04-calendario.png)

*Nota:* si no ve una sesión a la que debería ir, pídale a su docente que lo agregue a la lista de esa sesión.

# 7. Formato de confidencialidad

El formato de confidencialidad es el documento que se firma para entrar a las prácticas; incluye la autorización de captación de imágenes. **Se renueva cada periodo académico:** el que entregó el semestre pasado sigue guardado, pero no vale para el actual.

## 7.1 Entregarlo por la plataforma

![Pantalla «Mi formato» con el formato pendiente.](img/estudiante-03-mi-formato.png)

1. Abra **Mi formato**. Arriba ve el periodo académico y el estado.
2. En **1 · Descarga el documento**, pulse **Descargar el formato**. Léalo y fírmelo.
3. Escanéelo o fotografíelo. Si quedó en varias imágenes, únalas en **un solo PDF**.
4. En **2 · Sube el documento firmado**, elija el archivo en **Archivo firmado** (solo PDF, hasta 5 MB). Espere a que diga «Listo para enviar».
5. Pulse **Enviar para verificación**.

**Resultado:** el estado pasa a **Cargado** («Ya subiste tu documento. El laboratorio lo revisará»). Cuando el personal lo revise, pasa a **Verificado** y en **Hoy** aparece **Al día**.

También se puede hacer desde el celular:

![«Mi formato» en un celular.](img/estudiante-05-celular-mi-formato.png)

## 7.2 Si se lo devuelven

Si el documento está incompleto o ilegible, el laboratorio lo devuelve. En **Mi formato** aparece el aviso **Tu documento anterior fue devuelto** con el motivo. Corrija lo que le indican y vuelva a subirlo con los mismos pasos.

## 7.3 Entregarlo en papel

Si no puede subirlo, lleve el formato firmado al laboratorio. El personal registra la entrega en papel y desde ese momento **puede ingresar a las prácticas**. Aun así, conviene subir el escaneo cuando pueda para cerrar el trámite.

## 7.4 Reglas

- Un formato **verificado** no se reemplaza.
- Entre semestres, la pantalla dice «El laboratorio todavía no ha abierto el periodo»: espere a que lo abra para subirlo.
- Si dice «Todavía no hay documento disponible», el laboratorio aún no ha publicado el formato del periodo.
- Con **Descargar lo que subí** puede ver el archivo que entregó.

# 8. Mis resultados

![Resultados de evaluación del estudiante, con el checklist.](img/estudiante-02-mis-resultados.png)

**Mis resultados** muestra cada evaluación **finalizada** por su docente:

- El tipo de evaluación, la materia, el docente y el número de **intento**.
- El resultado: **Aprobado** o **No aprobado**.
- El checklist, con los ítems que cumplió marcados.
- Las **Observaciones del docente**, si las dejó.

*Nota:* una evaluación aparece aquí solo cuando el docente la finaliza. Mientras está en borrador no la ve. El resultado lo decide el docente; no se calcula con los ítems marcados. Si tiene dudas sobre un resultado, hable con su docente.

# 9. Mensajes y solución de problemas

## 9.1 Al entrar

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

## 9.2 Con el formato

| Mensaje | Qué hacer |
|---|---|
| «El formato debe entregarse en PDF…» | Convierta las fotos o el escaneo a un solo PDF. |
| «El archivo del formato supera el máximo de 5120 KB.» | Reduzca el PDF (escanee en menor resolución o en blanco y negro). |
| «No hay un periodo académico abierto…» | Espere a que el laboratorio abra el periodo. |
| «Este formato ya está verificado y no se reemplaza…» | Ya está al día. No tiene que hacer nada. |
| El docente dice que usted «No puede ingresar». | Revise **Mi formato**: si está Pendiente o Cargado sin verificar, entréguelo o pregunte en el laboratorio. Si está al día, puede tener un bloqueo: consulte con coordinación. |

# 10. Preguntas frecuentes

**¿Tengo que entregar el formato cada semestre?**
Sí. Se renueva cada periodo académico.

**Ya lo subí. ¿Puedo entrar a la práctica?**
Cuando el laboratorio lo verifique (estado **Verificado**). Si la práctica es antes, lleve el formato firmado en papel.

**No veo mi resultado.**
El docente todavía no ha finalizado la evaluación. Pregúntele.

**¿Qué significa «intento 2»?**
Que es la segunda vez que presenta esa misma evaluación.

**No me llega el correo para elegir la contraseña.**
Revise spam y promociones y espere unos minutos entre envíos. Si sigue sin llegar, avise al laboratorio.

# 11. Glosario

| Término | Definición |
|---|---|
| Bloqueo | Impedimento que pone coordinación o el ADMIN a un estudiante o docente para entrar al laboratorio. Se levanta, no se borra. |
| Caso clínico / escenario clínico | La situación que se practica (atención de parto, herida por arma de fuego…). No es la sala. |
| Checklist | Lista de ítems que el docente marca al evaluar. |
| Formato de confidencialidad | Documento que firman estudiantes y docentes para entrar a las prácticas; incluye la autorización de captación de imágenes. Se renueva cada periodo académico. |
| Grupo | La parte de la clase que pasa a los simuladores en una sesión (A, B, C…). |
| Intento | Número de vez que un estudiante presenta la misma evaluación. |
| Periodo académico | Semestre que abre y cierra el laboratorio. Define la vigencia de los formatos de confidencialidad. |
| Verificado | Estado del formato de confidencialidad ya revisado y aceptado por el laboratorio. |

# 12. Soporte y contacto

| Necesidad | A quién acudir |
|---|---|
| Dudas de uso de la plataforma | Este manual; después, su docente o el personal administrativo del laboratorio. |
| Cuenta, roles, contraseña que no llega, cuenta deshabilitada | El administrador de la plataforma del laboratorio. |
| Servidor caído o correos que no salen | El administrador de la plataforma, que escala al área de sistemas de la UFPS. |

Al reportar un problema, indique: qué estaba haciendo, con qué rol, la fecha y hora, el mensaje exacto que vio y, si puede, una captura de pantalla. **Nunca envíe su contraseña** por correo ni por chat: nadie del laboratorio se la va a pedir.

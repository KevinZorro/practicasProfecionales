## 5.1 Usuarios, roles y acceso

![Diagrama entidad-relación: usuarios, roles y acceso](img/er-usuarios.png)

### `users`

Cuentas de todas las personas que entran a la plataforma. Nunca se borran: se desactivan (estado) o se deshabilitan (deshabilitado_at).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK | Identificador. |
| `google_id` | varchar(255) | sí |  | Identificador de la cuenta de Google, se llena la primera vez que entra con Google. Único. |
| `nombre` | varchar(255) | no |  | Nombre completo. |
| `documento` | text | sí |  | Documento de identidad, CIFRADO con APP_KEY. No se puede buscar por SQL. |
| `codigo_institucional` | varchar(255) | sí |  | Código de estudiante o docente. Las cuentas de demostración empiezan por DEMO-. |
| `estado` | varchar(255) | no |  | Vigencia institucional: activo o inactivo. Solo la cambia la sincronización. |
| `origen` | varchar(255) | sí |  | De dónde salió la cuenta: matriculado, contratado (sincronización) o manual (la creó el ADMIN). |
| `ultima_sincronizacion` | timestamp | sí |  | Última vez que la sincronización vio a la persona. |
| `email` | varchar(255) | no |  | Correo. Único sin distinguir mayúsculas. |
| `password` | varchar(255) | sí |  | Hash bcrypt de la contraseña. Nulo: solo entra con Google. |
| `email_verified_at` | timestamp | sí |  | Columna estándar de Laravel; la plataforma no la usa. |
| `remember_token` | varchar(100) | sí |  | Columna estándar de Laravel. |
| `programa` | varchar(255) | sí |  | Programa académico (Enfermería, Regencia en Farmacia…). |
| `deshabilitado_at` | timestamp | sí |  | Si tiene fecha, el ADMIN deshabilitó la cuenta y no puede entrar. |
| `deshabilitado_por` | bigint | sí | FK → users (restrict) | ADMIN que la deshabilitó. |
| `motivo_deshabilitacion` | text | sí |  | Motivo escrito por el ADMIN. |
| `created_at, updated_at` | timestamp | sí |  | Fechas de creación y última modificación. |

Restricciones e índices: `UNIQUE (google_id)`; `UNIQUE (email)`; `UNIQUE INDEX users_email_minusculas_unique ON (LOWER(email))`; `INDEX (estado), INDEX (programa)`.

### `roles`

Los seis roles (admin, coordinador, administrativo, docente, supervisor, estudiante). Tabla de spatie/laravel-permission; las filas las crea RolSeeder en cada despliegue.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK | Identificador. |
| `name` | varchar(255) | no |  | Nombre interno del rol (admin, coordinador…). |
| `descripcion` | text | sí |  | Descripción que se ve en pantalla. |
| `guard_name` | varchar(255) | no |  | Siempre web. |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `UNIQUE (name, guard_name)`.

### `model_has_roles`

Qué roles tiene hoy cada usuario, con su vigencia. Tabla de spatie, ampliada con desde y hasta.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `role_id` | bigint | no | FK → roles (cascade) | Rol. |
| `model_type` | varchar(255) | no |  | Siempre App\Models\User. |
| `model_id` | bigint | no |  | Usuario (users.id). Sin llave foránea: así lo define spatie. |
| `desde` | date | sí |  | Primer día en que vale. Nulo: siempre ha valido. |
| `hasta` | date | sí |  | Último día en que vale (incluido). Nulo: permanente. |

Restricciones e índices: `PRIMARY KEY (role_id, model_id, model_type)`; `INDEX (model_id, model_type), INDEX (hasta)`.

### `permissions`

Permisos de spatie. La plataforma no los usa (autoriza con Policies y roles); la tabla está vacía.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `name, guard_name` | varchar(255) | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `model_has_permissions`

Permisos directos de spatie. Vacía.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `permission_id` | bigint | no | FK → permissions (cascade) |  |
| `model_type, model_id` | varchar / bigint | no |  |  |

### `role_has_permissions`

Permisos por rol de spatie. Vacía.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `permission_id` | bigint | no | FK → permissions (cascade) |  |
| `role_id` | bigint | no | FK → roles (cascade) |  |

### `asignaciones_de_rol`

Historial de solo añadir de cada asignación y revocación de rol (RF63, RF64).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `user_id` | bigint | no | FK → users (restrict) | A quién se le dio el rol. |
| `role_id` | bigint | no | FK → roles (restrict) | Qué rol. |
| `desde` | date | sí |  | Desde cuándo. |
| `hasta` | date | sí |  | Hasta cuándo. Nulo: permanente. |
| `motivo` | text | sí |  | Obligatorio al elevar a coordinador. |
| `asignado_por` | bigint | sí | FK → users (restrict) | Quién lo asignó. Nulo: la sincronización o la consola. |
| `revocada_at` | timestamp | sí |  | Cuándo se revocó. |
| `revocada_por` | bigint | sí | FK → users (restrict) | Quién lo revocó. |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `CHECK asignaciones_de_rol_rango_coherente (hasta IS NULL OR hasta >= desde)`.

### `bloqueos`

Bloqueos de estudiantes o docentes por coordinación (RF68). Se levantan, no se borran.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `user_id` | bigint | no | FK → users (restrict) | Persona bloqueada. |
| `motivo` | text | no |  | Por qué. |
| `bloqueado_por` | bigint | no | FK → users (restrict) | Quién bloqueó. |
| `levantado_at` | timestamp | sí |  | Nulo: el bloqueo sigue vigente. |
| `levantado_por` | bigint | sí | FK → users (restrict) | Quién lo levantó. |
| `motivo_levantamiento` | text | sí |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `UNIQUE INDEX bloqueos_uno_vigente_por_persona ON (user_id) WHERE levantado_at IS NULL`.

### `docente_supervisor`

Qué docentes tiene a cargo cada docente supervisor (RF77).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `supervisor_id` | bigint | no | FK → users (restrict) | Docente supervisor. |
| `docente_id` | bigint | no | FK → users (restrict) | Docente supervisado. |
| `asignado_por` | bigint | no | FK → users (restrict) | ADMIN que hizo la asignación. |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `UNIQUE (supervisor_id, docente_id)`.

### `password_reset_tokens`

Enlaces de recuperación de contraseña pendientes (uno por correo).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `email` | varchar(255) | no | PK | Correo de la cuenta. |
| `token` | varchar(255) | no |  | Hash del código del enlace. |
| `created_at` | timestamp | sí |  | Cuándo se pidió (el enlace vence). |

### `sessions`

Sesiones abiertas (SESSION_DRIVER=database). Se pueden vaciar: solo obliga a volver a entrar.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | varchar(255) | no | PK |  |
| `user_id` | bigint | sí |  | Usuario de la sesión (sin llave foránea). |
| `ip_address` | varchar(45) | sí |  |  |
| `user_agent` | text | sí |  |  |
| `payload` | text | no |  | Datos de la sesión, serializados. |
| `last_activity` | integer | no |  | Marca de tiempo Unix. |

## 5.2 Estructura académica y salas

![Diagrama entidad-relación: estructura académica y salas](img/er-academico.png)

### `materias`

Materias que usan el laboratorio.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `codigo` | varchar(255) | no |  | Código de la materia. Único. |
| `nombre` | varchar(255) | no |  |  |
| `semestre` | smallint | no |  | Semestre del plan de estudios. |
| `activo` | boolean | no |  | Falso: ya no se ofrece al solicitar. |
| `created_at, updated_at` | timestamp | sí |  |  |

### `casos_clinicos`

Escenarios o casos clínicos que se practican.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `nombre` | varchar(255) | no |  | Los de demostración empiezan por [Demo]. |
| `descripcion` | text | no |  |  |
| `capacidad_maxima_estudiantes` | integer | sí |  | Cuántos estudiantes admite (RF74). Nulo: sin definir, no limita. |
| `imagen` | varchar(255) | sí |  | Ruta de la foto en el disco público. |
| `video` | varchar(255) | sí |  | Ruta del video en el disco público. |
| `visible_publico` | boolean | no |  | Se muestra en la portada. |
| `orden` | integer | no |  | Orden en la portada. |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `caso_clinico_materia`

Materias en que se usa cada caso clínico.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `caso_clinico_id` | bigint | no | FK → casos_clinicos (cascade) |  |
| `materia_id` | bigint | no | FK → materias (cascade) |  |

Restricciones e índices: `UNIQUE (caso_clinico_id, materia_id)`.

### `capacidades`

Capacidades clínicas de los simuladores (sangrado, llanto, signos vitales…). No confundir con la capacidad de una sala.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `nombre` | varchar(255) | no |  | Único. |
| `icono` | varchar(255) | sí |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `caso_clinico_capacidad`

Capacidades clínicas de cada caso.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `caso_clinico_id` | bigint | no | FK → casos_clinicos (cascade) |  |
| `capacidad_id` | bigint | no | FK → capacidades (cascade) |  |

Restricciones e índices: `UNIQUE (caso_clinico_id, capacidad_id)`.

### `caso_clinico_item`

Inventario que necesita cada caso clínico; se precarga en la solicitud.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `caso_clinico_id` | bigint | no | FK → casos_clinicos (cascade) |  |
| `item_inventario_id` | bigint | no | FK → items_inventario (restrict) |  |
| `cantidad` | integer | no |  | Unidades necesarias. |

Restricciones e índices: `UNIQUE (caso_clinico_id, item_inventario_id)`.

### `salas`

Espacios físicos del laboratorio. Se desactivan, no se borran.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `nombre` | varchar(255) | no |  |  |
| `codigo` | varchar(255) | sí |  | Código opcional. Único si se llena. Las de demostración empiezan por DEMO-. |
| `capacidad` | integer | no |  | Cuántas personas caben. |
| `bloque` | varchar(20) | sí |  | Ubicación actual (RF65). |
| `piso` | varchar(10) | sí |  |  |
| `numero` | varchar(10) | sí |  |  |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `UNIQUE (codigo)`; `UNIQUE (bloque, piso, numero)`.

### `ubicaciones_sala`

Historial de dónde ha estado cada sala (RF65).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `sala_id` | bigint | no | FK → salas (restrict) |  |
| `bloque, piso, numero` | varchar | no |  | Ubicación registrada. |
| `registrada_por` | bigint | no | FK → users (restrict) |  |
| `created_at` | timestamp | no |  |  |

### `caso_clinico_sala`

Salas donde suele montarse cada caso (se ofrecen primero al preparar).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `caso_clinico_id` | bigint | no | FK → casos_clinicos (cascade) |  |
| `sala_id` | bigint | no | FK → salas (cascade) |  |

Restricciones e índices: `PRIMARY KEY (caso_clinico_id, sala_id)`.

## 5.3 Solicitudes, sesiones y preparación

![Diagrama entidad-relación: solicitudes, sesiones y preparación](img/er-solicitudes.png)

### `solicitudes`

Pedido de un docente para usar un escenario en una fecha y franja. Es el centro del flujo.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `docente_id` | bigint | no | FK → users (restrict) | Docente que solicitó. |
| `docente_que_dicta_id` | bigint | sí | FK → users (restrict) | Docente que la dicta si hubo sustitución (RF73). |
| `materia_id` | bigint | no | FK → materias (restrict) |  |
| `caso_clinico_id` | bigint | no | FK → casos_clinicos (restrict) |  |
| `tipo` | varchar(255) | no |  | practica o evaluacion. |
| `grupo` | varchar(2) | sí |  | Letra del grupo (A, B, C…). |
| `fecha` | date | no |  |  |
| `hora_inicio, hora_fin` | time | no |  | Franja de la sesión. |
| `cantidad_estudiantes` | integer | no |  | Sale de la lista estudiante_solicitud. |
| `estado` | varchar(255) | no |  | pendiente, revisada, aprobada o rechazada. |
| `origen` | varchar(255) | no |  | docente, o registro_previo si la cargó un administrativo antes del semestre (RF57). |
| `registrada_por` | bigint | sí | FK → users (restrict) | Administrativo que registró la sesión apartada. |
| `revisada_por` | bigint | sí | FK → users (restrict) | Administrativo que la aceptó. |
| `revisada_at` | timestamp | sí |  |  |
| `resuelta_por` | bigint | sí | FK → users (restrict) | Quien la aprobó o rechazó. |
| `resuelta_at` | timestamp | sí |  |  |
| `motivo_rechazo` | text | sí |  |  |
| `observaciones_aprobacion` | text | sí |  | Obligatorias si se aprueba con faltantes de inventario. |
| `observaciones` | text | sí |  | Del docente. |
| `formato_intramural_at` | timestamp | sí |  | Cuándo se recibió el formato intramural (RF59). |
| `formato_intramural_por` | bigint | sí | FK → users (restrict) |  |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `INDEX (fecha, estado), INDEX (origen, fecha), INDEX (docente_id), INDEX (materia_id), INDEX (caso_clinico_id), INDEX (docente_que_dicta_id)`.

### `estudiante_solicitud`

Estudiantes del grupo que va a la sesión.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `solicitud_id` | bigint | no | FK → solicitudes (cascade) |  |
| `estudiante_id` | bigint | no | FK → users (restrict) |  |
| `retirado_at` | timestamp | sí |  | Si tiene fecha, el estudiante fue retirado de la sesión (RF69). |
| `retirado_por` | bigint | sí | FK → users (restrict) |  |
| `motivo_retiro` | text | sí |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `PRIMARY KEY (solicitud_id, estudiante_id)`.

### `solicitud_item`

Inventario pedido para la sesión.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `solicitud_id` | bigint | no | FK → solicitudes (cascade) |  |
| `item_inventario_id` | bigint | no | FK → items_inventario (restrict) |  |
| `cantidad` | integer | no |  |  |

Restricciones e índices: `UNIQUE (solicitud_id, item_inventario_id)`.

### `preparaciones`

Montaje físico del escenario. Se crea al aprobar la solicitud.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `solicitud_id` | bigint | no | FK → solicitudes (cascade) | Una preparación por solicitud (único). |
| `estado` | varchar(255) | no |  | pendiente, en_preparacion o preparado. |
| `preparado_por` | bigint | sí | FK → users (restrict) | Administrativo que la terminó. |
| `preparado_at` | timestamp | sí |  |  |
| `observaciones` | text | sí |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `UNIQUE (solicitud_id)`.

### `preparacion_sala`

Salas asignadas a la sesión: de una a tres (P16).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `preparacion_id` | bigint | no | FK → preparaciones (cascade) |  |
| `sala_id` | bigint | no | FK → salas (restrict) |  |

Restricciones e índices: `PRIMARY KEY (preparacion_id, sala_id)`.

### `preparacion_item`

Lista de alistamiento del inventario de la preparación.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `preparacion_id` | bigint | no | FK → preparaciones (cascade) |  |
| `item_inventario_id` | bigint | no | FK → items_inventario (restrict) |  |
| `cantidad` | integer | no |  |  |
| `alistado` | boolean | no |  | Marcado por el administrativo. |

Restricciones e índices: `UNIQUE (preparacion_id, item_inventario_id)`.

### `reprogramaciones`

Historial de cambios de fecha, franja o caso de una sesión aprobada (RF61).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `solicitud_id` | bigint | no | FK → solicitudes (restrict) |  |
| `fecha_anterior, hora_inicio_anterior, hora_fin_anterior` | date / time | no |  |  |
| `caso_clinico_anterior_id` | bigint | no | FK → casos_clinicos (restrict) |  |
| `fecha_nueva, hora_inicio_nueva, hora_fin_nueva` | date / time | no |  |  |
| `caso_clinico_nuevo_id` | bigint | no | FK → casos_clinicos (restrict) |  |
| `motivo` | text | no |  |  |
| `constancia_comunicacion` | text | no |  | Cómo se avisó a los afectados. |
| `reprogramada_por` | bigint | no | FK → users (restrict) |  |
| `created_at` | timestamp | no |  |  |

### `sustituciones`

Historial de cambios de docente de una sesión (RF73).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `solicitud_id` | bigint | no | FK → solicitudes (restrict) |  |
| `docente_anterior_id` | bigint | no | FK → users (restrict) |  |
| `docente_nuevo_id` | bigint | no | FK → users (restrict) |  |
| `motivo` | text | no |  |  |
| `registrada_por` | bigint | no | FK → users (restrict) |  |
| `created_at` | timestamp | no |  |  |

## 5.4 Evaluaciones de habilidades

![Diagrama entidad-relación: evaluaciones de habilidades](img/er-evaluaciones.png)

### `tipos_evaluacion`

Tipos de evaluación de habilidades, con su checklist.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `nombre` | varchar(255) | no |  |  |
| `descripcion` | text | sí |  |  |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `materia_tipo_evaluacion`

Tipos de evaluación de cada materia.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `materia_id` | bigint | no | FK → materias (cascade) |  |
| `tipo_evaluacion_id` | bigint | no | FK → tipos_evaluacion (cascade) |  |

Restricciones e índices: `UNIQUE (materia_id, tipo_evaluacion_id)`.

### `items_checklist`

Plantilla del checklist de cada tipo de evaluación.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `tipo_evaluacion_id` | bigint | no | FK → tipos_evaluacion (cascade) |  |
| `descripcion` | text | no |  |  |
| `orden` | integer | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `evaluaciones`

Evaluación hecha en una sesión aprobada de tipo evaluación (una por solicitud).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `solicitud_id` | bigint | no | FK → solicitudes (restrict) | Única: ninguna evaluación sin escenario apartado. |
| `tipo_evaluacion_id` | bigint | no | FK → tipos_evaluacion (restrict) |  |
| `docente_id` | bigint | no | FK → users (restrict) | Docente que evaluó. |
| `estado` | varchar(255) | no |  | borrador o finalizada. |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `UNIQUE (solicitud_id)`.

### `evaluacion_items`

Copia de los ítems del checklist al crear la evaluación (no se referencian: se copian).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `evaluacion_id` | bigint | no | FK → evaluaciones (cascade) |  |
| `descripcion` | text | no |  |  |
| `orden` | integer | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `evaluacion_estudiantes`

Resultado de cada estudiante en una evaluación.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `evaluacion_id` | bigint | no | FK → evaluaciones (cascade) |  |
| `estudiante_id` | bigint | no | FK → users (restrict) |  |
| `resultado` | varchar(255) | sí |  | aprobado o no_aprobado; lo decide el docente. Nulo: sin registrar. |
| `intento` | integer | no |  | Número de vez que presenta la misma evaluación. |
| `observaciones` | text | sí |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `UNIQUE (evaluacion_id, estudiante_id)`.

### `evaluacion_estudiante_item`

Ítems del checklist que cumplió cada estudiante.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `evaluacion_estudiante_id` | bigint | no | FK → evaluacion_estudiantes (cascade) |  |
| `evaluacion_item_id` | bigint | no | FK → evaluacion_items (cascade) |  |
| `cumplido` | boolean | no |  |  |

Restricciones e índices: `UNIQUE (evaluacion_estudiante_id, evaluacion_item_id)`.

## 5.5 Inventario y reposición

![Diagrama entidad-relación: inventario y reposición](img/er-inventario.png)

### `items_inventario`

Simuladores, equipos y accesorios. Se dan de baja con activo, nunca se borran.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `nombre` | varchar(255) | no |  |  |
| `tipo` | varchar(255) | no |  | simulador, equipo_clinico, equipo_basico o accesorio. |
| `simulador_id` | bigint | sí | FK → items_inventario (restrict) | Simulador al que pertenece un accesorio (obligatorio solo para accesorios). |
| `nivel_fidelidad` | varchar(255) | sí |  | baja, media o alta. Solo lo edita el ADMIN. |
| `cantidad_total` | integer | no |  | Suma de las tres cantidades siguientes. |
| `cantidad_operativa` | integer | no |  | Unidades que funcionan. |
| `cantidad_en_revision` | integer | no |  |  |
| `cantidad_defectuosa` | integer | no |  |  |
| `descripcion` | text | sí |  |  |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `CHECK items_inventario_cantidades_cuadran (cantidad_total = cantidad_operativa + cantidad_en_revision + cantidad_defectuosa)`; `CHECK items_inventario_contadores_no_negativos (todas las cantidades >= 0)`; `CHECK items_inventario_accesorio_con_simulador ((tipo = 'accesorio') = (simulador_id IS NOT NULL))`.

### `cambios_estado_item`

Historial de solo añadir de cada movimiento de unidades (RF66).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `item_inventario_id` | bigint | no | FK → items_inventario (cascade) |  |
| `cantidad` | integer | no |  | Unidades que se movieron. |
| `estado_anterior` | varchar(255) | sí |  | Nulo: unidades que entran. |
| `estado_nuevo` | varchar(255) | no |  | operativo, en_revision, defectuoso o dado_de_baja. |
| `motivo` | text | no |  |  |
| `registrado_por` | bigint | no | FK → users (restrict) |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `listas_reposicion`

Listas de insumos por pedir (RF67). Al cerrarse se congelan.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `desde, hasta` | date | no |  | Rango de fechas que cubre. |
| `observaciones` | text | sí |  |  |
| `cerrada_por` | bigint | sí | FK → users (restrict) |  |
| `cerrada_at` | timestamp | sí |  | Nulo: borrador. |
| `created_at, updated_at` | timestamp | sí |  |  |

### `lineas_reposicion`

Líneas congeladas de una lista cerrada.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `lista_reposicion_id` | bigint | no | FK → listas_reposicion (cascade) |  |
| `item_inventario_id` | bigint | sí | FK → items_inventario (restrict) |  |
| `descripcion` | varchar(255) | no |  | Nombre del ítem el día del cierre. |
| `motivo` | varchar(255) | no |  | consumo, averia o solicitada. |
| `cantidad` | integer | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `necesidades_reposicion`

Lo que hizo falta y no estaba (saldo pendiente hasta atenderlo).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `item_inventario_id` | bigint | sí | FK → items_inventario (restrict) | Nulo si aún no está en el catálogo. |
| `descripcion` | varchar(255) | sí |  | Obligatoria si no hay ítem. |
| `cantidad` | integer | no |  |  |
| `justificacion` | text | no |  |  |
| `fecha` | date | no |  |  |
| `atendida_at` | timestamp | sí |  | Nulo: pendiente. |
| `atendida_por` | bigint | sí | FK → users (restrict) |  |
| `motivo_atencion` | varchar(255) | sí |  |  |
| `registrada_por` | bigint | no | FK → users (restrict) |  |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `CHECK necesidades_reposicion_saben_que_piden (item_inventario_id IS NOT NULL OR descripcion IS NOT NULL)`.

### `lista_reposicion_necesidad`

Necesidades que entraron en cada lista cerrada.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `lista_reposicion_id` | bigint | no | FK → listas_reposicion (cascade) |  |
| `necesidad_reposicion_id` | bigint | no | FK → necesidades_reposicion (cascade) |  |

Restricciones e índices: `UNIQUE (lista_reposicion_id, necesidad_reposicion_id)`.

## 5.6 Periodo, confidencialidad y bitácora

![Diagrama entidad-relación: periodo, confidencialidad y bitácora](img/er-control.png)

### `periodos_academicos`

Periodos que abre y cierra el laboratorio (RF75). Solo uno abierto a la vez.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `nombre` | varchar(20) | no |  | Por ejemplo 2026-2. Único. |
| `abierto_at` | timestamp | no |  |  |
| `abierto_por` | bigint | no | FK → users (restrict) |  |
| `cerrado_at` | timestamp | sí |  | Nulo: es el periodo abierto. |
| `cerrado_por` | bigint | sí | FK → users (restrict) |  |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `UNIQUE INDEX periodos_academicos_un_solo_abierto ON ((true)) WHERE cerrado_at IS NULL`.

### `plantillas_confidencialidad`

Plantillas del formato de confidencialidad que se descargan para firmar.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `nombre` | varchar(255) | no |  |  |
| `archivo_path` | varchar(255) | no |  | Ruta del PDF en el disco privado. |
| `version` | varchar(255) | no |  |  |
| `activo` | boolean | no |  |  |
| `subido_por` | bigint | no | FK → users (restrict) |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `formatos_confidencialidad`

Formato firmado de cada persona en cada periodo (RF51 a RF53).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `firmante_id` | bigint | no | FK → users (restrict) | Estudiante o docente que lo firma. |
| `plantilla_id` | bigint | no | FK → plantillas_confidencialidad (restrict) |  |
| `periodo_academico` | varchar(255) | no |  | Nombre del periodo (texto, no llave foránea). |
| `archivo_firmado_path` | varchar(255) | sí |  | Ruta del escaneo en el disco privado. La depuración lo borra pasados dos periodos. |
| `recibido_fisico_at` | timestamp | sí |  | Entrega en papel (no se borra nunca). |
| `recibido_fisico_por` | bigint | sí | FK → users (restrict) |  |
| `estado` | varchar(255) | no |  | pendiente, cargado o verificado. |
| `motivo_rechazo` | text | sí |  |  |
| `verificado_por` | bigint | sí | FK → users (restrict) |  |
| `verificado_at` | timestamp | sí |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

Restricciones e índices: `UNIQUE (firmante_id, periodo_academico)`.

### `bitacora`

Bitácora de auditoría (RF62): quién hizo qué y sobre qué registro.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `accion` | varchar(255) | no |  | Código de la acción (solicitud_aprobada, rol_asignado, acceso_negado…). |
| `user_id` | bigint | no | FK → users (restrict) | Quién actuó. |
| `auditable_type` | varchar(255) | sí |  | Modelo del registro afectado (polimórfico). |
| `auditable_id` | bigint | sí |  | Id del registro afectado. |
| `descripcion` | text | no |  |  |
| `motivo` | text | sí |  |  |
| `created_at` | timestamp | no |  |  |

Restricciones e índices: `INDEX (accion, created_at), INDEX (user_id, created_at), INDEX (created_at), INDEX (auditable_type, auditable_id)`.

### `ajustes_laboratorio`

Valores que el ADMIN cambia sin desplegar (hoy: dias_de_aviso_intramural).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `clave` | varchar(255) | no |  | Única. |
| `valor` | varchar(255) | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

## 5.7 Contenido público (portada)

![Diagrama entidad-relación: contenido público (portada)](img/er-portada.png)

### `configuracion_landing`

Textos, video y contacto de la portada (claves fijas).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `clave` | varchar(255) | no |  | hero_titulo, hero_subtitulo, hero_video, contacto_email, contacto_telefono, contacto_direccion. |
| `valor` | text | sí |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `estadisticas_landing`

Cifras destacadas de la portada.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `etiqueta, valor` | varchar(255) | no |  |  |
| `orden` | integer | no |  |  |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `galeria_fotos`

Galería de la portada.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `titulo` | varchar(255) | no |  |  |
| `imagen_path, video` | varchar(255) | sí |  | Al menos uno de los dos (CHECK galeria_fotos_con_foto_o_video). |
| `orden` | integer | no |  |  |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `videos_institucionales`

Videos institucionales (tabla heredada; la portada usa archivos de video).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `titulo, url` | varchar(255) | no |  |  |
| `orden` | integer | no |  |  |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `talleres`

Talleres publicados en la portada.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `titulo, tema` | varchar(255) | no |  |  |
| `descripcion` | text | no |  |  |
| `imagen, video` | varchar(255) | sí |  |  |
| `fecha` | date | no |  |  |
| `modalidad` | varchar(255) | no |  | presencial o virtual. |
| `muestra_formulario` | boolean | no |  | Muestra el formulario de interés. |
| `orden` | integer | no |  |  |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `solicitudes_informacion`

Personas interesadas en un taller (formulario público).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `taller_id` | bigint | no | FK → talleres (restrict) |  |
| `nombre, email` | varchar(255) | no |  |  |
| `telefono` | varchar(255) | sí |  |  |
| `mensaje` | text | sí |  |  |
| `enviado_at` | timestamp | sí |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `tipos_evento`

Tipos de evento (congreso, jornada…).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `nombre` | varchar(255) | no |  | Único. |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `eventos`

Eventos publicados en la portada.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `titulo` | varchar(255) | no |  |  |
| `descripcion` | text | no |  |  |
| `imagen, video` | varchar(255) | sí |  |  |
| `fecha` | date | no |  |  |
| `tipo_evento_id` | bigint | no | FK → tipos_evento (restrict) |  |
| `abierto_publico` | boolean | no |  |  |
| `orden` | integer | no |  |  |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `certificaciones`

Certificaciones del laboratorio.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `nombre, entidad` | varchar(255) | no |  |  |
| `imagen_insignia` | varchar(255) | sí |  |  |
| `descripcion` | text | sí |  |  |
| `orden` | integer | no |  |  |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `perfiles_docentes`

Perfiles del equipo docente en la portada.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `user_id` | bigint | sí | FK → users (set null) | Cuenta de la plataforma, si la tiene. |
| `nombre, cargo` | varchar(255) | no |  |  |
| `foto` | varchar(255) | sí |  |  |
| `orden` | integer | no |  |  |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `titulos_docente`

Títulos académicos de cada perfil.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `perfil_docente_id` | bigint | no | FK → perfiles_docentes (cascade) |  |
| `titulo, institucion` | varchar(255) | no |  |  |
| `orden` | integer | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

### `equipos_destacados`

Equipamiento destacado de la portada.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `nombre` | varchar(120) | no |  |  |
| `resumen` | varchar(200) | no |  |  |
| `imagen, video` | varchar(255) | sí |  |  |
| `caracteristicas` | jsonb | no |  | Lista de frases. Por defecto []. |
| `orden` | integer | no |  |  |
| `activo` | boolean | no |  |  |
| `created_at, updated_at` | timestamp | sí |  |  |

## 5.8 Tablas internas de Laravel

### `migrations`

Registro de Laravel de las migraciones ya aplicadas. No se edita a mano.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | serial | no | PK |  |
| `migration` | varchar(255) | no |  | Nombre del archivo de la migración. |
| `batch` | integer | no |  | Tanda en que se aplicó. |

### `jobs`

Cola de trabajos pendientes (correos). La vacía el worker del cron.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `queue` | varchar(255) | no |  |  |
| `payload` | text | no |  |  |
| `attempts` | smallint | no |  |  |
| `reserved_at, available_at, created_at` | integer | sí |  | Marcas de tiempo Unix. |

### `failed_jobs`

Trabajos que fallaron tras sus reintentos (correos que no salieron).

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | bigserial | no | PK |  |
| `uuid` | varchar(255) | no |  | Único. |
| `connection, queue` | text | no |  |  |
| `payload, exception` | text | no |  | El error completo. |
| `failed_at` | timestamp | no |  |  |

### `job_batches`

Lotes de trabajos de Laravel. Sin uso hoy.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `id` | varchar(255) | no | PK |  |
| `name, total_jobs, pending_jobs, failed_jobs, …` | varios | no |  |  |

### `cache, cache_locks`

Caché de la aplicación (CACHE_STORE=database). Se puede vaciar sin perder datos.

| Columna | Tipo | Nulo | Llave | Descripción |
|--------------------|----------------|-------|-----------------|----------------------------------------|
| `key` | varchar(255) | no | PK |  |
| `value / owner` | text / varchar | no |  |  |
| `expiration` | integer | no |  |  |

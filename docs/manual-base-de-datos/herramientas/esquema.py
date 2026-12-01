"""Esquema de la base de datos del laboratorio, tal como queda después de
correr todas las migraciones de database/migrations (75 archivos, la última
del 2026-11-24).

De aquí salen los diagramas entidad-relación y el diccionario de datos del
manual. Si una migración nueva cambia una tabla, se cambia aquí y se vuelve
a correr generar.py (ver el README de esta carpeta).

Cada columna es (nombre, tipo en PostgreSQL, admite nulo, referencia, descripción).
La referencia es la tabla a la que apunta la llave foránea, con la regla de
borrado: "users/restrict", "solicitudes/cascade", "users/set null".
"""

PK = "PK"

# (módulo, tabla, descripción, columnas, restricciones adicionales)
TABLAS = [
    # ------------------------------------------------------------------ 1
    ("usuarios", "users", "Cuentas de todas las personas que entran a la plataforma. Nunca se borran: se desactivan (estado) o se deshabilitan (deshabilitado_at).", [
        ("id", "bigserial", False, PK, "Identificador."),
        ("google_id", "varchar(255)", True, None, "Identificador de la cuenta de Google, se llena la primera vez que entra con Google. Único."),
        ("nombre", "varchar(255)", False, None, "Nombre completo."),
        ("documento", "text", True, None, "Documento de identidad, CIFRADO con APP_KEY. No se puede buscar por SQL."),
        ("codigo_institucional", "varchar(255)", True, None, "Código de estudiante o docente. Las cuentas de demostración empiezan por DEMO-."),
        ("estado", "varchar(255)", False, None, "Vigencia institucional: activo o inactivo. Solo la cambia la sincronización."),
        ("origen", "varchar(255)", True, None, "De dónde salió la cuenta: matriculado, contratado (sincronización) o manual (la creó el ADMIN)."),
        ("ultima_sincronizacion", "timestamp", True, None, "Última vez que la sincronización vio a la persona."),
        ("email", "varchar(255)", False, None, "Correo. Único sin distinguir mayúsculas."),
        ("password", "varchar(255)", True, None, "Hash bcrypt de la contraseña. Nulo: solo entra con Google."),
        ("email_verified_at", "timestamp", True, None, "Columna estándar de Laravel; la plataforma no la usa."),
        ("remember_token", "varchar(100)", True, None, "Columna estándar de Laravel."),
        ("programa", "varchar(255)", True, None, "Programa académico (Enfermería, Regencia en Farmacia…)."),
        ("deshabilitado_at", "timestamp", True, None, "Si tiene fecha, el ADMIN deshabilitó la cuenta y no puede entrar."),
        ("deshabilitado_por", "bigint", True, "users/restrict", "ADMIN que la deshabilitó."),
        ("motivo_deshabilitacion", "text", True, None, "Motivo escrito por el ADMIN."),
        ("created_at, updated_at", "timestamp", True, None, "Fechas de creación y última modificación."),
    ], ["UNIQUE (google_id)", "UNIQUE (email)", "UNIQUE INDEX users_email_minusculas_unique ON (LOWER(email))", "INDEX (estado), INDEX (programa)"]),

    ("usuarios", "roles", "Los seis roles (admin, coordinador, administrativo, docente, supervisor, estudiante). Tabla de spatie/laravel-permission; las filas las crea RolSeeder en cada despliegue.", [
        ("id", "bigserial", False, PK, "Identificador."),
        ("name", "varchar(255)", False, None, "Nombre interno del rol (admin, coordinador…)."),
        ("descripcion", "text", True, None, "Descripción que se ve en pantalla."),
        ("guard_name", "varchar(255)", False, None, "Siempre web."),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["UNIQUE (name, guard_name)"]),

    ("usuarios", "model_has_roles", "Qué roles tiene hoy cada usuario, con su vigencia. Tabla de spatie, ampliada con desde y hasta.", [
        ("role_id", "bigint", False, "roles/cascade", "Rol."),
        ("model_type", "varchar(255)", False, None, "Siempre App\\Models\\User."),
        ("model_id", "bigint", False, None, "Usuario (users.id). Sin llave foránea: así lo define spatie."),
        ("desde", "date", True, None, "Primer día en que vale. Nulo: siempre ha valido."),
        ("hasta", "date", True, None, "Último día en que vale (incluido). Nulo: permanente."),
    ], ["PRIMARY KEY (role_id, model_id, model_type)", "INDEX (model_id, model_type), INDEX (hasta)"]),

    ("usuarios", "permissions", "Permisos de spatie. La plataforma no los usa (autoriza con Policies y roles); la tabla está vacía.", [
        ("id", "bigserial", False, PK, ""),
        ("name, guard_name", "varchar(255)", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("usuarios", "model_has_permissions", "Permisos directos de spatie. Vacía.", [
        ("permission_id", "bigint", False, "permissions/cascade", ""),
        ("model_type, model_id", "varchar / bigint", False, None, ""),
    ], []),
    ("usuarios", "role_has_permissions", "Permisos por rol de spatie. Vacía.", [
        ("permission_id", "bigint", False, "permissions/cascade", ""),
        ("role_id", "bigint", False, "roles/cascade", ""),
    ], []),

    ("usuarios", "asignaciones_de_rol", "Historial de solo añadir de cada asignación y revocación de rol (RF63, RF64).", [
        ("id", "bigserial", False, PK, ""),
        ("user_id", "bigint", False, "users/restrict", "A quién se le dio el rol."),
        ("role_id", "bigint", False, "roles/restrict", "Qué rol."),
        ("desde", "date", True, None, "Desde cuándo."),
        ("hasta", "date", True, None, "Hasta cuándo. Nulo: permanente."),
        ("motivo", "text", True, None, "Obligatorio al elevar a coordinador."),
        ("asignado_por", "bigint", True, "users/restrict", "Quién lo asignó. Nulo: la sincronización o la consola."),
        ("revocada_at", "timestamp", True, None, "Cuándo se revocó."),
        ("revocada_por", "bigint", True, "users/restrict", "Quién lo revocó."),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["CHECK asignaciones_de_rol_rango_coherente (hasta IS NULL OR hasta >= desde)"]),

    ("usuarios", "bloqueos", "Bloqueos de estudiantes o docentes por coordinación (RF68). Se levantan, no se borran.", [
        ("id", "bigserial", False, PK, ""),
        ("user_id", "bigint", False, "users/restrict", "Persona bloqueada."),
        ("motivo", "text", False, None, "Por qué."),
        ("bloqueado_por", "bigint", False, "users/restrict", "Quién bloqueó."),
        ("levantado_at", "timestamp", True, None, "Nulo: el bloqueo sigue vigente."),
        ("levantado_por", "bigint", True, "users/restrict", "Quién lo levantó."),
        ("motivo_levantamiento", "text", True, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["UNIQUE INDEX bloqueos_uno_vigente_por_persona ON (user_id) WHERE levantado_at IS NULL"]),

    ("usuarios", "docente_supervisor", "Qué docentes tiene a cargo cada docente supervisor (RF77).", [
        ("id", "bigserial", False, PK, ""),
        ("supervisor_id", "bigint", False, "users/restrict", "Docente supervisor."),
        ("docente_id", "bigint", False, "users/restrict", "Docente supervisado."),
        ("asignado_por", "bigint", False, "users/restrict", "ADMIN que hizo la asignación."),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["UNIQUE (supervisor_id, docente_id)"]),

    ("usuarios", "password_reset_tokens", "Enlaces de recuperación de contraseña pendientes (uno por correo).", [
        ("email", "varchar(255)", False, PK, "Correo de la cuenta."),
        ("token", "varchar(255)", False, None, "Hash del código del enlace."),
        ("created_at", "timestamp", True, None, "Cuándo se pidió (el enlace vence)."),
    ], []),

    ("usuarios", "sessions", "Sesiones abiertas (SESSION_DRIVER=database). Se pueden vaciar: solo obliga a volver a entrar.", [
        ("id", "varchar(255)", False, PK, ""),
        ("user_id", "bigint", True, None, "Usuario de la sesión (sin llave foránea)."),
        ("ip_address", "varchar(45)", True, None, ""),
        ("user_agent", "text", True, None, ""),
        ("payload", "text", False, None, "Datos de la sesión, serializados."),
        ("last_activity", "integer", False, None, "Marca de tiempo Unix."),
    ], []),

    # ------------------------------------------------------------------ 2
    ("academico", "materias", "Materias que usan el laboratorio.", [
        ("id", "bigserial", False, PK, ""),
        ("codigo", "varchar(255)", False, None, "Código de la materia. Único."),
        ("nombre", "varchar(255)", False, None, ""),
        ("semestre", "smallint", False, None, "Semestre del plan de estudios."),
        ("activo", "boolean", False, None, "Falso: ya no se ofrece al solicitar."),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),

    ("academico", "casos_clinicos", "Escenarios o casos clínicos que se practican.", [
        ("id", "bigserial", False, PK, ""),
        ("nombre", "varchar(255)", False, None, "Los de demostración empiezan por [Demo]."),
        ("descripcion", "text", False, None, ""),
        ("capacidad_maxima_estudiantes", "integer", True, None, "Cuántos estudiantes admite (RF74). Nulo: sin definir, no limita."),
        ("imagen", "varchar(255)", True, None, "Ruta de la foto en el disco público."),
        ("video", "varchar(255)", True, None, "Ruta del video en el disco público."),
        ("visible_publico", "boolean", False, None, "Se muestra en la portada."),
        ("orden", "integer", False, None, "Orden en la portada."),
        ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),

    ("academico", "caso_clinico_materia", "Materias en que se usa cada caso clínico.", [
        ("id", "bigserial", False, PK, ""),
        ("caso_clinico_id", "bigint", False, "casos_clinicos/cascade", ""),
        ("materia_id", "bigint", False, "materias/cascade", ""),
    ], ["UNIQUE (caso_clinico_id, materia_id)"]),

    ("academico", "capacidades", "Capacidades clínicas de los simuladores (sangrado, llanto, signos vitales…). No confundir con la capacidad de una sala.", [
        ("id", "bigserial", False, PK, ""),
        ("nombre", "varchar(255)", False, None, "Único."),
        ("icono", "varchar(255)", True, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("academico", "caso_clinico_capacidad", "Capacidades clínicas de cada caso.", [
        ("id", "bigserial", False, PK, ""),
        ("caso_clinico_id", "bigint", False, "casos_clinicos/cascade", ""),
        ("capacidad_id", "bigint", False, "capacidades/cascade", ""),
    ], ["UNIQUE (caso_clinico_id, capacidad_id)"]),

    ("academico", "caso_clinico_item", "Inventario que necesita cada caso clínico; se precarga en la solicitud.", [
        ("id", "bigserial", False, PK, ""),
        ("caso_clinico_id", "bigint", False, "casos_clinicos/cascade", ""),
        ("item_inventario_id", "bigint", False, "items_inventario/restrict", ""),
        ("cantidad", "integer", False, None, "Unidades necesarias."),
    ], ["UNIQUE (caso_clinico_id, item_inventario_id)"]),

    ("academico", "salas", "Espacios físicos del laboratorio. Se desactivan, no se borran.", [
        ("id", "bigserial", False, PK, ""),
        ("nombre", "varchar(255)", False, None, ""),
        ("codigo", "varchar(255)", True, None, "Código opcional. Único si se llena. Las de demostración empiezan por DEMO-."),
        ("capacidad", "integer", False, None, "Cuántas personas caben."),
        ("bloque", "varchar(20)", True, None, "Ubicación actual (RF65)."),
        ("piso", "varchar(10)", True, None, ""),
        ("numero", "varchar(10)", True, None, ""),
        ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["UNIQUE (codigo)", "UNIQUE (bloque, piso, numero)"]),

    ("academico", "ubicaciones_sala", "Historial de dónde ha estado cada sala (RF65).", [
        ("id", "bigserial", False, PK, ""),
        ("sala_id", "bigint", False, "salas/restrict", ""),
        ("bloque, piso, numero", "varchar", False, None, "Ubicación registrada."),
        ("registrada_por", "bigint", False, "users/restrict", ""),
        ("created_at", "timestamp", False, None, ""),
    ], []),

    ("academico", "caso_clinico_sala", "Salas donde suele montarse cada caso (se ofrecen primero al preparar).", [
        ("caso_clinico_id", "bigint", False, "casos_clinicos/cascade", ""),
        ("sala_id", "bigint", False, "salas/cascade", ""),
    ], ["PRIMARY KEY (caso_clinico_id, sala_id)"]),

    # ------------------------------------------------------------------ 3
    ("solicitudes", "solicitudes", "Pedido de un docente para usar un escenario en una fecha y franja. Es el centro del flujo.", [
        ("id", "bigserial", False, PK, ""),
        ("docente_id", "bigint", False, "users/restrict", "Docente que solicitó."),
        ("docente_que_dicta_id", "bigint", True, "users/restrict", "Docente que la dicta si hubo sustitución (RF73)."),
        ("materia_id", "bigint", False, "materias/restrict", ""),
        ("caso_clinico_id", "bigint", False, "casos_clinicos/restrict", ""),
        ("tipo", "varchar(255)", False, None, "practica o evaluacion."),
        ("grupo", "varchar(2)", True, None, "Letra del grupo (A, B, C…)."),
        ("fecha", "date", False, None, ""),
        ("hora_inicio, hora_fin", "time", False, None, "Franja de la sesión."),
        ("cantidad_estudiantes", "integer", False, None, "Sale de la lista estudiante_solicitud."),
        ("estado", "varchar(255)", False, None, "pendiente, revisada, aprobada o rechazada."),
        ("origen", "varchar(255)", False, None, "docente, o registro_previo si la cargó un administrativo antes del semestre (RF57)."),
        ("registrada_por", "bigint", True, "users/restrict", "Administrativo que registró la sesión apartada."),
        ("revisada_por", "bigint", True, "users/restrict", "Administrativo que la aceptó."),
        ("revisada_at", "timestamp", True, None, ""),
        ("resuelta_por", "bigint", True, "users/restrict", "Quien la aprobó o rechazó."),
        ("resuelta_at", "timestamp", True, None, ""),
        ("motivo_rechazo", "text", True, None, ""),
        ("observaciones_aprobacion", "text", True, None, "Obligatorias si se aprueba con faltantes de inventario."),
        ("observaciones", "text", True, None, "Del docente."),
        ("formato_intramural_at", "timestamp", True, None, "Cuándo se recibió el formato intramural (RF59)."),
        ("formato_intramural_por", "bigint", True, "users/restrict", ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["INDEX (fecha, estado), INDEX (origen, fecha), INDEX (docente_id), INDEX (materia_id), INDEX (caso_clinico_id), INDEX (docente_que_dicta_id)"]),

    ("solicitudes", "estudiante_solicitud", "Estudiantes del grupo que va a la sesión.", [
        ("solicitud_id", "bigint", False, "solicitudes/cascade", ""),
        ("estudiante_id", "bigint", False, "users/restrict", ""),
        ("retirado_at", "timestamp", True, None, "Si tiene fecha, el estudiante fue retirado de la sesión (RF69)."),
        ("retirado_por", "bigint", True, "users/restrict", ""),
        ("motivo_retiro", "text", True, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["PRIMARY KEY (solicitud_id, estudiante_id)"]),

    ("solicitudes", "solicitud_item", "Inventario pedido para la sesión.", [
        ("id", "bigserial", False, PK, ""),
        ("solicitud_id", "bigint", False, "solicitudes/cascade", ""),
        ("item_inventario_id", "bigint", False, "items_inventario/restrict", ""),
        ("cantidad", "integer", False, None, ""),
    ], ["UNIQUE (solicitud_id, item_inventario_id)"]),

    ("solicitudes", "preparaciones", "Montaje físico del escenario. Se crea al aprobar la solicitud.", [
        ("id", "bigserial", False, PK, ""),
        ("solicitud_id", "bigint", False, "solicitudes/cascade", "Una preparación por solicitud (único)."),
        ("estado", "varchar(255)", False, None, "pendiente, en_preparacion o preparado."),
        ("preparado_por", "bigint", True, "users/restrict", "Administrativo que la terminó."),
        ("preparado_at", "timestamp", True, None, ""),
        ("observaciones", "text", True, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["UNIQUE (solicitud_id)"]),

    ("solicitudes", "preparacion_sala", "Salas asignadas a la sesión: de una a tres (P16).", [
        ("preparacion_id", "bigint", False, "preparaciones/cascade", ""),
        ("sala_id", "bigint", False, "salas/restrict", ""),
    ], ["PRIMARY KEY (preparacion_id, sala_id)"]),

    ("solicitudes", "preparacion_item", "Lista de alistamiento del inventario de la preparación.", [
        ("id", "bigserial", False, PK, ""),
        ("preparacion_id", "bigint", False, "preparaciones/cascade", ""),
        ("item_inventario_id", "bigint", False, "items_inventario/restrict", ""),
        ("cantidad", "integer", False, None, ""),
        ("alistado", "boolean", False, None, "Marcado por el administrativo."),
    ], ["UNIQUE (preparacion_id, item_inventario_id)"]),

    ("solicitudes", "reprogramaciones", "Historial de cambios de fecha, franja o caso de una sesión aprobada (RF61).", [
        ("id", "bigserial", False, PK, ""),
        ("solicitud_id", "bigint", False, "solicitudes/restrict", ""),
        ("fecha_anterior, hora_inicio_anterior, hora_fin_anterior", "date / time", False, None, ""),
        ("caso_clinico_anterior_id", "bigint", False, "casos_clinicos/restrict", ""),
        ("fecha_nueva, hora_inicio_nueva, hora_fin_nueva", "date / time", False, None, ""),
        ("caso_clinico_nuevo_id", "bigint", False, "casos_clinicos/restrict", ""),
        ("motivo", "text", False, None, ""),
        ("constancia_comunicacion", "text", False, None, "Cómo se avisó a los afectados."),
        ("reprogramada_por", "bigint", False, "users/restrict", ""),
        ("created_at", "timestamp", False, None, ""),
    ], []),

    ("solicitudes", "sustituciones", "Historial de cambios de docente de una sesión (RF73).", [
        ("id", "bigserial", False, PK, ""),
        ("solicitud_id", "bigint", False, "solicitudes/restrict", ""),
        ("docente_anterior_id", "bigint", False, "users/restrict", ""),
        ("docente_nuevo_id", "bigint", False, "users/restrict", ""),
        ("motivo", "text", False, None, ""),
        ("registrada_por", "bigint", False, "users/restrict", ""),
        ("created_at", "timestamp", False, None, ""),
    ], []),

    # ------------------------------------------------------------------ 4
    ("evaluaciones", "tipos_evaluacion", "Tipos de evaluación de habilidades, con su checklist.", [
        ("id", "bigserial", False, PK, ""),
        ("nombre", "varchar(255)", False, None, ""),
        ("descripcion", "text", True, None, ""),
        ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("evaluaciones", "materia_tipo_evaluacion", "Tipos de evaluación de cada materia.", [
        ("id", "bigserial", False, PK, ""),
        ("materia_id", "bigint", False, "materias/cascade", ""),
        ("tipo_evaluacion_id", "bigint", False, "tipos_evaluacion/cascade", ""),
    ], ["UNIQUE (materia_id, tipo_evaluacion_id)"]),
    ("evaluaciones", "items_checklist", "Plantilla del checklist de cada tipo de evaluación.", [
        ("id", "bigserial", False, PK, ""),
        ("tipo_evaluacion_id", "bigint", False, "tipos_evaluacion/cascade", ""),
        ("descripcion", "text", False, None, ""),
        ("orden", "integer", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("evaluaciones", "evaluaciones", "Evaluación hecha en una sesión aprobada de tipo evaluación (una por solicitud).", [
        ("id", "bigserial", False, PK, ""),
        ("solicitud_id", "bigint", False, "solicitudes/restrict", "Única: ninguna evaluación sin escenario apartado."),
        ("tipo_evaluacion_id", "bigint", False, "tipos_evaluacion/restrict", ""),
        ("docente_id", "bigint", False, "users/restrict", "Docente que evaluó."),
        ("estado", "varchar(255)", False, None, "borrador o finalizada."),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["UNIQUE (solicitud_id)"]),
    ("evaluaciones", "evaluacion_items", "Copia de los ítems del checklist al crear la evaluación (no se referencian: se copian).", [
        ("id", "bigserial", False, PK, ""),
        ("evaluacion_id", "bigint", False, "evaluaciones/cascade", ""),
        ("descripcion", "text", False, None, ""),
        ("orden", "integer", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("evaluaciones", "evaluacion_estudiantes", "Resultado de cada estudiante en una evaluación.", [
        ("id", "bigserial", False, PK, ""),
        ("evaluacion_id", "bigint", False, "evaluaciones/cascade", ""),
        ("estudiante_id", "bigint", False, "users/restrict", ""),
        ("resultado", "varchar(255)", True, None, "aprobado o no_aprobado; lo decide el docente. Nulo: sin registrar."),
        ("intento", "integer", False, None, "Número de vez que presenta la misma evaluación."),
        ("observaciones", "text", True, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["UNIQUE (evaluacion_id, estudiante_id)"]),
    ("evaluaciones", "evaluacion_estudiante_item", "Ítems del checklist que cumplió cada estudiante.", [
        ("id", "bigserial", False, PK, ""),
        ("evaluacion_estudiante_id", "bigint", False, "evaluacion_estudiantes/cascade", ""),
        ("evaluacion_item_id", "bigint", False, "evaluacion_items/cascade", ""),
        ("cumplido", "boolean", False, None, ""),
    ], ["UNIQUE (evaluacion_estudiante_id, evaluacion_item_id)"]),

    # ------------------------------------------------------------------ 5
    ("inventario", "items_inventario", "Simuladores, equipos y accesorios. Se dan de baja con activo, nunca se borran.", [
        ("id", "bigserial", False, PK, ""),
        ("nombre", "varchar(255)", False, None, ""),
        ("tipo", "varchar(255)", False, None, "simulador, equipo_clinico, equipo_basico o accesorio."),
        ("simulador_id", "bigint", True, "items_inventario/restrict", "Simulador al que pertenece un accesorio (obligatorio solo para accesorios)."),
        ("nivel_fidelidad", "varchar(255)", True, None, "baja, media o alta. Solo lo edita el ADMIN."),
        ("cantidad_total", "integer", False, None, "Suma de las tres cantidades siguientes."),
        ("cantidad_operativa", "integer", False, None, "Unidades que funcionan."),
        ("cantidad_en_revision", "integer", False, None, ""),
        ("cantidad_defectuosa", "integer", False, None, ""),
        ("descripcion", "text", True, None, ""),
        ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["CHECK items_inventario_cantidades_cuadran (cantidad_total = cantidad_operativa + cantidad_en_revision + cantidad_defectuosa)",
        "CHECK items_inventario_contadores_no_negativos (todas las cantidades >= 0)",
        "CHECK items_inventario_accesorio_con_simulador ((tipo = 'accesorio') = (simulador_id IS NOT NULL))"]),
    ("inventario", "cambios_estado_item", "Historial de solo añadir de cada movimiento de unidades (RF66).", [
        ("id", "bigserial", False, PK, ""),
        ("item_inventario_id", "bigint", False, "items_inventario/cascade", ""),
        ("cantidad", "integer", False, None, "Unidades que se movieron."),
        ("estado_anterior", "varchar(255)", True, None, "Nulo: unidades que entran."),
        ("estado_nuevo", "varchar(255)", False, None, "operativo, en_revision, defectuoso o dado_de_baja."),
        ("motivo", "text", False, None, ""),
        ("registrado_por", "bigint", False, "users/restrict", ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("inventario", "listas_reposicion", "Listas de insumos por pedir (RF67). Al cerrarse se congelan.", [
        ("id", "bigserial", False, PK, ""),
        ("desde, hasta", "date", False, None, "Rango de fechas que cubre."),
        ("observaciones", "text", True, None, ""),
        ("cerrada_por", "bigint", True, "users/restrict", ""),
        ("cerrada_at", "timestamp", True, None, "Nulo: borrador."),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("inventario", "lineas_reposicion", "Líneas congeladas de una lista cerrada.", [
        ("id", "bigserial", False, PK, ""),
        ("lista_reposicion_id", "bigint", False, "listas_reposicion/cascade", ""),
        ("item_inventario_id", "bigint", True, "items_inventario/restrict", ""),
        ("descripcion", "varchar(255)", False, None, "Nombre del ítem el día del cierre."),
        ("motivo", "varchar(255)", False, None, "consumo, averia o solicitada."),
        ("cantidad", "integer", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("inventario", "necesidades_reposicion", "Lo que hizo falta y no estaba (saldo pendiente hasta atenderlo).", [
        ("id", "bigserial", False, PK, ""),
        ("item_inventario_id", "bigint", True, "items_inventario/restrict", "Nulo si aún no está en el catálogo."),
        ("descripcion", "varchar(255)", True, None, "Obligatoria si no hay ítem."),
        ("cantidad", "integer", False, None, ""),
        ("justificacion", "text", False, None, ""),
        ("fecha", "date", False, None, ""),
        ("atendida_at", "timestamp", True, None, "Nulo: pendiente."),
        ("atendida_por", "bigint", True, "users/restrict", ""),
        ("motivo_atencion", "varchar(255)", True, None, ""),
        ("registrada_por", "bigint", False, "users/restrict", ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["CHECK necesidades_reposicion_saben_que_piden (item_inventario_id IS NOT NULL OR descripcion IS NOT NULL)"]),
    ("inventario", "lista_reposicion_necesidad", "Necesidades que entraron en cada lista cerrada.", [
        ("id", "bigserial", False, PK, ""),
        ("lista_reposicion_id", "bigint", False, "listas_reposicion/cascade", ""),
        ("necesidad_reposicion_id", "bigint", False, "necesidades_reposicion/cascade", ""),
    ], ["UNIQUE (lista_reposicion_id, necesidad_reposicion_id)"]),

    # ------------------------------------------------------------------ 6
    ("control", "periodos_academicos", "Periodos que abre y cierra el laboratorio (RF75). Solo uno abierto a la vez.", [
        ("id", "bigserial", False, PK, ""),
        ("nombre", "varchar(20)", False, None, "Por ejemplo 2026-2. Único."),
        ("abierto_at", "timestamp", False, None, ""),
        ("abierto_por", "bigint", False, "users/restrict", ""),
        ("cerrado_at", "timestamp", True, None, "Nulo: es el periodo abierto."),
        ("cerrado_por", "bigint", True, "users/restrict", ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["UNIQUE INDEX periodos_academicos_un_solo_abierto ON ((true)) WHERE cerrado_at IS NULL"]),
    ("control", "plantillas_confidencialidad", "Plantillas del formato de confidencialidad que se descargan para firmar.", [
        ("id", "bigserial", False, PK, ""),
        ("nombre", "varchar(255)", False, None, ""),
        ("archivo_path", "varchar(255)", False, None, "Ruta del PDF en el disco privado."),
        ("version", "varchar(255)", False, None, ""),
        ("activo", "boolean", False, None, ""),
        ("subido_por", "bigint", False, "users/restrict", ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("control", "formatos_confidencialidad", "Formato firmado de cada persona en cada periodo (RF51 a RF53).", [
        ("id", "bigserial", False, PK, ""),
        ("firmante_id", "bigint", False, "users/restrict", "Estudiante o docente que lo firma."),
        ("plantilla_id", "bigint", False, "plantillas_confidencialidad/restrict", ""),
        ("periodo_academico", "varchar(255)", False, None, "Nombre del periodo (texto, no llave foránea)."),
        ("archivo_firmado_path", "varchar(255)", True, None, "Ruta del escaneo en el disco privado. La depuración lo borra pasados dos periodos."),
        ("recibido_fisico_at", "timestamp", True, None, "Entrega en papel (no se borra nunca)."),
        ("recibido_fisico_por", "bigint", True, "users/restrict", ""),
        ("estado", "varchar(255)", False, None, "pendiente, cargado o verificado."),
        ("motivo_rechazo", "text", True, None, ""),
        ("verificado_por", "bigint", True, "users/restrict", ""),
        ("verificado_at", "timestamp", True, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], ["UNIQUE (firmante_id, periodo_academico)"]),
    ("control", "bitacora", "Bitácora de auditoría (RF62): quién hizo qué y sobre qué registro.", [
        ("id", "bigserial", False, PK, ""),
        ("accion", "varchar(255)", False, None, "Código de la acción (solicitud_aprobada, rol_asignado, acceso_negado…)."),
        ("user_id", "bigint", False, "users/restrict", "Quién actuó."),
        ("auditable_type", "varchar(255)", True, None, "Modelo del registro afectado (polimórfico)."),
        ("auditable_id", "bigint", True, None, "Id del registro afectado."),
        ("descripcion", "text", False, None, ""),
        ("motivo", "text", True, None, ""),
        ("created_at", "timestamp", False, None, ""),
    ], ["INDEX (accion, created_at), INDEX (user_id, created_at), INDEX (created_at), INDEX (auditable_type, auditable_id)"]),
    ("control", "ajustes_laboratorio", "Valores que el ADMIN cambia sin desplegar (hoy: dias_de_aviso_intramural).", [
        ("id", "bigserial", False, PK, ""),
        ("clave", "varchar(255)", False, None, "Única."),
        ("valor", "varchar(255)", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),

    # ------------------------------------------------------------------ 7
    ("portada", "configuracion_landing", "Textos, video y contacto de la portada (claves fijas).", [
        ("id", "bigserial", False, PK, ""),
        ("clave", "varchar(255)", False, None, "hero_titulo, hero_subtitulo, hero_video, contacto_email, contacto_telefono, contacto_direccion."),
        ("valor", "text", True, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("portada", "estadisticas_landing", "Cifras destacadas de la portada.", [
        ("id", "bigserial", False, PK, ""),
        ("etiqueta, valor", "varchar(255)", False, None, ""),
        ("orden", "integer", False, None, ""), ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("portada", "galeria_fotos", "Galería de la portada.", [
        ("id", "bigserial", False, PK, ""),
        ("titulo", "varchar(255)", False, None, ""),
        ("imagen_path, video", "varchar(255)", True, None, "Al menos uno de los dos (CHECK galeria_fotos_con_foto_o_video)."),
        ("orden", "integer", False, None, ""), ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("portada", "videos_institucionales", "Videos institucionales (tabla heredada; la portada usa archivos de video).", [
        ("id", "bigserial", False, PK, ""),
        ("titulo, url", "varchar(255)", False, None, ""),
        ("orden", "integer", False, None, ""), ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("portada", "talleres", "Talleres publicados en la portada.", [
        ("id", "bigserial", False, PK, ""),
        ("titulo, tema", "varchar(255)", False, None, ""),
        ("descripcion", "text", False, None, ""),
        ("imagen, video", "varchar(255)", True, None, ""),
        ("fecha", "date", False, None, ""),
        ("modalidad", "varchar(255)", False, None, "presencial o virtual."),
        ("muestra_formulario", "boolean", False, None, "Muestra el formulario de interés."),
        ("orden", "integer", False, None, ""), ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("portada", "solicitudes_informacion", "Personas interesadas en un taller (formulario público).", [
        ("id", "bigserial", False, PK, ""),
        ("taller_id", "bigint", False, "talleres/restrict", ""),
        ("nombre, email", "varchar(255)", False, None, ""),
        ("telefono", "varchar(255)", True, None, ""),
        ("mensaje", "text", True, None, ""),
        ("enviado_at", "timestamp", True, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("portada", "tipos_evento", "Tipos de evento (congreso, jornada…).", [
        ("id", "bigserial", False, PK, ""),
        ("nombre", "varchar(255)", False, None, "Único."),
        ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("portada", "eventos", "Eventos publicados en la portada.", [
        ("id", "bigserial", False, PK, ""),
        ("titulo", "varchar(255)", False, None, ""),
        ("descripcion", "text", False, None, ""),
        ("imagen, video", "varchar(255)", True, None, ""),
        ("fecha", "date", False, None, ""),
        ("tipo_evento_id", "bigint", False, "tipos_evento/restrict", ""),
        ("abierto_publico", "boolean", False, None, ""),
        ("orden", "integer", False, None, ""), ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("portada", "certificaciones", "Certificaciones del laboratorio.", [
        ("id", "bigserial", False, PK, ""),
        ("nombre, entidad", "varchar(255)", False, None, ""),
        ("imagen_insignia", "varchar(255)", True, None, ""),
        ("descripcion", "text", True, None, ""),
        ("orden", "integer", False, None, ""), ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("portada", "perfiles_docentes", "Perfiles del equipo docente en la portada.", [
        ("id", "bigserial", False, PK, ""),
        ("user_id", "bigint", True, "users/set null", "Cuenta de la plataforma, si la tiene."),
        ("nombre, cargo", "varchar(255)", False, None, ""),
        ("foto", "varchar(255)", True, None, ""),
        ("orden", "integer", False, None, ""), ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("portada", "titulos_docente", "Títulos académicos de cada perfil.", [
        ("id", "bigserial", False, PK, ""),
        ("perfil_docente_id", "bigint", False, "perfiles_docentes/cascade", ""),
        ("titulo, institucion", "varchar(255)", False, None, ""),
        ("orden", "integer", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),
    ("portada", "equipos_destacados", "Equipamiento destacado de la portada.", [
        ("id", "bigserial", False, PK, ""),
        ("nombre", "varchar(120)", False, None, ""),
        ("resumen", "varchar(200)", False, None, ""),
        ("imagen, video", "varchar(255)", True, None, ""),
        ("caracteristicas", "jsonb", False, None, "Lista de frases. Por defecto []."),
        ("orden", "integer", False, None, ""), ("activo", "boolean", False, None, ""),
        ("created_at, updated_at", "timestamp", True, None, ""),
    ], []),

    # ------------------------------------------------------------------ 8
    ("sistema", "migrations", "Registro de Laravel de las migraciones ya aplicadas. No se edita a mano.", [
        ("id", "serial", False, PK, ""),
        ("migration", "varchar(255)", False, None, "Nombre del archivo de la migración."),
        ("batch", "integer", False, None, "Tanda en que se aplicó."),
    ], []),
    ("sistema", "jobs", "Cola de trabajos pendientes (correos). La vacía el worker del cron.", [
        ("id", "bigserial", False, PK, ""),
        ("queue", "varchar(255)", False, None, ""),
        ("payload", "text", False, None, ""),
        ("attempts", "smallint", False, None, ""),
        ("reserved_at, available_at, created_at", "integer", True, None, "Marcas de tiempo Unix."),
    ], []),
    ("sistema", "failed_jobs", "Trabajos que fallaron tras sus reintentos (correos que no salieron).", [
        ("id", "bigserial", False, PK, ""),
        ("uuid", "varchar(255)", False, None, "Único."),
        ("connection, queue", "text", False, None, ""),
        ("payload, exception", "text", False, None, "El error completo."),
        ("failed_at", "timestamp", False, None, ""),
    ], []),
    ("sistema", "job_batches", "Lotes de trabajos de Laravel. Sin uso hoy.", [
        ("id", "varchar(255)", False, PK, ""),
        ("name, total_jobs, pending_jobs, failed_jobs, …", "varios", False, None, ""),
    ], []),
    ("sistema", "cache, cache_locks", "Caché de la aplicación (CACHE_STORE=database). Se puede vaciar sin perder datos.", [
        ("key", "varchar(255)", False, PK, ""),
        ("value / owner", "text / varchar", False, None, ""),
        ("expiration", "integer", False, None, ""),
    ], []),
]

MODULOS = {
    "usuarios": "Usuarios, roles y acceso",
    "academico": "Estructura académica y salas",
    "solicitudes": "Solicitudes, sesiones y preparación",
    "evaluaciones": "Evaluaciones de habilidades",
    "inventario": "Inventario y reposición",
    "control": "Periodo, confidencialidad y bitácora",
    "portada": "Contenido público (portada)",
    "sistema": "Tablas internas de Laravel",
}

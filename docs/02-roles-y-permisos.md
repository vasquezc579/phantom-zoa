
# PHANTOM ZOA
## 02 - Matriz de roles y permisos

### 1. Objetivo

Definir los roles del sistema y establecer
los permisos que tendrá cada tipo de usuario.

Se aplicará el principio de mínimo privilegio:
cada usuario tendrá únicamente los permisos
necesarios para realizar sus funciones.

### 2. Roles del sistema

#### 2.1 Administrador

Responsable de la administración general
de la plataforma.

Permisos:
- Crear, consultar, modificar y desactivar usuarios.
- Asignar roles y permisos.
- Administrar configuraciones generales.
- Consultar registros de auditoría.
- Supervisar operaciones del sistema.
- Gestionar los servicios disponibles.
- Consultar información general de la clínica.

Restricciones:
- No podrá modificar registros médicos
  sin dejar constancia de la operación.
- Las operaciones administrativas sensibles
  deberán quedar registradas.

#### 2.2 Veterinario

Responsable de la atención médica de las mascotas.

Permisos:
- Consultar citas asignadas.
- Buscar mascotas mediante su identificador.
- Consultar expedientes médicos.
- Registrar diagnósticos.
- Registrar consultas y tratamientos.
- Registrar vacunas y medicamentos aplicados.
- Actualizar historiales de salud.
- Revisar documentación veterinaria externa.
- Registrar recomendaciones y próximas vacunas.

Restricciones:
- No podrá administrar usuarios.
- No podrá modificar configuraciones generales.
- No podrá acceder a información administrativa
  que no sea necesaria para su función.

#### 2.3 Asistente veterinario

Responsable de los servicios de cuidado animal.

Permisos:
- Consultar las citas de servicios asignadas.
- Buscar mascotas registradas.
- Consultar información necesaria para el servicio.
- Registrar baños y peluquería.
- Registrar tipo de champú utilizado.
- Registrar productos y observaciones.
- Actualizar el estado del servicio.
- Consultar el historial de cuidados.

Restricciones:
- No podrá registrar diagnósticos médicos.
- No podrá administrar vacunas.
- No podrá modificar tratamientos médicos.
- No podrá administrar usuarios.

#### 2.4 Recepcionista

Responsable de la atención administrativa
y coordinación de citas.

Permisos:
- Registrar propietarios.
- Registrar mascotas.
- Consultar información básica de mascotas.
- Gestionar citas presenciales.
- Consultar disponibilidad del calendario.
- Registrar check-in y asistencia.
- Gestionar cancelaciones y reprogramaciones.
- Consultar información de pagos.
- Registrar pagos y servicios.

Restricciones:
- No podrá modificar diagnósticos.
- No podrá modificar historiales médicos.
- No podrá administrar permisos de usuarios.

#### 2.5 Propietario de mascota

Usuario externo que podrá gestionar
sus mascotas desde la plataforma web.

Permisos:
- Crear y administrar su cuenta.
- Registrar varias mascotas.
- Consultar sus mascotas.
- Consultar historiales médicos y de cuidado.
- Adjuntar tarjetas de vacunación externas.
- Solicitar citas.
- Consultar disponibilidad.
- Realizar check-in.
- Consultar recordatorios.
- Consultar historial de servicios y pagos.

Restricciones:
- Solo podrá consultar mascotas asociadas
  a su propia cuenta.
- No podrá modificar registros médicos
  realizados por el personal.
- Los documentos externos aportados
  deberán identificarse como pendientes
  de revisión cuando corresponda.
- No podrá consultar información de otros clientes.

### 3. Matriz general de permisos

| Funcionalidad | Admin | Veterinario | Asistente | Recepción | Propietario |
|---|---|---|---|---|---|
| Administrar usuarios | Sí | No | No | No | No |
| Gestionar roles | Sí | No | No | No | No |
| Registrar mascotas | Sí | Sí | No | Sí | Sí |
| Buscar mascotas | Sí | Sí | Sí | Sí | Propias |
| Consultar historial médico | Según permiso | Sí | No | No | Propias |
| Registrar vacunas | No* | Sí | No | No | Solicitar revisión |
| Registrar diagnósticos | No | Sí | No | No | No |
| Registrar baños | Sí | No | Sí | No | No |
| Gestionar citas | Sí | Asignadas | Servicios asignados | Sí | Propias |
| Registrar check-in | Sí | No | No | Sí | Propias |
| Consultar auditoría | Sí | No | No | No | No |
| Gestionar pagos | Sí | No | No | Sí | Consultar propios |

*El administrador podrá disponer de permisos excepcionales debidamente autorizados y auditados, sin sustituir la responsabilidad clínica del veterinario.

### 4. Identificación de mascotas

Cada mascota tendrá un identificador único
asignado por la clínica veterinaria.

Este identificador permitirá:
- Localizar rápidamente el expediente.
- Consultar vacunas y tratamientos.
- Identificar servicios anteriores.
- Relacionar citas con la mascota correcta.
- Evitar confusiones entre animales con nombres similares.

### 5. Protección de historiales externos

Cuando el propietario adjunte una tarjeta
de vacunación de otra clínica:

1. El documento quedará asociado a la mascota.
2. Se identificará como documentación externa.
3. El veterinario podrá revisar la información.
4. Se registrarán las vacunas verificadas.
5. Se conservará la procedencia del documento.

### 6. Inactividad de cuentas

Se establecerá un período de referencia
de seis meses sin actividad comercial.

Al cumplirse este período, la cuenta podrá
pasar a un estado de inactividad o restricción
de reservas, sujeto a revisión administrativa.

La inactividad no implicará la eliminación
automática del historial médico ni de los
registros clínicos de la mascota.

### 7. Principio de seguridad

El sistema implementará control de acceso
basado en roles (RBAC).

Cada operación deberá verificar:
- La identidad del usuario.
- El rol asignado.
- Los permisos correspondientes.
- La propiedad o relación con la mascota.
- La autorización para ejecutar la operación.

Las operaciones sensibles deberán generar
registros de auditoría.

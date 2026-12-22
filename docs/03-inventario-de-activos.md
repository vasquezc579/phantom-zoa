
# PHANTOM ZOA
## 03 - Inventario de activos de información

### 1. Objetivo

Identificar los activos de información que
utilizará Phantom Zoa, determinar su importancia
y establecer las necesidades de protección.

La aplicación utilizará exclusivamente datos
ficticios durante el desarrollo y las pruebas.

### 2. Inventario de activos

| ID | Activo | Descripción | Criticidad |
|---|---|---|---|
| A01 | Cuentas de usuario | Correos, nombres y credenciales | Alta |
| A02 | Contraseñas | Credenciales de acceso | Crítica |
| A03 | Propietarios | Información de clientes | Alta |
| A04 | Mascotas | Identificación y datos de animales | Alta |
| A05 | Historial médico | Diagnósticos y tratamientos | Crítica |
| A06 | Vacunación | Vacunas, fechas y documentación | Alta |
| A07 | Citas | Fechas, horarios y servicios | Media |
| A08 | Pagos | Información de transacciones | Alta |
| A09 | Historial de cuidados | Baños, productos y observaciones | Media |
| A10 | Roles y permisos | Autorizaciones de usuarios | Crítica |
| A11 | Documentos adjuntos | Tarjetas de vacunación y archivos | Alta |
| A12 | Registros de auditoría | Actividades y modificaciones | Alta |
| A13 | Base de datos | Almacenamiento de información | Crítica |
| A14 | Código fuente | Archivos y lógica de la aplicación | Alta |
| A15 | Secretos de configuración | Claves y variables sensibles | Crítica |

### 3. Clasificación de información

#### Información pública
- Nombre comercial de Phantom Zoa.
- Descripción de servicios.
- Información general de la clínica.

#### Información interna
- Configuración de la aplicación.
- Catálogo de servicios.
- Disponibilidad de horarios.

#### Información confidencial
- Datos de propietarios.
- Expedientes de mascotas.
- Historiales médicos.
- Documentos de vacunación.
- Información de pagos.

#### Información crítica
- Contraseñas.
- Secretos de configuración.
- Credenciales administrativas.
- Roles y permisos.
- Base de datos y mecanismos de acceso.

### 4. Necesidades de protección

Los activos identificados requieren protección
según los siguientes principios:

**Confidencialidad**
Evitar que personas no autorizadas consulten
información de propietarios y mascotas.

**Integridad**
Evitar modificaciones no autorizadas de
diagnósticos, vacunas, tratamientos y pagos.

**Disponibilidad**
Garantizar que la información y los servicios
estén disponibles cuando sean necesarios.

**Trazabilidad**
Registrar las operaciones importantes para
poder identificar quién realizó cada cambio.

### 5. Controles de protección previstos

| Activo | Control propuesto |
|---|---|
| Cuentas | Autenticación segura |
| Contraseñas | Hash seguro de contraseñas |
| Propietarios | Control de acceso por usuario |
| Mascotas | Identificadores únicos |
| Historial médico | Permisos específicos |
| Vacunación | Validación y trazabilidad |
| Citas | Validación de disponibilidad |
| Pagos | Acceso restringido |
| Documentos | Validación de archivos |
| Roles | Control RBAC |
| Auditoría | Registro de operaciones |
| Base de datos | Acceso controlado y copias de seguridad |
| Código fuente | Revisión y análisis de seguridad |
| Secretos | Variables de entorno y protección de credenciales |

### 6. Consideraciones

Los documentos externos aportados por los
propietarios deberán conservar su procedencia.

Los registros clínicos deberán mantener su
integridad y trazabilidad.

La inactividad de una cuenta no justificará
la eliminación automática de información
médica o registros que deban conservarse.

### 7. Conclusión

El inventario permite identificar los activos
que requieren mayor protección dentro de
Phantom Zoa.

Esta información servirá como base para
construir el diagrama de flujo de datos
y desarrollar el modelo de amenazas STRIDE.

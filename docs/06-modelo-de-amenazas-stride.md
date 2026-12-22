
# PHANTOM ZOA
## 06 - Modelo de amenazas STRIDE

### 1. Objetivo

Identificar las posibles amenazas de seguridad
que pueden afectar a Phantom Zoa mediante
la metodología STRIDE.

El análisis permitirá identificar riesgos,
evaluar sus posibles consecuencias y establecer
medidas de mitigación desde el diseño
y desarrollo de la aplicación.

### 2. Metodología STRIDE

STRIDE clasifica las amenazas en seis categorías:

- S - Spoofing: suplantación de identidad.
- T - Tampering: manipulación de información.
- R - Repudiation: repudio de acciones.
- I - Information Disclosure: exposición de información.
- D - Denial of Service: denegación de servicio.
- E - Elevation of Privilege: elevación de privilegios.

### 3. Activos y componentes evaluados

- Cuentas y credenciales.
- Datos de propietarios.
- Expedientes de mascotas.
- Historiales médicos.
- Registros de vacunación.
- Citas y disponibilidad.
- Documentos adjuntos.
- Pagos.
- Roles y permisos.
- Base de datos.
- Registros de auditoría.
- Servicios externos.

### 4. Identificación de amenazas

#### S - Spoofing (Suplantación de identidad)

**Amenaza S01: Suplantación de propietarios**

Un atacante podría utilizar credenciales
robadas para ingresar a una cuenta y consultar
información de mascotas.

Mitigaciones:
- Almacenar contraseñas mediante hash seguro.
- Implementar autenticación segura.
- Limitar intentos de inicio de sesión.
- Incorporar recuperación de contraseñas segura.

**Amenaza S02: Suplantación de empleados**

Una persona podría intentar acceder al sistema
utilizando una cuenta de veterinario,
administrador o recepcionista.

Mitigaciones:
- Verificar la identidad de empleados.
- Restringir el registro público de cuentas internas.
- Aplicar autenticación reforzada a roles sensibles.
- Registrar inicios de sesión y accesos relevantes.

#### T - Tampering (Manipulación de información)

**Amenaza T01: Modificación no autorizada
de historiales médicos**

Un usuario podría intentar alterar diagnósticos,
vacunas o tratamientos registrados.

Mitigaciones:
- Aplicar permisos específicos por rol.
- Registrar las modificaciones realizadas.
- Conservar el usuario responsable y la fecha.
- Proteger los registros clínicos contra cambios
  no autorizados.

**Amenaza T02: Manipulación de citas**

Un atacante podría modificar horarios,
cancelar reservas o interferir con citas
pertenecientes a otros propietarios.

Mitigaciones:
- Validar la identidad y propiedad de la cita.
- Verificar disponibilidad antes de reservar.
- Utilizar transacciones en la base de datos.
- Evitar reservas simultáneas del mismo horario.

**Amenaza T03: Alteración de documentos externos**

Un usuario podría intentar presentar documentos
de vacunación modificados o información falsa.

Mitigaciones:
- Identificar los documentos como externos.
- Mantener el archivo original.
- Solicitar revisión del veterinario.
- Registrar quién verificó la información.
- No considerar verificada una vacuna
  únicamente por declaración del propietario.

#### R - Repudiation (Repudio)

**Amenaza R01: Negación de modificaciones**

Un empleado podría negar haber realizado
una modificación en un expediente médico.

Mitigaciones:
- Implementar registros de auditoría.
- Registrar usuario, fecha y operación.
- Proteger los registros contra modificaciones.
- Restringir el acceso a los registros de auditoría.

**Amenaza R02: Negación de operaciones comerciales**

Un usuario podría negar haber realizado
una operación relacionada con una cita,
cancelación o pago.

Mitigaciones:
- Registrar las operaciones comerciales.
- Conservar identificadores de transacción.
- Registrar cambios de estado.
- Generar comprobantes cuando corresponda.

#### I - Information Disclosure
(Exposición de información)

**Amenaza I01: Acceso a mascotas de otros propietarios**

Un usuario podría modificar el identificador
de una mascota en una solicitud para intentar
consultar información ajena.

Mitigaciones:
- Verificar la propiedad de cada mascota.
- Validar permisos en el servidor.
- No confiar únicamente en identificadores
  enviados por el navegador.
- Realizar pruebas contra vulnerabilidades IDOR/BOLA.

**Amenaza I02: Exposición de documentos médicos**

Documentos de vacunación, diagnósticos
o historiales podrían quedar accesibles
mediante enlaces públicos o rutas inseguras.

Mitigaciones:
- Almacenar documentos en ubicaciones privadas.
- Verificar permisos antes de descargar archivos.
- Evitar enlaces públicos permanentes.
- Restringir los tipos y tamaños de archivos.

**Amenaza I03: Exposición de credenciales**

Una contraseña, token o clave de configuración
podría quedar expuesta en el código fuente,
registros o repositorios.

Mitigaciones:
- Utilizar variables de entorno y secretos.
- No almacenar credenciales en GitHub.
- Implementar Gitleaks.
- Proteger tokens y limitar sus permisos.
- Evitar registrar contraseñas o tokens.

#### D - Denial of Service
(Denegación de servicio)

**Amenaza D01: Saturación de la aplicación**

Un atacante podría enviar numerosas solicitudes
para consumir recursos y afectar la disponibilidad.

Mitigaciones:
- Implementar límites de solicitudes.
- Validar entradas.
- Establecer tiempos de espera.
- Supervisar el consumo de recursos.
- Utilizar mecanismos de protección
  proporcionados por la infraestructura.

**Amenaza D02: Abuso del sistema de reservas**

Un usuario o atacante podría generar
numerosas reservas para bloquear horarios
y evitar que otros propietarios puedan reservar.

Mitigaciones:
- Limitar solicitudes de reservas.
- Validar la disponibilidad de horarios.
- Evitar reservas duplicadas.
- Implementar controles de cancelación.
- Registrar patrones de actividad sospechosa.

#### E - Elevation of Privilege
(Elevación de privilegios)

**Amenaza E01: Acceso a funciones administrativas**

Un propietario podría intentar utilizar
funciones reservadas para administradores
o empleados modificando solicitudes.

Mitigaciones:
- Implementar control de acceso basado en roles.
- Verificar permisos en el servidor.
- Denegar operaciones no autorizadas.
- Probar el acceso a rutas restringidas.

**Amenaza E02: Escalada de permisos entre empleados**

Un asistente o recepcionista podría intentar
obtener permisos de veterinario o administrador.

Mitigaciones:
- Restringir la asignación de roles.
- Permitir cambios de permisos únicamente
  a usuarios autorizados.
- Registrar modificaciones de roles.
- Aplicar el principio de mínimo privilegio.

### 5. Resumen de amenazas

| ID | Categoría | Amenaza |
|---|---|---|
| S01 | Spoofing | Suplantación de propietarios |
| S02 | Spoofing | Suplantación de empleados |
| T01 | Tampering | Modificación de historiales |
| T02 | Tampering | Manipulación de citas |
| T03 | Tampering | Alteración de documentos |
| R01 | Repudiation | Negación de modificaciones |
| R02 | Repudiation | Negación de operaciones |
| I01 | Information Disclosure | Acceso a mascotas ajenas |
| I02 | Information Disclosure | Exposición de documentos |
| I03 | Information Disclosure | Exposición de credenciales |
| D01 | Denial of Service | Saturación de la aplicación |
| D02 | Denial of Service | Abuso de reservas |
| E01 | Elevation of Privilege | Acceso administrativo indebido |
| E02 | Elevation of Privilege | Escalada de permisos |

### 6. Priorización inicial

Las amenazas deberán evaluarse según
su probabilidad e impacto.

Se dará prioridad a:

- Acceso indebido a expedientes médicos.
- Exposición de credenciales.
- Modificación de registros clínicos.
- Escalada de privilegios.
- Exposición de documentos personales.

La valoración definitiva se realizará mediante
una matriz de riesgos, considerando la
probabilidad y el impacto de cada amenaza.

### 7. Conclusión

El análisis STRIDE permitió identificar
14 amenazas distribuidas en las seis categorías.

Las medidas propuestas servirán como base
para implementar controles de seguridad,
pruebas y mecanismos de protección durante
el desarrollo de Phantom Zoa.

Las amenazas identificadas deberán revisarse
nuevamente cuando se modifique la arquitectura
o se incorporen nuevas funcionalidades.

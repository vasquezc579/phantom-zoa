
# PHANTOM ZOA
## 08 - Plan de controles de seguridad

### 1. Objetivo

Establecer los controles técnicos y administrativos
que se implementarán para proteger Phantom Zoa
contra las amenazas identificadas en el análisis STRIDE.

Los controles estarán orientados a proteger
la confidencialidad, integridad, disponibilidad
y trazabilidad de la información.

### 2. Autenticación y gestión de usuarios

Objetivo:
Evitar accesos no autorizados a la aplicación.

Controles:

- Implementar autenticación mediante credenciales.
- Almacenar contraseñas utilizando algoritmos
  seguros de hash, como Argon2id.
- No almacenar contraseñas en texto plano.
- Implementar recuperación segura de contraseñas.
- Limitar los intentos de inicio de sesión.
- Implementar cierre de sesión.
- Proteger las sesiones de usuario.
- Aplicar autenticación reforzada para cuentas
  administrativas cuando corresponda.

Amenazas relacionadas:
S01, S02, I03.

Verificación:
Realizar pruebas de autenticación, recuperación
de contraseñas y acceso con credenciales incorrectas.

### 3. Control de acceso basado en roles (RBAC)

Objetivo:
Garantizar que cada usuario solamente pueda
realizar las operaciones autorizadas.

Controles:

- Implementar los roles definidos en el proyecto.
- Verificar permisos en el servidor.
- Restringir funciones administrativas.
- Evitar que un usuario pueda modificar su propio rol.
- Validar los permisos en cada operación sensible.
- Restringir el acceso a mascotas de otros propietarios.
- Aplicar el principio de mínimo privilegio.

Amenazas relacionadas:
I01, E01, E02.

Verificación:
Realizar pruebas de acceso utilizando cuentas
de propietario, veterinario, asistente,
recepcionista y administrador.

### 4. Protección de información médica

Objetivo:
Garantizar la integridad y confidencialidad
de los expedientes veterinarios.

Controles:

- Restringir el acceso a expedientes médicos.
- Permitir modificaciones clínicas únicamente
  a personal autorizado.
- Registrar quién realizó cada modificación.
- Conservar fecha y hora de las operaciones.
- Identificar documentos externos.
- Registrar la revisión de documentos
  por parte del veterinario.
- Evitar la eliminación no autorizada
  de registros clínicos.

Amenazas relacionadas:
T01, T03, R01, I01.

Verificación:
Comprobar que los usuarios sin permisos
no puedan modificar ni consultar expedientes.

### 5. Protección de citas y disponibilidad

Objetivo:
Evitar manipulaciones y reservas duplicadas.

Controles:

- Verificar disponibilidad antes de reservar.
- Impedir reservas simultáneas del mismo horario
  para el mismo recurso.
- Validar las fechas y horarios.
- Restringir modificaciones de citas ajenas.
- Registrar cancelaciones y reprogramaciones.
- Implementar límites para solicitudes repetitivas.
- Registrar el estado de cada reserva.

Amenazas relacionadas:
T02, D02, R02.

Verificación:
Realizar pruebas de reservas simultáneas,
cancelaciones y modificaciones no autorizadas.

### 6. Protección de documentos adjuntos

Objetivo:
Evitar que archivos maliciosos o no autorizados
comprometan la aplicación.

Controles:

- Permitir únicamente formatos autorizados.
- Validar la extensión y el contenido real del archivo.
- Establecer límites de tamaño.
- Generar nombres internos para los archivos.
- Almacenar documentos fuera de directorios públicos.
- Verificar permisos antes de permitir descargas.
- Evitar ejecutar archivos adjuntos.
- Mantener los documentos externos identificados
  como pendientes de verificación cuando corresponda.

Amenazas relacionadas:
T03, I02.

Verificación:
Probar archivos válidos, formatos no permitidos
y accesos no autorizados a documentos.

### 7. Protección de base de datos

Objetivo:
Proteger la información almacenada
contra accesos y modificaciones indebidas.

Controles:

- Utilizar consultas SQL parametrizadas.
- Validar los datos recibidos.
- Restringir las conexiones a la base de datos.
- Aplicar permisos mínimos.
- Evitar exponer credenciales.
- Realizar copias de seguridad.
- Proteger los respaldos.
- Registrar errores sin revelar información sensible.

Amenazas relacionadas:
T01, I01, I02, I03.

Verificación:
Realizar pruebas de entradas maliciosas,
permisos y consultas a la base de datos.

### 8. Protección de disponibilidad

Objetivo:
Mantener la aplicación disponible
y reducir los efectos de solicitudes abusivas.

Controles:

- Implementar límites de solicitudes.
- Validar las entradas de los usuarios.
- Establecer tiempos de espera.
- Supervisar errores y consumo de recursos.
- Evitar operaciones repetitivas innecesarias.
- Implementar mecanismos de respaldo y recuperación.

Amenazas relacionadas:
D01, D02.

Verificación:
Realizar pruebas controladas de carga
y solicitudes repetitivas.

### 9. Auditoría y trazabilidad

Objetivo:
Identificar las operaciones realizadas
por los usuarios dentro de la aplicación.

Controles:

- Registrar inicios de sesión relevantes.
- Registrar modificaciones de expedientes.
- Registrar cambios de permisos.
- Registrar operaciones sobre citas.
- Registrar operaciones administrativas.
- Conservar identificador del usuario,
  fecha, hora y tipo de operación.
- Restringir la modificación de los registros.
- Evitar almacenar contraseñas y tokens
  en los registros de auditoría.

Amenazas relacionadas:
R01, R02, T01, E02.

Verificación:
Comprobar que las operaciones sensibles
generen registros de auditoría.

### 10. Protección de comunicaciones

Objetivo:
Proteger la información transmitida
entre los usuarios y el servidor.

Controles:

- Utilizar HTTPS.
- Proteger las cookies de sesión.
- Aplicar atributos Secure y HttpOnly.
- Configurar SameSite en las cookies.
- Implementar protección CSRF cuando corresponda.
- Evitar transmitir credenciales mediante URL.
- Configurar encabezados de seguridad HTTP.

Amenazas relacionadas:
S01, I02, I03.

Verificación:
Revisar las comunicaciones y configuraciones
de seguridad del servidor.

### 11. Seguridad durante el desarrollo

Objetivo:
Detectar vulnerabilidades antes de publicar
nuevas versiones de Phantom Zoa.

Herramientas previstas:

- SonarQube Cloud: análisis estático del código.
- Gitleaks: detección de secretos.
- Trivy: análisis de dependencias e imágenes.
- Pytest: ejecución de pruebas automatizadas.
- GitHub Actions: integración continua.
- GitHub: control de versiones y revisión de cambios.

Controles:

- No publicar secretos en el repositorio.
- Revisar vulnerabilidades detectadas.
- Corregir errores antes del despliegue.
- Ejecutar pruebas automatizadas.
- Mantener dependencias actualizadas.
- Revisar los cambios antes de integrarlos.

Amenazas relacionadas:
S01, T01, I03, E01.

Verificación:
Revisar los resultados de las herramientas
y conservar evidencias de las ejecuciones.

### 12. Gestión de riesgos y cumplimiento

Objetivo:
Mantener un proceso de revisión continua
de los controles de seguridad.

Controles:

- Mantener actualizada la matriz de riesgos.
- Revisar los permisos periódicamente.
- Documentar incidentes.
- Establecer políticas de conservación de datos.
- Informar a los usuarios sobre el tratamiento
  de sus datos personales.
- Evaluar los proveedores externos.
- Revisar las obligaciones legales aplicables
  en Panamá.

Referencias:

- ISO/IEC 27001:2022.
- ISO/IEC 27002:2022.
- OWASP Top 10.
- OWASP ASVS.
- Ley 81 de 2019 de Panamá.
- Decreto Ejecutivo 285 de 2021.

### 13. Estado de implementación

Los controles descritos representan
los requisitos de seguridad previstos.

Su implementación deberá verificarse
mediante pruebas técnicas y evidencias.

| Control | Estado |
|---|---|
| Autenticación segura | Pendiente |
| Control RBAC | Pendiente |
| Protección de expedientes | Pendiente |
| Protección de citas | Pendiente |
| Validación de documentos | Pendiente |
| Protección de base de datos | Pendiente |
| Protección de disponibilidad | Pendiente |
| Auditoría | Pendiente |
| HTTPS y sesiones seguras | Pendiente |
| Análisis de seguridad | Pendiente |

### 14. Conclusión

El plan establece las medidas necesarias
para reducir los riesgos identificados
en Phantom Zoa.

Los controles serán implementados
progresivamente durante el desarrollo
y deberán verificarse antes de considerar
la aplicación preparada para su publicación.

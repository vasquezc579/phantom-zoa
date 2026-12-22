
# PHANTOM ZOA
## 09 - Plan de pruebas de seguridad

### 1. Objetivo

Definir las pruebas de seguridad que se
realizarán durante el desarrollo de Phantom Zoa
para comprobar la efectividad de los controles
implementados.

Las pruebas se ejecutarán en un entorno
controlado utilizando información ficticia.

### 2. Alcance

Se evaluarán los siguientes componentes:

- Autenticación y gestión de usuarios.
- Control de acceso por roles.
- Registro y consulta de mascotas.
- Expedientes médicos y vacunación.
- Gestión de citas.
- Documentos adjuntos.
- Base de datos.
- Auditoría.
- Comunicaciones.
- Dependencias y código fuente.

### 3. Entorno de pruebas

Las pruebas se realizarán utilizando:

- Aplicación Phantom Zoa en desarrollo.
- Base de datos de pruebas.
- Usuarios ficticios.
- Mascotas ficticias.
- Documentos de ejemplo.
- Pytest y FastAPI TestClient.
- SonarQube Cloud.
- Gitleaks.
- Trivy.

No se utilizarán datos personales ni
expedientes médicos reales.

### 4. Pruebas de autenticación

| ID | Prueba | Resultado esperado |
|---|---|---|
| P01 | Iniciar sesión con credenciales válidas | Acceso permitido |
| P02 | Iniciar sesión con contraseña incorrecta | Acceso denegado |
| P03 | Iniciar sesión con usuario inexistente | Acceso denegado |
| P04 | Enviar campos obligatorios vacíos | Solicitud rechazada |
| P05 | Intentar acceder a una sesión cerrada | Acceso denegado |

### 5. Pruebas de autorización y roles

| ID | Prueba | Resultado esperado |
|---|---|---|
| P06 | Propietario consulta su mascota | Acceso permitido |
| P07 | Propietario consulta mascota ajena | Acceso denegado |
| P08 | Asistente intenta registrar diagnóstico | Acceso denegado |
| P09 | Recepcionista intenta modificar vacunas | Acceso denegado |
| P10 | Veterinario registra una consulta | Acceso permitido |
| P11 | Propietario intenta acceder al panel administrativo | Acceso denegado |

### 6. Pruebas de integridad

| ID | Prueba | Resultado esperado |
|---|---|---|
| P12 | Modificar un expediente sin permisos | Operación rechazada |
| P13 | Alterar el identificador de una mascota | Acceso restringido |
| P14 | Modificar una cita ajena | Operación rechazada |
| P15 | Registrar una vacuna externa | Queda pendiente de validación |
| P16 | Modificar el rol desde una solicitud | Operación rechazada |

### 7. Pruebas de validación de entradas

| ID | Prueba | Resultado esperado |
|---|---|---|
| P17 | Enviar caracteres especiales | Entrada validada |
| P18 | Intentar SQL Injection | Solicitud controlada |
| P19 | Enviar datos con formato incorrecto | Solicitud rechazada |
| P20 | Enviar identificadores fuera de rango | Solicitud rechazada |
| P21 | Enviar campos excesivamente largos | Solicitud rechazada |

### 8. Pruebas de documentos

| ID | Prueba | Resultado esperado |
|---|---|---|
| P22 | Adjuntar PDF permitido | Archivo aceptado |
| P23 | Adjuntar extensión no permitida | Archivo rechazado |
| P24 | Adjuntar archivo demasiado grande | Archivo rechazado |
| P25 | Intentar acceder a documento ajeno | Acceso denegado |
| P26 | Intentar ejecutar un archivo adjunto | Operación impedida |

### 9. Pruebas de disponibilidad y citas

| ID | Prueba | Resultado esperado |
|---|---|---|
| P27 | Reservar horario disponible | Reserva aceptada |
| P28 | Reservar horario ocupado | Reserva rechazada |
| P29 | Crear reservas simultáneas | No se generan duplicados |
| P30 | Enviar solicitudes repetitivas | Aplicación aplica límites |

### 10. Pruebas de auditoría

| ID | Prueba | Resultado esperado |
|---|---|---|
| P31 | Modificar historial médico | Operación registrada |
| P32 | Cambiar permisos de usuario | Operación registrada |
| P33 | Cancelar una cita | Operación registrada |
| P34 | Consultar registros de auditoría sin permiso | Acceso denegado |

### 11. Pruebas de seguridad del código

| ID | Herramienta | Resultado esperado |
|---|---|---|
| P35 | SonarQube Cloud | Análisis ejecutado |
| P36 | Gitleaks | Sin secretos expuestos |
| P37 | Trivy | Vulnerabilidades identificadas y evaluadas |
| P38 | Pytest | Pruebas automatizadas ejecutadas |
| P39 | GitHub Actions | Pipeline ejecutado correctamente |

### 12. Criterios de aceptación

Una prueba se considerará satisfactoria cuando:

- El resultado obtenido coincida con el esperado.
- No se permita acceso a recursos no autorizados.
- Las operaciones sensibles generen auditoría.
- Los datos inválidos sean rechazados.
- Las vulnerabilidades detectadas sean evaluadas.
- Los errores identificados sean corregidos
  y probados nuevamente.

No se considerará segura una funcionalidad
únicamente por haber sido documentada.

### 13. Registro de resultados

Durante la ejecución se utilizará la siguiente
estructura para conservar evidencias:

| ID | Resultado esperado | Resultado obtenido | Estado | Evidencia |
|---|---|---|---|---|
| P01 | Acceso permitido | Pendiente | Pendiente | Por registrar |
| P02 | Acceso denegado | Pendiente | Pendiente | Por registrar |
| P07 | Acceso denegado | Pendiente | Pendiente | Por registrar |
| P18 | Solicitud controlada | Pendiente | Pendiente | Por registrar |
| P25 | Acceso denegado | Pendiente | Pendiente | Por registrar |
| P35 | Análisis ejecutado | Pendiente | Pendiente | Por registrar |
| P36 | Sin secretos expuestos | Pendiente | Pendiente | Por registrar |
| P37 | Vulnerabilidades evaluadas | Pendiente | Pendiente | Por registrar |
| P38 | Pruebas ejecutadas | Pendiente | Pendiente | Por registrar |

### 14. Conclusión

El plan permitirá verificar progresivamente
la seguridad de Phantom Zoa.

Los resultados obtenidos serán documentados
mediante evidencias y servirán para demostrar
la implementación de los controles de seguridad.

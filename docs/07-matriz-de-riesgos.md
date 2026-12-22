
# PHANTOM ZOA
## 07 - Matriz de evaluación de riesgos

### 1. Objetivo

Evaluar los riesgos de seguridad identificados
en el análisis STRIDE, considerando la probabilidad
de ocurrencia y el impacto que podrían generar
sobre la aplicación Phantom Zoa.

Esta evaluación permitirá establecer prioridades
y definir las medidas de tratamiento necesarias
para reducir los riesgos.

### 2. Metodología de evaluación

Se utilizará una escala de valores del 1 al 5
para evaluar cada amenaza.

#### Probabilidad

| Valor | Clasificación | Descripción |
|---|---|---|
| 1 | Muy baja | Poco probable |
| 2 | Baja | Podría ocurrir excepcionalmente |
| 3 | Media | Puede ocurrir |
| 4 | Alta | Es probable que ocurra |
| 5 | Muy alta | Puede ocurrir frecuentemente |

#### Impacto

| Valor | Clasificación | Descripción |
|---|---|---|
| 1 | Insignificante | Efectos mínimos |
| 2 | Menor | Afectación limitada |
| 3 | Moderado | Interrupción o afectación considerable |
| 4 | Mayor | Afectación importante de información o servicios |
| 5 | Crítico | Compromiso grave de información o sistema |

### 3. Cálculo del nivel de riesgo

Se utilizará la siguiente fórmula:

RIESGO = PROBABILIDAD × IMPACTO

#### Clasificación de riesgos

| Resultado | Nivel | Prioridad |
|---|---|---|
| 1 - 4 | Bajo | Baja |
| 5 - 9 | Moderado | Media |
| 10 - 16 | Alto | Alta |
| 17 - 25 | Crítico | Inmediata |

### 4. Matriz de evaluación de amenazas

Los valores representan una evaluación inicial
del proyecto y deberán revisarse después
de implementar y probar los controles.

| ID | Amenaza | Prob. | Impacto | Riesgo | Nivel |
|---|---|---:|---:|---:|---|
| S01 | Suplantación de propietarios | 4 | 4 | 16 | Alto |
| S02 | Suplantación de empleados | 3 | 5 | 15 | Alto |
| T01 | Modificación de historiales médicos | 3 | 5 | 15 | Alto |
| T02 | Manipulación de citas | 4 | 3 | 12 | Alto |
| T03 | Alteración de documentos | 3 | 4 | 12 | Alto |
| R01 | Negación de modificaciones | 3 | 4 | 12 | Alto |
| R02 | Negación de operaciones comerciales | 3 | 3 | 9 | Moderado |
| I01 | Acceso a mascotas ajenas | 4 | 5 | 20 | Crítico |
| I02 | Exposición de documentos médicos | 3 | 5 | 15 | Alto |
| I03 | Exposición de credenciales | 3 | 5 | 15 | Alto |
| D01 | Saturación de la aplicación | 3 | 4 | 12 | Alto |
| D02 | Abuso del sistema de reservas | 4 | 3 | 12 | Alto |
| E01 | Acceso administrativo indebido | 3 | 5 | 15 | Alto |
| E02 | Escalada de permisos | 3 | 5 | 15 | Alto |

### 5. Priorización de riesgos

#### Riesgos críticos

**I01 - Acceso a mascotas de otros propietarios**

Es el riesgo de mayor prioridad porque podría
permitir que un usuario consulte información
privada de otros clientes.

Tratamiento:
- Validar la propiedad de cada mascota.
- Implementar autorización en el servidor.
- Realizar pruebas contra IDOR/BOLA.
- Denegar accesos no autorizados.

#### Riesgos altos

**S01 y S02 - Suplantación de identidad**

Tratamiento:
- Implementar autenticación segura.
- Proteger las contraseñas.
- Restringir intentos de acceso.
- Aplicar autenticación reforzada a cuentas sensibles.

**T01 - Manipulación de historiales médicos**

Tratamiento:
- Aplicar permisos por rol.
- Registrar modificaciones.
- Mantener trazabilidad de los registros clínicos.

**T02 y T03 - Manipulación de citas y documentos**

Tratamiento:
- Validar operaciones en el servidor.
- Verificar disponibilidad de horarios.
- Revisar documentos externos.
- Registrar cambios importantes.

**R01 - Negación de modificaciones**

Tratamiento:
- Implementar registros de auditoría.
- Registrar usuario, fecha y operación.
- Restringir la modificación de registros.

**I02 e I03 - Exposición de información**

Tratamiento:
- Almacenar documentos de forma privada.
- Proteger credenciales.
- Utilizar variables de entorno.
- Evitar la exposición de información sensible.

**D01 y D02 - Denegación de servicio y abuso de reservas**

Tratamiento:
- Aplicar límites de solicitudes.
- Validar reservas.
- Evitar operaciones duplicadas.
- Supervisar actividad sospechosa.

**E01 y E02 - Elevación de privilegios**

Tratamiento:
- Aplicar control de acceso RBAC.
- Validar permisos en cada operación.
- Restringir la asignación de roles.
- Registrar cambios administrativos.

**R02 - Negación de operaciones comerciales**

Tratamiento:
- Registrar transacciones.
- Mantener identificadores de operación.
- Generar comprobantes cuando corresponda.

### 6. Plan de tratamiento de riesgos

| Prioridad | Acción |
|---|---|
| Crítica | Implementar controles de acceso y propiedad de recursos |
| Alta | Proteger autenticación, expedientes y documentos |
| Alta | Implementar auditoría y control de privilegios |
| Alta | Proteger disponibilidad y reservas |
| Moderada | Fortalecer registros de operaciones comerciales |

### 7. Riesgo residual

Después de implementar las medidas de seguridad,
se realizará una nueva evaluación para determinar
si los riesgos han disminuido.

El riesgo residual representa el nivel de riesgo
que permanece después de aplicar los controles.

No se considerará eliminado un riesgo únicamente
por haber documentado una medida de mitigación.

Será necesario verificar su implementación
mediante pruebas técnicas y evidencias.

### 8. Seguimiento y revisión

La matriz deberá actualizarse cuando:

- Se incorporen nuevas funcionalidades.
- Se modifiquen los permisos de usuarios.
- Se integren servicios externos.
- Se identifiquen nuevas vulnerabilidades.
- Se produzcan incidentes de seguridad.
- Se implementen nuevos controles.

### 9. Conclusión

La evaluación permitió identificar los riesgos
que requieren mayor atención dentro de Phantom Zoa.

Se identificó el acceso indebido a información
de otras mascotas como el riesgo crítico
de mayor prioridad.

La matriz servirá como guía para implementar
los controles de seguridad y verificar
su efectividad durante el desarrollo.

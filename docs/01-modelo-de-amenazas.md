
# PHANTOM ZOA
# CHECK 1 - MODELO DE AMENAZAS

## 1. Descripción del sistema

Phantom Zoa es una aplicación web de gestión
veterinaria diseñada para administrar propietarios,
mascotas, citas e historiales veterinarios.

El sistema permitirá que los propietarios
registren sus mascotas y consulten su información,
mientras que el personal autorizado podrá gestionar
las citas y los registros correspondientes
a sus funciones.

La aplicación será desarrollada utilizando Python,
FastAPI, SQLite y tecnologías web.

El proyecto se implementará inicialmente
en un entorno académico con información ficticia.

## 2. Objetivos de seguridad

Los principales objetivos de seguridad son:

- Confidencialidad: impedir que usuarios
  no autorizados consulten información privada.
- Integridad: evitar modificaciones no autorizadas
  de expedientes y registros.
- Disponibilidad: mantener la aplicación accesible.
- Autenticación: verificar la identidad de los usuarios.
- Autorización: limitar las operaciones según
  los permisos asignados.
- Trazabilidad: registrar las operaciones importantes.

## 3. Usuarios y roles

Se consideran los siguientes perfiles:

| Rol | Responsabilidades |
|---|---|
| Administrador | Gestionar usuarios, permisos y configuración |
| Propietario | Registrar y consultar sus mascotas y citas |
| Veterinario | Consultar expedientes y registrar información médica |
| Asistente | Registrar servicios de cuidado |
| Recepcionista | Gestionar citas y operaciones administrativas |

Los permisos deberán verificarse en el servidor.
No se confiará únicamente en las restricciones
visuales de la interfaz.

## 4. Inventario de activos

| ID | Activo | Criticidad |
|---|---|---|
| A01 | Credenciales de usuarios | Alta |
| A02 | Datos personales de propietarios | Alta |
| A03 | Información de mascotas | Media |
| A04 | Historiales médicos | Alta |
| A05 | Registros de vacunación | Alta |
| A06 | Citas y disponibilidad | Media |
| A07 | Documentos adjuntos | Alta |
| A08 | Información de pagos | Alta |
| A09 | Roles y permisos | Alta |
| A10 | Base de datos | Alta |
| A11 | Registros de auditoría | Alta |
| A12 | Código fuente y secretos | Alta |

## 5. Diagrama de flujo de datos (DFD)

El DFD representa la interacción entre
los usuarios, los procesos internos,
los almacenes de información y los servicios
externos de Phantom Zoa.

### 5.1 Entidades externas

- Propietario.
- Administrador.
- Veterinario.
- Asistente.
- Recepcionista.
- Servicio de correo.
- Proveedor de pagos (futura integración).

### 5.2 Procesos principales

- P1: Autenticación y autorización.
- P2: Gestión de propietarios y mascotas.
- P3: Gestión de citas.
- P4: Gestión de expedientes médicos.
- P5: Gestión de servicios de cuidado.
- P6: Gestión de pagos.
- P7: Administración y auditoría.

### 5.3 Almacenes de datos

- D1: Usuarios y credenciales.
- D2: Propietarios y mascotas.
- D3: Citas y disponibilidad.
- D4: Historiales médicos y vacunación.
- D5: Servicios de cuidado.
- D6: Pagos.
- D7: Registros de auditoría.
- D8: Documentos adjuntos.

### 5.4 Representación del DFD

```mermaid
flowchart TB
    PRO["Propietario"]
    ADM["Administrador"]
    VET["Veterinario"]
    ASI["Asistente"]
    REC["Recepcionista"]
    MAIL["Servicio de correo"]
    PAY["Proveedor de pagos"]

    subgraph EXT["Zona externa"]
        PRO
        ADM
        VET
        ASI
        REC
    end

    subgraph APP["Zona de aplicación - Phantom Zoa"]
        AUTH["P1 - Autenticación y autorización"]
        PET["P2 - Gestión de mascotas"]
        CIT["P3 - Gestión de citas"]
        MED["P4 - Expedientes médicos"]
        SER["P5 - Servicios de cuidado"]
        PAG["P6 - Gestión de pagos"]
        AUD["P7 - Administración y auditoría"]
    end

    subgraph DATA["Zona de almacenamiento"]
        D1[("D1 - Usuarios")]
        D2[("D2 - Mascotas")]
        D3[("D3 - Citas")]
        D4[("D4 - Historial médico")]
        D5[("D5 - Servicios")]
        D6[("D6 - Pagos")]
        D7[("D7 - Auditoría")]
        D8[("D8 - Documentos")]
    end

    PRO --> AUTH
    ADM --> AUTH
    VET --> AUTH
    ASI --> AUTH
    REC --> AUTH

    AUTH <--> D1
    AUTH --> PET
    AUTH --> CIT
    AUTH --> MED
    AUTH --> SER
    AUTH --> PAG
    AUTH --> AUD

    PET <--> D2
    PET <--> D8
    CIT <--> D3
    MED <--> D4
    MED <--> D8
    SER <--> D5
    PAG <--> D6

    PET --> AUD
    CIT --> AUD
    MED --> AUD
    SER --> AUD
    PAG --> AUD
    AUD <--> D7

    CIT --> MAIL
    PAG --> PAY
    PAY --> PAG
```

### 5.5 Fronteras de confianza

Se identifican tres zonas principales:

1. Zona externa: dispositivos y usuarios que
   acceden a la aplicación.
2. Zona de aplicación: procesos internos que
   reciben, validan y ejecutan solicitudes.
3. Zona de almacenamiento: bases de datos
   y documentos protegidos.

Las fronteras representan cambios de nivel
de confianza. Las solicitudes deberán
autenticarse, validarse y autorizarse
antes de acceder a información protegida.

El diagrama definitivo también se entregará
como imagen PNG.

## 6. Metodología STRIDE

Se utilizará STRIDE para identificar amenazas
de seguridad en los componentes de Phantom Zoa.

Las seis categorías son:

- S: Spoofing - Suplantación de identidad.
- T: Tampering - Manipulación de información.
- R: Repudiation - Repudio de acciones.
- I: Information Disclosure - Exposición de información.
- D: Denial of Service - Denegación de servicio.
- E: Elevation of Privilege - Elevación de privilegios.

## 7. Identificación de amenazas y mitigaciones

### S - Spoofing

**S01 - Suplantación de propietarios**

Un atacante podría utilizar credenciales
robadas para ingresar a una cuenta.

Mitigaciones:
- Hash seguro de contraseñas.
- Limitación de intentos de acceso.
- Recuperación segura de contraseñas.
- Protección de sesiones.

**S02 - Suplantación de empleados**

Una persona podría intentar acceder
utilizando una cuenta interna.

Mitigaciones:
- Verificación de identidad.
- Registro de accesos.
- Restricción del registro de cuentas internas.
- Autenticación reforzada para roles sensibles.

### T - Tampering

**T01 - Modificación de historiales médicos**

Un usuario podría intentar alterar
diagnósticos o registros de vacunación.

Mitigaciones:
- Control de acceso por roles.
- Auditoría de modificaciones.
- Registro de usuario y fecha.
- Restricción de operaciones clínicas.

**T02 - Manipulación de citas**

Un atacante podría modificar reservas
o interferir con horarios de otros usuarios.

Mitigaciones:
- Validación de propiedad de las citas.
- Verificación de disponibilidad.
- Transacciones en la base de datos.
- Prevención de reservas duplicadas.

**T03 - Alteración de documentos externos**

Un propietario podría presentar documentos
de vacunación modificados.

Mitigaciones:
- Identificación de documentos externos.
- Revisión por parte del veterinario.
- Conservación del documento original.
- Registro de las verificaciones realizadas.

### R - Repudiation

**R01 - Negación de modificaciones**

Un empleado podría negar haber modificado
un expediente.

Mitigaciones:
- Registros de auditoría.
- Identificación del usuario responsable.
- Registro de fecha y operación.
- Protección de los registros.

**R02 - Negación de operaciones comerciales**

Un usuario podría negar haber realizado
una operación relacionada con una cita o pago.

Mitigaciones:
- Identificadores de transacción.
- Registro de cambios de estado.
- Conservación de comprobantes.
- Trazabilidad de operaciones.

### I - Information Disclosure

**I01 - Acceso a mascotas ajenas**

Un propietario podría modificar un identificador
para consultar información de otro cliente.

Mitigaciones:
- Validación de propiedad en el servidor.
- Autorización en cada solicitud.
- Pruebas contra IDOR/BOLA.
- Denegación de accesos no autorizados.

**I02 - Exposición de documentos médicos**

Documentos y expedientes podrían quedar
accesibles mediante enlaces públicos.

Mitigaciones:
- Almacenamiento privado.
- Verificación de permisos.
- Restricción de descargas.
- Protección de documentos adjuntos.

**I03 - Exposición de credenciales**

Secretos o contraseñas podrían quedar
expuestos en el código fuente.

Mitigaciones:
- Variables de entorno.
- Gitleaks.
- Protección de tokens.
- Exclusión de secretos del repositorio.

### D - Denial of Service

**D01 - Saturación de la aplicación**

Un atacante podría enviar solicitudes
repetitivas para consumir recursos.

Mitigaciones:
- Límites de solicitudes.
- Validación de entradas.
- Tiempos de espera.
- Supervisión de recursos.

**D02 - Abuso del sistema de reservas**

Un usuario podría generar reservas excesivas
para bloquear horarios disponibles.

Mitigaciones:
- Límites de reservas.
- Validación de disponibilidad.
- Prevención de duplicados.
- Registro de actividad sospechosa.

### E - Elevation of Privilege

**E01 - Acceso administrativo indebido**

Un propietario podría intentar utilizar
funciones exclusivas del administrador.

Mitigaciones:
- Control de acceso RBAC.
- Verificación de permisos en el servidor.
- Restricción de rutas administrativas.
- Pruebas de autorización.

**E02 - Escalada de permisos**

Un asistente podría intentar obtener
permisos de veterinario o administrador.

Mitigaciones:
- Principio de mínimo privilegio.
- Restricción de asignación de roles.
- Registro de cambios de permisos.
- Verificación de autorización.

## 8. Resumen de amenazas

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
| D01 | Denial of Service | Saturación de aplicación |
| D02 | Denial of Service | Abuso de reservas |
| E01 | Elevation of Privilege | Acceso administrativo indebido |
| E02 | Elevation of Privilege | Escalada de permisos |

## 9. Priorización inicial

Las amenazas se evaluarán considerando
su probabilidad e impacto.

Se dará especial prioridad a:

- Acceso a expedientes de otras mascotas.
- Exposición de credenciales.
- Modificación de historiales médicos.
- Elevación de privilegios.
- Exposición de documentos.

La evaluación detallada se encuentra
en la matriz de riesgos del proyecto.

## 10. Tratamiento de amenazas

Las medidas de mitigación serán implementadas
durante el desarrollo de Phantom Zoa.

Se realizarán pruebas para verificar
la efectividad de los controles.

Las amenazas no se considerarán resueltas
únicamente por estar documentadas.

## 11. Conclusión

El modelo de amenazas permitió identificar
14 amenazas distribuidas en las seis categorías
de STRIDE.

El DFD facilita la identificación de los flujos
de información y las fronteras de confianza.

Las mitigaciones propuestas servirán como base
para implementar controles de seguridad
y realizar pruebas durante el desarrollo
de Phantom Zoa.
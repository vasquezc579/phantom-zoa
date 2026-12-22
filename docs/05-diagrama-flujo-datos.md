
# PHANTOM ZOA
## 05 - Diagrama de Flujo de Datos (DFD)

### 1. Objetivo

Representar el flujo de información entre los
usuarios, los componentes de Phantom Zoa,
los servicios externos y la base de datos.

El diagrama permitirá identificar los puntos
de entrada, almacenamiento y transferencia
de información para facilitar el análisis
de amenazas de seguridad.

### 2. Entidades externas

- Propietario: registra mascotas y solicita citas.
- Administrador: administra usuarios y configuración.
- Veterinario: consulta expedientes y registra
  información médica.
- Asistente: registra servicios de cuidado.
- Recepcionista: gestiona citas y pagos.
- Servicio de correo: envía notificaciones.
- Proveedor de pagos: procesa transacciones
  en una futura integración real.

### 3. Procesos principales

- P1: Autenticación y autorización.
- P2: Gestión de propietarios y mascotas.
- P3: Gestión de citas.
- P4: Gestión de expedientes médicos.
- P5: Gestión de servicios de cuidado.
- P6: Gestión de pagos.
- P7: Administración y auditoría.

### 4. Almacenes de datos

- D1: Usuarios y credenciales.
- D2: Propietarios y mascotas.
- D3: Citas y disponibilidad.
- D4: Historiales médicos y vacunación.
- D5: Servicios de cuidado.
- D6: Pagos.
- D7: Registros de auditoría.
- D8: Documentos adjuntos.

### 5. Diagrama de flujo de datos

```mermaid
flowchart TB
    PRO["Propietario"]
    ADM["Administrador"]
    VET["Veterinario"]
    ASI["Asistente veterinario"]
    REC["Recepcionista"]
    MAIL["Servicio de correo"]
    PAY["Proveedor de pagos"]

    subgraph TB1["Frontera de confianza: usuarios externos"]
        PRO
    end

    subgraph TB2["Frontera de confianza: aplicación Phantom Zoa"]
        AUTH["P1: Autenticación y autorización"]
        PET["P2: Propietarios y mascotas"]
        CIT["P3: Citas y disponibilidad"]
        MED["P4: Expedientes médicos"]
        SER["P5: Servicios de cuidado"]
        PAG["P6: Gestión de pagos"]
        AUD["P7: Administración y auditoría"]
    end

    subgraph TB3["Frontera de confianza: almacenamiento"]
        D1[("D1: Usuarios y credenciales")]
        D2[("D2: Propietarios y mascotas")]
        D3[("D3: Citas")]
        D4[("D4: Historial médico y vacunas")]
        D5[("D5: Servicios")]
        D6[("D6: Pagos")]
        D7[("D7: Auditoría")]
        D8[("D8: Documentos")]
    end

    PRO -->|"Credenciales y solicitudes"| AUTH
    ADM -->|"Operaciones administrativas"| AUTH
    VET -->|"Consultas médicas"| AUTH
    ASI -->|"Servicios de cuidado"| AUTH
    REC -->|"Gestión de citas"| AUTH

    AUTH <--> D1
    AUTH -->|"Sesión y permisos validados"| PET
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

    CIT -->|"Notificaciones"| MAIL
    PAG -->|"Solicitud de pago"| PAY
    PAY -->|"Resultado de transacción"| PAG
```

### 6. Descripción de los flujos

#### Registro de propietarios y mascotas

El propietario proporciona sus datos y registra
una o varias mascotas. La aplicación valida
la información y la almacena en la base de datos.

#### Gestión de citas

El propietario consulta la disponibilidad,
selecciona un horario y registra una reserva.
El sistema verifica que el horario no esté ocupado.

#### Atención veterinaria

El veterinario consulta el expediente mediante
el identificador único de la mascota y registra
diagnósticos, tratamientos y vacunaciones.

#### Servicios de cuidado

El asistente consulta la información autorizada
y registra baños, peluquería y productos utilizados.

#### Documentación externa

El propietario adjunta tarjetas de vacunación
y otros documentos. El veterinario revisa
la documentación antes de registrar información
como verificada.

#### Administración

El administrador gestiona usuarios, permisos
y configuraciones. Las operaciones sensibles
se registran en el sistema de auditoría.

### 7. Fronteras de confianza

Se identifican tres fronteras principales:

1. Usuarios externos: dispositivos y navegadores
   desde los que se accede a la aplicación.
2. Aplicación: procesos que reciben, validan
   y ejecutan las solicitudes.
3. Almacenamiento: bases de datos y documentos
   que contienen información protegida.

Las comunicaciones entre estas fronteras
deberán contar con controles de autenticación,
autorización, validación y protección de datos.

### 8. Consideraciones de seguridad

- Validar todas las solicitudes recibidas.
- Verificar los permisos antes de consultar
  o modificar expedientes.
- Proteger las comunicaciones mediante HTTPS.
- Restringir el acceso a documentos.
- Registrar las operaciones sensibles.
- Evitar la exposición de información
  de otros propietarios.
- Proteger las conexiones con servicios externos.

### 9. Conclusión

El DFD permite visualizar los principales
componentes y flujos de información de
Phantom Zoa.

Este modelo servirá como base para identificar
amenazas mediante la metodología STRIDE.
```

Guarda el archivo con `Ctrl + S`.

<badge color="success">Resultado esperado</badge>

Tendremos identificados los usuarios, procesos, almacenes de datos y fronteras de confianza.

**Cuando termines, envíame una captura.** Después construiremos la matriz STRIDE con al menos 12 amenazas, su impacto y sus respectivas mitigaciones. Esa será una de las partes más importantes del primer check del profesor.
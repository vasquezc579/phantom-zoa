
### 4. Requisitos técnicos de seguridad

Phantom Zoa implementará los siguientes controles:

- Contraseñas protegidas mediante algoritmos seguros de hash.
- Autenticación y autorización según roles.
- Validación de datos ingresados por los usuarios.
- Protección contra inyección SQL.
- Protección contra ataques XSS y CSRF.
- Gestión segura de sesiones.
- Comunicaciones protegidas mediante HTTPS.
- Validación de documentos y archivos adjuntos.
- Variables sensibles fuera del código fuente.
- Registro de eventos importantes.
- Copias de seguridad protegidas.
- Análisis de dependencias vulnerables.
- Revisión y análisis estático del código.
- Pruebas automatizadas de seguridad.

### 5. Protección de datos personales

La aplicación contemplará:

- Informar sobre la recopilación y utilización de datos.
- Definir las finalidades del tratamiento.
- Obtener consentimiento cuando corresponda.
- Restringir el acceso a información personal.
- Permitir solicitudes de los titulares de datos.
- Establecer políticas de conservación y eliminación.
- Proteger información durante su almacenamiento y transmisión.
- Evaluar las condiciones de los proveedores externos.
- Revisar las transferencias internacionales de información.

### 6. Protección de expedientes veterinarios

Los expedientes de las mascotas tendrán acceso restringido.

Los documentos aportados por los propietarios
serán identificados como documentación externa.

Las modificaciones de historiales médicos deberán
conservar la identidad del usuario responsable,
la fecha y el tipo de operación.

La inactividad de una cuenta no implicará
la eliminación automática de los registros clínicos.

### 7. Protección de pagos

Durante el desarrollo se utilizarán
transacciones ficticias.

La aplicación no almacenará números completos
de tarjetas bancarias ni códigos de seguridad.

En una futura implementación real se utilizará
un proveedor especializado de pagos.

### 8. Seguridad durante el desarrollo

Se incorporarán controles durante todo
el ciclo de desarrollo:

- Análisis de amenazas STRIDE.
- Revisión de código.
- SonarQube Cloud.
- Gitleaks para detección de secretos.
- Trivy para análisis de dependencias e imágenes.
- Pruebas automatizadas con Pytest.
- Integración continua mediante GitHub Actions.
- Revisión de resultados antes del despliegue.

### 9. Gestión de incidentes

Se establecerá un procedimiento para:

1. Identificar incidentes.
2. Registrar y evaluar su impacto.
3. Contener el incidente.
4. Investigar su origen.
5. Recuperar los servicios.
6. Documentar las acciones correctivas.
7. Evaluar las obligaciones legales de notificación.

### 10. Limitaciones y cumplimiento

La implementación de controles técnicos
no equivale a una certificación ISO ni garantiza
por sí sola el cumplimiento legal.

Antes de utilizar la aplicación con información
real, deberán revisarse las obligaciones legales,
las políticas de privacidad, los contratos
con proveedores y los procedimientos operativos.

### 11. Conclusión

Phantom Zoa adoptará un enfoque de desarrollo
seguro y protección de datos personales.

Se utilizarán estándares reconocidos como
referencia para reducir riesgos, proteger
la información y fortalecer la confianza
de los usuarios.

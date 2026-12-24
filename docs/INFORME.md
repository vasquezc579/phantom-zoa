# Informe Final — Proyecto Integrador: PHANTOM ZOA

## 1. Resumen de la aplicación

**PHANTOM ZOA** es una aplicación web desarrollada con fines académicos para la gestión segura de citas, mascotas y expedientes veterinarios, utilizando únicamente datos ficticios. El sistema implementa autenticación con contraseña, control de acceso basado en roles (RBAC) y protección de datos sensibles a través de todo el ciclo de vida de desarrollo seguro (SDLC).

## 2. Decisiones de seguridad más importantes

- **Diseño y análisis de riesgos (Checks 1 y 2):** Identificación de activos críticos, Diagrama de Flujo de Datos (DFD) con fronteras de confianza, matriz STRIDE y análisis contra OWASP Top 10 con puntuación CVSS y CWE.
- **Desarrollo seguro (Check 3):** Contraseñas con hash seguro, sesiones protegidas (`HttpOnly`, `Secure`, `SameSite`), validación de entradas con consultas parametrizadas, control de acceso en el servidor y límite de intentos en `/auth/login`.
- **Análisis estático y dinámico (Checks 4 y DAST):** Integración con SonarQube Cloud (Quality Gate en verde: **85.52 %** de cobertura, 0 issues, 0 hotspots) y pruebas locales con OWASP ZAP en Docker (`PASS: 62 | FAIL-NEW: 0 | WARN-NEW: 6`).
- **Pipeline CI/CD y despliegue (Checks 5 y 6):** Pipeline automatizado con pytest, SonarCloud, Gitleaks, pip-audit, Docker, Trivy y Syft; contenedor sin usuario `root`, ruleset en `main`, aprobación por Pull Request y despliegue en Render bajo HTTPS (`https://phantom-zoa.onrender.com`).
- **Monitoreo y respuesta a incidentes (Check 7):** Endpoint `/health`, cabeceras de seguridad, registro de eventos sin datos sensibles, workflow `monitoreo.yml` y simulación de ataque de fuerza bruta (15 intentos registrados en los logs de Render, evidencia en `docs/evidencias/logs-incidente.png`, commit `88961c1`).

## 3. Riesgos que quedan abiertos y plan de atención

- **Manejo de error 500 en `/auth/login`:** Estandarizar la respuesta de error en formato JSON limpio (por ejemplo, `401 Credenciales inválidas`) y asegurar la inicialización persistente de la base de datos SQLite (`initialize_database()`) en Render.
- **Alertas informativas de OWASP ZAP (WARN-NEW: 6):** Revisar y endurecer cabeceras secundarias (como CSP más estricta) en futuras versiones.
- **Observabilidad y rate limiting:** Incorporar bloqueo temporal tras múltiples intentos fallidos y migrar los logs a un servicio centralizado con alertas automáticas.

## 4. Lecciones aprendidas del uso de IA

- La IA agiliza el diagnóstico de errores y la estructuración de documentación, pero **siempre debe verificarse** contra el código real (ejemplo: se verificó que la función en `app/database.py` es `initialize_database()` y no `init_db()`).
- Nunca se compartieron secretos, archivos `.env` ni datos personales en el chat.
- Todo el código generado o modificado pasó por las mismas revisiones de seguridad, pipeline y aprobación por Pull Request del equipo.

## 5. Tabla de integrantes y aporte de cada uno

| Integrante          | Aporte principal                                                                                                                                                                                                                                                                                          |
| :------------------ | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| santiago            | Despliegue y configuración en Render (HTTPS/TLS), gestión de logs e incidentes en vivo, pruebas DAST locales con OWASP ZAP en Docker, diagnóstico de `/auth/login`, documentación (`USO_DE_IA.md`, `03-controles.md`, `04-sast.md`, `06-nube.md`, `07-incidente.md`, `INFORME.md`) y cierre del PR final. |
| Carlos (`Carlitos`) | Ajuste de cobertura para SonarQube Cloud, revisión y aprobación de Pull Requests en `main`, verificación de CI/CD y Render, y apoyo en la prueba de fuerza bruta en vivo.                                                                                                                                 |
| Santiago            | Desarrollo y soporte técnico del backend/frontend, apoyo en pruebas y verificación de evidencias de seguridad en el repositorio.                                                                                                                                                                          |
| Kevin               | Revisión de documentación técnica, soporte en controles de seguridad y validación de entregables.                                                                                                                                                                                                         |

# Informe Final — Proyecto Integrador: PHANTOM ZOA

## 1. Resumen de la aplicación

**PHANTOM ZOA** es una aplicación web desarrollada con fines académicos para la gestión segura de citas, mascotas y expedientes veterinarios, utilizando únicamente datos ficticios. El sistema implementa autenticación con contraseña, control de acceso basado en roles (RBAC) y protección de datos sensibles a través de todo el ciclo de vida de desarrollo seguro (SDLC).

## 2. Decisiones de seguridad más importantes

- **Diseño y análisis de riesgos (Checks 1 y 2):** Identificación de activos críticos, Diagrama de Flujo de Datos (DFD) con fronteras de confianza, matriz STRIDE y análisis contra OWASP Top 10 con puntuación CVSS y CWE.
- **Desarrollo seguro (Check 3):** Contraseñas con hash seguro, sesiones protegidas (`HttpOnly`, `Secure`, `SameSite`), validación de entradas con consultas parametrizadas, control de acceso en el servidor y límite de intentos en `/auth/login`.
- **Análisis estático y dinámico (Checks 4 y DAST):** Integración con SonarQube Cloud y pruebas locales con OWASP ZAP en Docker (`PASS: 62 | FAIL-NEW: 0 | WARN-NEW: 6`), resolviendo el error `500` en `/auth/login` mediante la inicialización segura de la base de datos SQLite (`initialize_database()`).
- **Pipeline CI/CD y despliegue (Checks 5 y 6):** Pipeline automatizado con Gitleaks, escaneo de dependencias, Trivy, contenedor sin usuario `root`, ruleset en `main`, aprobación por Pull Request y despliegue de la imagen exacta aprobada en Render bajo HTTPS.
- **Monitoreo y respuesta a incidentes (Check 7):** Endpoint `/health`, cabeceras de seguridad, registro de eventos sin datos sensibles, workflow `monitoreo.yml` y simulación de ataque de fuerza bruta contenido por el límite de intentos.

## 3. Riesgos que quedan abiertos y plan de atención

- **Alertas informativas de OWASP ZAP (WARN-NEW: 6):** Revisar y endurecer cabeceras secundarias (como CSP más estricta) en futuras versiones.
- **Cobertura de pruebas automatizadas:** Incrementar gradualmente la cobertura de tests unitarios e integración para mantener el Quality Gate en verde con margen amplio.
- **Observabilidad:** Migrar los logs locales a un servicio centralizado de monitoreo con alertas automáticas por umbral de intentos fallidos.

## 4. Lecciones aprendidas del uso de IA

- La IA agiliza el diagnóstico de errores y la estructuración de documentación, pero **siempre debe verificarse** contra el código real (ejemplo: se verificó que la función en `app/database.py` es `initialize_database()` y no `init_db()`).
- Nunca se compartieron secretos, archivos `.env` ni datos personales en el chat.
- Todo el código generado o modificado pasó por las mismas revisiones de seguridad, pipeline y aprobación por Pull Request del equipo.

## 5. Tabla de integrantes y aporte de cada uno

| Integrante                 | Aporte principal                                                                                                                                                                                                                           |
| :------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `[Tu nombre]`              | Limpieza de repositorio, pruebas DAST locales con OWASP ZAP en Docker, diagnóstico de `/auth/login`, documentación (`USO_DE_IA.md`, `03-controles.md`, `04-sast.md`, `06-nube.md`, `07-incidente.md`, `INFORME.md`) y cierre del PR final. |
| `Carlitos`                 | Ajuste de cobertura para SonarQube Cloud, revisión y aprobación de Pull Requests en `main`, despliegue/verificación en CI/CD y Render.                                                                                                     |
| `[Integrante 3 si aplica]` | `[Describir aporte]`                                                                                                                                                                                                                       |
| `[Integrante 4 si aplica]` | `[Describir aporte]`                                                                                                                                                                                                                       |

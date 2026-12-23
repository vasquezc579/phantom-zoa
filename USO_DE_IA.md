# Uso de Agentes de Inteligencia Artificial — PHANTOM ZOA

## 1. Herramientas utilizadas

- **Gemini** (Google) — Apoyo en revisión de seguridad, diagnóstico de errores en Docker/FastAPI, interpretación de resultados de OWASP ZAP y redacción de documentación técnica.

## 2. Tareas en las que se utilizó IA

- Revisión y propuesta de controles de seguridad (cabeceras HTTP, manejo de errores, validación de entradas).
- Diagnóstico del error `500 Internal Server Error` en `POST /auth/login` (`sqlite3.OperationalError: no such table: users`) detectado mediante pruebas DAST con OWASP ZAP.
- Estructuración de la documentación obligatoria del proyecto (`03-controles.md`, `04-sast.md`, `06-nube.md`, `07-incidente.md` e `INFORME.md`).

## 3. Prompts representativos utilizados

1. _"Analiza este traceback de FastAPI en Docker (`sqlite3.OperationalError: no such table: users`) y dime cómo inicializar la base de datos SQLite de forma segura para evitar errores 500 en `/auth/login`."_
2. _"Interpreta las alertas de OWASP ZAP baseline scan (`Information Disclosure [10023]` y `Application Error Disclosure [90022]`) y verifica qué controles deben quedar activos."_
3. _"Guíame paso a paso para cumplir con todos los checks del Proyecto Integrador (CI/CD, SonarQube, Render, monitoreo y respuesta a incidentes) sin desactivar ningún control."_

## 4. Qué se verificó y corrigió de lo generado por la IA

- **Nombre real de la función de base de datos:** La IA sugirió inicialmente ejecutar `init_db()` en `app/database.py`, pero al inspeccionar el módulo real del equipo con `dir(db)` se verificó que la función se llama **`initialize_database()`**, por lo que se corrigió el comando antes de ejecutarlo.
- **No se expusieron secretos ni datos reales:** Nunca se pegaron tokens, claves, archivos `.env` ni datos personales en el chat.
- **Verificación de código y dependencias:** Todo el código y los cambios de configuración pasan por los controles de GitHub Actions, Gitleaks, SonarQube Cloud y aprobación por Pull Request de otro integrante del equipo.

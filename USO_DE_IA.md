# Declaración de Uso de Inteligencia Artificial — PHANTOM ZOA

De acuerdo con las reglas del curso **Aplicaciones Seguras**, el equipo declara el uso de agentes de inteligencia artificial durante el desarrollo del proyecto **Phantom Zoa** (sistema web de gestión veterinaria en Python/FastAPI).

---

## 1. Herramientas utilizadas

- **Gemini** (Google)
- **ChatGPT / Codex** (OpenAI)

---

## 2. Tareas en las que se usó IA

- Apoyo en la estructura inicial del proyecto y pantallas HTML/CSS en FastAPI.
- Redacción y organización de documentación de seguridad (`docs/`), modelo de amenazas STRIDE y análisis OWASP / CWE / CVSS.
- Revisión y explicación paso a paso de la configuración del pipeline CI/CD (GitHub Actions, Gitleaks, `pip-audit`, SonarQube Cloud).
- Soporte para la configuración de Git en equipo (ramas, _commits_ y _pull requests_).

---

## 3. Prompts representativos

1. > "Diseña la estructura de una aplicación web en Python con FastAPI y SQLite para una clínica veterinaria (Phantom Zoa), con inicio de sesión seguro, dos roles (propietario y veterinario/administrador) y uso exclusivo de datos ficticios."
2. > "Revisa el proyecto Phantom Zoa contra el OWASP Top 10 y propón una tabla de vulnerabilidades con su CWE, vector CVSS v3.1 completo, puntaje y prioridad de corrección."
3. > "Guíame paso a paso para clonar el repositorio en VS Code, crear una rama propia, agregar documentación en Markdown y subir los cambios mediante un Pull Request."

---

## 4. Qué tuvimos que verificar y corregir

- **Errores de sintaxis en el pipeline (`pipeline.yml`):** Se corrigió una dependencia que faltaba entre comillas para evitar errores de interpretación al copiar la configuración de SonarCloud.
- **Control de cambios y no sobrescritura:** Se verificó la existencia previa de `docs/02-analisis-de-vulnerabilidades.md` (con las secciones 1 a 9 y escenarios V01–V05) antes de modificarlo, evitando duplicar o borrar el trabajo de otro integrante.
- **Verificación de dependencias y seguridad:** Se confirmó que los paquetes de `requirements.txt` sean reales, oficiales y pasen la auditoría de `pip-audit`, Gitleaks y el análisis estático de SonarQube Cloud.
- **Cero datos sensibles:** No se compartieron tokens, claves de API, archivos `.env` ni datos personales reales con ningún agente de IA.

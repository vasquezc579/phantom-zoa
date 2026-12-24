# Informe final — Proyecto integrador: Phantom Zoa

**Universidad Tecnológica de Panamá**  
**Facultad de Ingeniería de Sistemas Computacionales**  
**Asignatura:** Aplicaciones Seguras  
**Profesor:** Juan Antonio Zamora Arosemena  
**Fecha:** 23 de diciembre de 2026  

**Integrantes:** Carlos Vásquez, Kevin Coronado y Santiago Cruz.

**Repositorio del proyecto:** [github.com/vasquezc579/phantom-zoa](https://github.com/vasquezc579/phantom-zoa)

## 1. Resumen de la aplicación

**Phantom Zoa** es una aplicación web desarrollada con fines académicos para la gestión de servicios veterinarios. Permite organizar usuarios, mascotas, citas y expedientes médicos veterinarios, utilizando datos ficticios. El sistema distingue tres roles: propietario, veterinario y administrador, con responsabilidades y permisos diferenciados.

El proyecto tiene como objetivo aplicar el ciclo de vida de desarrollo seguro (SDLC), incorporando la seguridad desde el diseño, durante la implementación, en la integración continua y en la preparación de la operación en la nube.

El backend se desarrolla con Python 3.12 y FastAPI, utiliza SQLite para la persistencia de datos y plantillas HTML/Jinja2 para la interfaz. GitHub permite gestionar el código y las revisiones; GitHub Actions automatiza los controles de seguridad.

### Funciones principales

| Rol | Responsabilidades |
| --- | --- |
| Propietario | Registrar y consultar sus mascotas, gestionar sus citas y acceder a la información autorizada. |
| Veterinario | Consultar y gestionar las citas asignadas y los expedientes médicos correspondientes. |
| Administrador | Administrar usuarios, veterinarios, roles y estados de las cuentas. |

## 2. Decisiones de seguridad más importantes

### 2.1. Seguridad desde el diseño (Checks 1 y 2)

Se identificaron los activos críticos del sistema: credenciales, cuentas, información de mascotas, expedientes médicos, citas y componentes de infraestructura. El diagrama de flujo de datos (DFD) y el modelo STRIDE permiten reconocer las fronteras de confianza y analizar amenazas de suplantación, manipulación de datos, repudio, divulgación de información, denegación de servicio y elevación de privilegios.

Además, se documentaron riesgos mediante OWASP Top 10 y se utilizaron CWE y CVSS como referencias para clasificar debilidades y priorizar su tratamiento. Se dio especial importancia a los accesos indebidos, la exposición de credenciales y la manipulación de información.

**Evidencias:**

- [Modelo de amenazas](https://github.com/vasquezc579/phantom-zoa/blob/main/docs/01-modelo-de-amenazas.md)
- [Análisis de vulnerabilidades](https://github.com/vasquezc579/phantom-zoa/blob/main/docs/02-analisis-de-vulnerabilidades.md)
- [Documentación del proyecto](https://github.com/vasquezc579/phantom-zoa/tree/main/docs)

### 2.2. Desarrollo seguro (Check 3)

Durante la implementación se incorporaron mecanismos de autenticación mediante contraseña y hash, validación de entradas, consultas SQL parametrizadas y control de acceso en el servidor mediante roles y comprobaciones de propiedad de los recursos.

Por ejemplo, el acceso a una mascota debe comprobar tanto su identificador como su propietario. Las funciones administrativas verifican el rol del usuario antes de permitir operaciones privilegiadas. Estas medidas buscan impedir que un usuario obtenga acceso a información ajena modificando un identificador o enviando directamente una solicitud a la API.

También se contemplaron la protección de sesión, la expiración de credenciales, la limitación de intentos de autenticación, la configuración segura de secretos y las cabeceras HTTP. Los controles de sesión y limitación de intentos deben contrastarse con su implementación y evidencia de ejecución.

**Evidencias:**

- [Controles de seguridad](https://github.com/vasquezc579/phantom-zoa/blob/main/docs/03-controles.md)
- [Código de la aplicación](https://github.com/vasquezc579/phantom-zoa/tree/main/app)
- [Pruebas automatizadas](https://github.com/vasquezc579/phantom-zoa/tree/main/tests)

### 2.3. Análisis estático, pruebas automatizadas y análisis dinámico (Check 4)

Se integró SonarQube Cloud para analizar el código, detectar problemas de seguridad, calidad y mantenibilidad, y evaluar los resultados mediante el Quality Gate. Las pruebas automatizadas se ejecutaron con pytest y pytest-cov, generando el archivo de cobertura que se utiliza en el análisis.

Los resultados registrados durante el desarrollo fueron los siguientes:

| Prueba o indicador | Resultado reportado |
| --- | --- |
| Quality Gate de SonarQube Cloud en main | Aprobado |
| Cobertura de SonarQube Cloud en main | 85.52 % |
| Pruebas automatizadas locales | 90 aprobadas |
| Cobertura global local con pytest-cov | 87 % |
| Escaneo dinámico local OWASP ZAP | PASS: 62; FAIL-NEW: 0; WARN-NEW: 6 |

Las cifras de cobertura local y de SonarQube corresponden a ejecuciones distintas. Una cobertura elevada no garantiza por sí sola que una aplicación esté libre de vulnerabilidades.

El análisis dinámico (DAST) se realizó mediante OWASP ZAP en Docker, según el registro de trabajo del equipo. Durante las pruebas se diagnosticó un error HTTP 500 en el inicio de sesión, relacionado con la inicialización de SQLite. La corrección documentada consistió en revisar el uso de la función `initialize_database()`. Las seis advertencias de ZAP requieren evaluación individual; no se consideran errores críticos solamente por su cantidad.

**Evidencias:**

- [Documentación SAST](https://github.com/vasquezc579/phantom-zoa/blob/main/docs/04-sast.md)
- [Ejecuciones de GitHub Actions](https://github.com/vasquezc579/phantom-zoa/actions)
- [Historial de cambios](https://github.com/vasquezc579/phantom-zoa/commits/main/)

### 2.4. Pipeline CI/CD seguro (Check 5)

Se integraron controles automatizados de seguridad en GitHub Actions con el propósito de detectar defectos y riesgos antes de que un cambio avance al despliegue.

| Control | Herramienta | Función |
| --- | --- | --- |
| Análisis estático y pruebas | SonarQube Cloud y pytest | Revisar código, generar cobertura y evaluar calidad. |
| Detección de secretos | Gitleaks | Identificar posibles credenciales y secretos expuestos en el repositorio. |
| Dependencias | pip-audit y Dependabot | Identificar vulnerabilidades conocidas y facilitar actualizaciones. |
| Construcción y análisis de imagen | Docker y Trivy | Empaquetar la aplicación y detectar vulnerabilidades en el contenedor. |
| Inventario de componentes | Syft / CycloneDX | Generar un SBOM que permita identificar los componentes incluidos en la imagen. |
| Publicación de imagen | GitHub Container Registry (GHCR) | Conservar la imagen versionada para su posterior utilización. |
| Revisión de cambios | Pull Requests | Permitir la revisión y aprobación por otro integrante antes de integrar cambios a main. |

El flujo de trabajo sigue la secuencia: rama de trabajo → commit → Pull Request → análisis y pruebas → revisión por otro integrante → integración en main → construcción y publicación del artefacto aprobado.

En el último seguimiento del pipeline integrado se reportaron cinco jobs completados correctamente, incluyendo la publicación en GHCR. La etiqueta o digest de la imagen, su ejecución y el vínculo exacto del despliegue deben comprobarse en los artefactos y registros de GitHub Actions.

Para reducir riesgos de la cadena de suministro, se utilizaron acciones fijadas por SHA en varios pasos, permisos limitados y un contenedor diseñado para ejecutarse sin privilegios de root. Trivy se configuró para examinar vulnerabilidades de gravedad alta y crítica con corrección disponible, y generar un reporte SARIF. Syft genera el inventario en formato CycloneDX.

**Evidencias:**

- [Pull Requests del proyecto](https://github.com/vasquezc579/phantom-zoa/pulls?q=is%3Apr)
- [Pull Request #25: corrección del dashboard veterinario e integración de cobertura](https://github.com/vasquezc579/phantom-zoa/pull/25)
- [Pipeline y ejecuciones](https://github.com/vasquezc579/phantom-zoa/actions)
- [Archivos de automatización](https://github.com/vasquezc579/phantom-zoa/tree/main/.github/workflows)
- [Repositorio y sección Packages](https://github.com/vasquezc579/phantom-zoa)

### 2.5. Despliegue seguro en la nube (Check 6)

Se contempló Render como plataforma de despliegue, utilizando contenedores y HTTPS. Se documentó la responsabilidad compartida: el proveedor administra la infraestructura de la plataforma y el equipo es responsable de la seguridad del código, las dependencias, las identidades, los datos y los secretos de la aplicación.

Para el cierre de la evidencia, corresponde comprobar que la URL pública permanezca operativa y que la imagen desplegada coincida con el artefacto aprobado en el pipeline. No se incluye una URL de servicio ni un digest que no hayan sido confirmados.

**Evidencias:**

- [Documentación de nube y responsabilidad compartida](https://github.com/vasquezc579/phantom-zoa/blob/main/docs/06-nube.md)
- [Documentación de despliegue en Render](https://github.com/vasquezc579/phantom-zoa/blob/main/docs/despliegue-render.md)

### 2.6. Monitoreo y respuesta a incidentes (Check 7)

Se incorporó el endpoint `/health` y se ejecutaron pruebas de cabeceras de seguridad, entre ellas `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy` y `Cache-Control`.

Se documentó el escenario de intentos repetidos de autenticación y su respuesta esperada: detectar el comportamiento anómalo, limitar los intentos, registrar los eventos sin exponer credenciales y revisar los registros para determinar su alcance. Para certificar que la simulación fue contenida y que las alertas funcionan, deben conservarse la ejecución del monitoreo y los registros correspondientes.

**Evidencia:** [Documentación del incidente](https://github.com/vasquezc579/phantom-zoa/blob/main/docs/07-incidente.md).

## 3. Riesgos que permanecen abiertos y plan de atención

| Riesgo o aspecto por mejorar | Plan de atención |
| --- | --- |
| Advertencias de OWASP ZAP | Revisar las seis advertencias, justificar los falsos positivos y fortalecer las cabeceras aplicables, incluida CSP, sin afectar la funcionalidad. |
| Cobertura reducida en registros médicos | Incorporar pruebas positivas y negativas de autorización, validación y operaciones sobre expedientes. La cobertura local de este módulo fue de 28 %. |
| Intentos repetidos de autenticación | Validar el límite de intentos con una prueba controlada, registrar los eventos y comprobar su contención. |
| Configuración y despliegue | Comprobar la URL pública, las variables de entorno y la correspondencia entre el digest aprobado en GHCR y la imagen ejecutada en Render. |
| Monitoreo y observabilidad | Centralizar los registros de seguridad, verificar las alertas y definir procedimientos de respuesta y recuperación. |
| Cadena de suministro y revisión | Mantener dependencias actualizadas, completar la fijación de acciones por SHA, verificar los checks obligatorios de main y conservar el SBOM. |

El hecho de que las pruebas y el Quality Gate estén aprobados no elimina la necesidad de revisión continua. La actualización de dependencias, el análisis periódico y las pruebas de autorización ayudan a reducir el riesgo residual.

## 4. Lecciones aprendidas del uso de inteligencia artificial

La inteligencia artificial se utilizó como apoyo para la estructuración de documentación, el diagnóstico de errores, la programación, la creación de pruebas y la configuración de herramientas de seguridad.

- Las sugerencias de IA deben verificarse contra el código real. Un ejemplo fue comprobar que la función de inicialización de la base de datos se denomina `initialize_database()` y no `init_db()`.
- El equipo debe comprender y revisar el código generado; la IA no sustituye la responsabilidad de los desarrolladores.
- Los cambios asistidos por IA se someten a los mismos controles de seguridad, pruebas y revisión de Pull Requests que el resto del código.
- Los secretos, archivos `.env`, contraseñas y datos personales no deben compartirse con herramientas de IA. Se deben utilizar datos ficticios o valores de ejemplo.
- Las dependencias sugeridas deben comprobarse antes de incorporarlas al proyecto.

**Evidencia:** [Declaración de uso de inteligencia artificial](https://github.com/vasquezc579/phantom-zoa/blob/main/USO_DE_IA.md).

## 5. Integrantes y distribución de aportes

| Integrante | Aporte principal |
| --- | --- |
| Carlos Vásquez | Desarrollo e integración de la aplicación (backend, interfaz, autenticación y módulos funcionales); apoyo a las pruebas automatizadas, cobertura de SonarQube y revisión e integración de cambios. |
| Kevin Coronado | Área de responsabilidad asignada: seguridad de aplicaciones y DevSecOps, análisis de vulnerabilidades, revisión de controles y apoyo en la documentación y defensa. |
| Santiago Cruz | Área de responsabilidad asignada: contenedores, GHCR, despliegue en Render, monitoreo y documentación operativa. |

La distribución recoge las áreas de responsabilidad del equipo. Los aportes individuales y las revisiones pueden contrastarse con el historial de commits y Pull Requests del repositorio.

## 6. Conclusiones

Phantom Zoa permitió integrar los conocimientos adquiridos en la asignatura Aplicaciones Seguras mediante un proyecto propio, desde la documentación de amenazas hasta el desarrollo y la automatización de controles de seguridad.

El equipo fortaleció la seguridad de la aplicación a través de mecanismos de autenticación, validación y autorización, análisis estático, pruebas automatizadas, detección de secretos, auditoría de dependencias, análisis de contenedores e inventario de componentes. Los resultados reportados de 90 pruebas aprobadas, 87 % de cobertura local y Quality Gate aprobado con 85.52 % de cobertura en SonarQube muestran avances verificables en la calidad del software.

Como parte de la mejora continua, se mantienen identificadas las actividades pendientes de validación operativa, el análisis de las advertencias de DAST y la ampliación de la cobertura de los módulos sensibles.

La principal lección del proyecto es que la seguridad no debe considerarse una actividad aislada al final del desarrollo, sino un proceso continuo en el que intervienen el diseño, la implementación, la revisión, la automatización y la operación.

## 7. Enlaces de entrega y evidencias

| Recurso | Enlace |
| --- | --- |
| Repositorio principal | [Phantom Zoa](https://github.com/vasquezc579/phantom-zoa) |
| Informe final | [docs/INFORME.md](https://github.com/vasquezc579/phantom-zoa/blob/main/docs/INFORME.md) |
| Historial de commits | [Commits en main](https://github.com/vasquezc579/phantom-zoa/commits/main/) |
| Solicitudes de cambio y revisiones | [Pull Requests](https://github.com/vasquezc579/phantom-zoa/pulls?q=is%3Apr) |
| Ejecuciones del pipeline | [GitHub Actions](https://github.com/vasquezc579/phantom-zoa/actions) |
| Documentación y evidencias | [Carpeta docs](https://github.com/vasquezc579/phantom-zoa/tree/main/docs) |
| Código fuente | [Carpeta app](https://github.com/vasquezc579/phantom-zoa/tree/main/app) |
| Pruebas automatizadas | [Carpeta tests](https://github.com/vasquezc579/phantom-zoa/tree/main/tests) |


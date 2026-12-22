
# PHANTOM ZOA
# CHECK 2 - ANÁLISIS DE VULNERABILIDADES

## 1. Objetivo

Identificar y analizar las posibles vulnerabilidades
de seguridad que podrían afectar a Phantom Zoa.

Se utilizarán como referencia OWASP Top 10,
Common Weakness Enumeration (CWE) y Common
Vulnerability Scoring System (CVSS).

El objetivo es reconocer los riesgos, evaluar
su impacto y establecer medidas correctivas
durante el desarrollo de la aplicación.

## 2. Alcance del análisis

Se analizarán los siguientes componentes:

- Autenticación de usuarios.
- Control de acceso y permisos.
- Consultas a la base de datos.
- Formularios y entradas de información.
- Documentos adjuntos.
- Protección de información confidencial.
- Gestión de sesiones.

El análisis se realizará sobre el código
propio de Phantom Zoa y en un entorno
controlado con información ficticia.

## 3. Referencias de seguridad

### 3.1 OWASP Top 10

Se utilizará OWASP Top 10:2021 como referencia
para clasificar los principales riesgos:

- A01: Broken Access Control.
- A02: Cryptographic Failures.
- A03: Injection.
- A04: Insecure Design.
- A05: Security Misconfiguration.
- A06: Vulnerable and Outdated Components.
- A07: Identification and Authentication Failures.
- A08: Software and Data Integrity Failures.
- A09: Security Logging and Monitoring Failures.
- A10: Server-Side Request Forgery (SSRF).

### 3.2 CWE

CWE permite identificar debilidades específicas
en el diseño y desarrollo del software.

Se utilizarán identificadores CWE para relacionar
cada escenario de vulnerabilidad con una debilidad
técnica conocida.

### 3.3 CVSS

CVSS permite estimar la gravedad de una
vulnerabilidad considerando diferentes factores.

Se utilizará CVSS versión 3.1 como referencia
inicial, documentando la puntuación y el vector
de cada escenario.

La puntuación definitiva dependerá de las
condiciones reales de explotación verificadas.

## 4. Identificación de vulnerabilidades potenciales

### V01 - Control de acceso insuficiente

**Clasificación OWASP:**
A01 - Broken Access Control.

**CWE:**
CWE-639 - Authorization Bypass Through User-Controlled Key.

**Descripción:**

Un propietario podría modificar el identificador
de una mascota en una solicitud para intentar
consultar información perteneciente a otro usuario.

**Impacto:**

- Exposición de información personal.
- Acceso indebido a historiales médicos.
- Consulta de documentos privados.
- Violación de la confidencialidad.

**Medidas de mitigación:**

- Implementar autorización en el servidor.
- Verificar la propiedad de cada mascota.
- Aplicar controles RBAC.
- Validar permisos en cada operación.
- Realizar pruebas contra IDOR/BOLA.

**CVSS 3.1 preliminar:**

8.1 - Alto.

Vector:
CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N

**Estado:** Pendiente de verificación.

### V02 - Inyección SQL

**Clasificación OWASP:**
A03 - Injection.

**CWE:**
CWE-89 - Improper Neutralization of Special
Elements used in an SQL Command.

**Descripción:**

Una entrada no validada podría modificar
la estructura de una consulta SQL y permitir
operaciones no autorizadas sobre la base de datos.

**Impacto:**

- Acceso indebido a información.
- Modificación de registros.
- Eliminación de información.
- Compromiso de la base de datos.

**Medidas de mitigación:**

- Utilizar consultas parametrizadas.
- Evitar concatenar entradas en consultas SQL.
- Validar los datos recibidos.
- Aplicar permisos mínimos a la base de datos.
- Ejecutar pruebas controladas de SQL Injection.

**CVSS 3.1 preliminar:**

9.8 - Crítico.

Vector:
CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H

**Estado:** Pendiente de verificación.

### V03 - Cross-Site Scripting (XSS)

**Clasificación OWASP:**
A03 - Injection.

**CWE:**
CWE-79 - Improper Neutralization of Input
During Web Page Generation.

**Descripción:**

Un atacante podría introducir contenido
malicioso en campos de texto que posteriormente
se muestran en la interfaz sin el tratamiento
adecuado.

**Impacto:**

- Ejecución de scripts en el navegador.
- Manipulación de contenido.
- Posible exposición de información de sesión.
- Afectación a otros usuarios.

**Medidas de mitigación:**

- Escapar contenido mostrado en HTML.
- Validar entradas.
- Evitar insertar contenido mediante mecanismos
  inseguros de JavaScript.
- Implementar Content Security Policy.
- Realizar pruebas de entradas maliciosas.

**CVSS 3.1 preliminar:**

6.1 - Medio.

Vector:
CVSS:3.1/AV:N/AC:L/PR:L/UI:R/S:C/C:L/I:L/A:N

**Estado:** Pendiente de verificación.

### V04 - Carga insegura de archivos

**Clasificación OWASP:**
A04 - Insecure Design.

**CWE:**
CWE-434 - Unrestricted Upload of File with
Dangerous Type.

**Descripción:**

La aplicación podría permitir que un usuario
adjunte archivos no autorizados o potencialmente
peligrosos al registrar documentos de vacunación
o información de sus mascotas.

**Impacto:**

- Almacenamiento de archivos maliciosos.
- Exposición de documentos.
- Posible compromiso del servidor si los archivos
  se procesan de forma insegura.

**Medidas de mitigación:**

- Permitir únicamente formatos autorizados.
- Validar extensión y contenido del archivo.
- Establecer límites de tamaño.
- Generar nombres internos.
- Almacenar archivos fuera de directorios públicos.
- Restringir las descargas según permisos.

**CVSS 3.1 preliminar:**

8.8 - Alto.

Vector:
CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H

**Estado:** Pendiente de verificación.

### V05 - Exposición de información sensible

**Clasificación OWASP:**
A02 - Cryptographic Failures.

**CWE:**
CWE-532 - Insertion of Sensitive Information
into Log File.

**Descripción:**

La aplicación podría registrar información
confidencial en archivos de registro, mensajes
de error o mecanismos de depuración.

Esto podría exponer datos de propietarios,
credenciales o información de acceso.

**Impacto:**

- Exposición de información personal.
- Divulgación de credenciales.
- Compromiso de sesiones.
- Acceso indebido a información protegida.

**Medidas de mitigación:**

- Evitar registrar contraseñas y tokens.
- No mostrar errores internos al usuario.
- Restringir el acceso a los registros.
- Utilizar variables de entorno para secretos.
- Implementar Gitleaks.
- Proteger la información almacenada.

**CVSS 3.1:**

Pendiente de evaluación según el escenario
real y las condiciones de acceso a los registros.

**Estado:** Pendiente de verificación.

## 5. Resumen de vulnerabilidades

| ID | Vulnerabilidad | CWE | OWASP |
|---|---|---|---|
| V01 | Control de acceso insuficiente | CWE-639 | A01 |
| V02 | Inyección SQL | CWE-89 | A03 |
| V03 | Cross-Site Scripting | CWE-79 | A03 |
| V04 | Carga insegura de archivos | CWE-434 | A04 |
| V05 | Exposición de información en registros | CWE-532 | A02 |

Las puntuaciones CVSS indicadas son estimaciones
de escenarios hipotéticos y no representan
vulnerabilidades confirmadas de la aplicación.

## 6. Priorización inicial

Se dará prioridad a las siguientes áreas:

1. Control de acceso a expedientes médicos.
2. Protección de consultas a la base de datos.
3. Validación y tratamiento de entradas.
4. Seguridad de documentos adjuntos.
5. Protección de información confidencial.

La prioridad definitiva se establecerá después
de verificar los escenarios en el código.

## 7. Plan de validación

Las vulnerabilidades serán evaluadas mediante:

- Revisión manual del código.
- Pruebas automatizadas con Pytest.
- Pruebas de autorización entre usuarios.
- Pruebas controladas de SQL Injection.
- Pruebas de validación de archivos.
- Revisión de registros y mensajes de error.
- Análisis estático mediante SonarQube.

Las pruebas se ejecutarán exclusivamente
sobre Phantom Zoa y sus entornos autorizados.

## 8. Registro de resultados

| ID | Resultado | Evidencia | Estado |
|---|---|---|---|
| V01 | Pendiente | Por registrar | Pendiente |
| V02 | Pendiente | Por registrar | Pendiente |
| V03 | Pendiente | Por registrar | Pendiente |
| V04 | Pendiente | Por registrar | Pendiente |
| V05 | Pendiente | Por registrar | Pendiente |

Los resultados se actualizarán cuando
se ejecuten las pruebas correspondientes.

## 9. Conclusión

El análisis permitió identificar cinco escenarios
de vulnerabilidades relevantes para Phantom Zoa.

La clasificación OWASP, CWE y CVSS servirá
como referencia para priorizar las medidas
de seguridad durante el desarrollo.

La existencia y gravedad real de cada
vulnerabilidad deberán comprobarse mediante
pruebas técnicas y revisión del código.

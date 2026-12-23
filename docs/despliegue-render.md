# Despliegue de Phantom Zoa en Render

## 1. Objetivo

Documentar el proceso de preparación, configuración y despliegue
de Phantom Zoa en la plataforma Render, utilizando Docker
y GitHub como herramientas de implementación.

## 2. Descripción del sistema

Phantom Zoa es una aplicación web de gestión veterinaria
desarrollada con FastAPI y Python.

El sistema permite:

- Registro y autenticación de usuarios.
- Gestión de propietarios.
- Registro y administración de mascotas.
- Gestión de citas veterinarias.
- Administración de historiales médicos.
- Gestión de usuarios y veterinarios.

## 3. Tecnologías utilizadas

| Tecnología  | Función                     |
| ----------- | --------------------------- |
| Python 3.12 | Lenguaje de programación    |
| FastAPI     | Framework backend           |
| Uvicorn     | Servidor ASGI               |
| SQLite      | Base de datos de desarrollo |
| Docker      | Contenedorización           |
| Render      | Plataforma de despliegue    |
| GitHub      | Control de versiones        |

## 4. Archivos de configuración

| Archivo          | Función                            |
| ---------------- | ---------------------------------- |
| Dockerfile       | Construcción de la imagen          |
| render.yaml      | Configuración del servicio Render  |
| .dockerignore    | Exclusión de archivos innecesarios |
| requirements.txt | Dependencias de Python             |

## 5. Configuración de Docker

Se utilizará Docker para construir una imagen
que contenga la aplicación y sus dependencias.

El contenedor ejecutará FastAPI mediante Uvicorn,
escuchando en el puerto proporcionado por Render.

## 6. Configuración de Render

El servicio se configurará mediante el archivo render.yaml.

Se establecerá el endpoint /health como comprobación
de disponibilidad de la aplicación.

## 7. Variables de entorno

Las variables sensibles se configurarán directamente
en el entorno de Render.

La clave SECRET_KEY no debe publicarse en GitHub
ni almacenarse directamente en el código fuente.

## 8. Persistencia de la base de datos

Actualmente Phantom Zoa utiliza SQLite.

Antes de utilizar el sistema en producción se deberá
garantizar la persistencia de los datos mediante
un disco persistente compatible con Render
o migrar a PostgreSQL.

Se comprobará que la información permanezca disponible
después de reinicios y nuevos despliegues.

## 9. Seguridad del despliegue

Se contemplan las siguientes medidas:

- Protección de variables de entorno.
- Exclusión de bases de datos locales.
- Uso de conexiones HTTPS.
- Actualización de dependencias.
- Validación de los encabezados HTTP de seguridad.
- Revisión de vulnerabilidades mediante las herramientas
  DevSecOps del proyecto.

## 10. Verificación del servicio

Se utilizará el endpoint:

GET /health

Respuesta esperada:

{
"status": "healthy",
"application": "Phantom Zoa",
"version": "1.0.0"
}

## 11. Evidencias del despliegue

Se incorporarán evidencias de:

- Construcción de la imagen Docker.
- Configuración del servicio en Render.
- Ejecución del despliegue.
- Respuesta del endpoint /health.
- Comprobación de persistencia de datos.
- Disponibilidad de la aplicación web.

## 12. Estado del proyecto

Estado actual: Preparación del despliegue.

Pendiente:

- Validación del Dockerfile.
- Configuración del servicio en Render.
- Resolución de la persistencia de datos.
- Pruebas funcionales en el entorno publicado.
- Documentación de evidencias.

El despliegue se considerará completado cuando
la aplicación esté disponible y se hayan validado
su funcionamiento y persistencia de información


# PHANTOM ZOA
## Proyecto Semestral - Aplicaciones Seguras

**Nombre del sistema:** Phantom Zoa  
**Tipo:** Aplicación web veterinaria  
**Idioma:** Español

---

## 1. Descripción del proyecto

Phantom Zoa es una aplicación web diseñada para
la administración integral de una clínica veterinaria.

La plataforma permitirá gestionar propietarios,
mascotas, citas, vacunaciones, consultas médicas
y servicios de cuidado animal.

Cada propietario podrá registrar varias mascotas
desde una sola cuenta, manteniendo un expediente
individual para cada animal.

El sistema permitirá centralizar la información
médica y facilitar el seguimiento de la salud
y el bienestar de las mascotas.

## 2. Objetivo general

Desarrollar una aplicación web veterinaria segura
que permita administrar los servicios de una clínica,
gestionar expedientes de mascotas y facilitar la
comunicación entre propietarios y personal veterinario.

## 3. Objetivos específicos

- Registrar propietarios y múltiples mascotas.
- Asignar un identificador único a cada mascota.
- Gestionar citas y disponibilidad de horarios.
- Mantener historiales de vacunación y salud.
- Registrar documentos de vacunación externos.
- Administrar consultas y tratamientos veterinarios.
- Gestionar servicios de baño y peluquería.
- Implementar controles de acceso por roles.
- Mantener registros de operaciones y modificaciones.
- Proteger la información personal y médica.

## 4. Roles del sistema

1. Administrador.
2. Veterinario.
3. Asistente veterinario.
4. Recepcionista.
5. Propietario de mascota.

## 5. Módulos principales

- Autenticación y gestión de usuarios.
- Gestión de propietarios.
- Registro y administración de mascotas.
- Expediente individual de cada mascota.
- Historial de vacunación.
- Historial de salud y tratamientos.
- Gestión de citas.
- Calendario de disponibilidad.
- Check-in de citas.
- Consultas veterinarias.
- Servicios de baño y peluquería.
- Registro de productos y medicamentos utilizados.
- Gestión de pagos.
- Notificaciones y recordatorios.
- Administración y auditoría.

## 6. Gestión de historiales externos

Los propietarios podrán adjuntar documentación
de vacunación y tratamientos realizados en otras
clínicas veterinarias.

El personal autorizado podrá revisar y registrar
esta información para mantener actualizado
el expediente de cada mascota.

Los registros externos deberán identificarse
como documentación aportada por el propietario
y no como procedimientos realizados por Phantom Zoa.

## 7. Seguridad

La aplicación incorporará:

- Autenticación de usuarios.
- Autorización según roles y permisos.
- Protección de contraseñas.
- Validación de datos.
- Protección de sesiones.
- Control de acceso a expedientes.
- Registro de actividades importantes.
- Protección frente a vulnerabilidades web.
- Pruebas automatizadas de seguridad.

## 8. Tecnologías previstas

- Backend: Python y FastAPI.
- Frontend: HTML, CSS y JavaScript.
- Base de datos: SQLite para desarrollo inicial.
- Control de versiones: Git y GitHub.
- Análisis estático: SonarQube Cloud.
- Integración continua: GitHub Actions.
- Contenedores: Docker.
- Análisis de dependencias e imágenes: Trivy.
- Despliegue: Render.

## 9. Alcance

Se desarrollará una aplicación web funcional
que permita demostrar los principales procesos
de una clínica veterinaria.

Se utilizarán datos ficticios durante el desarrollo
y las pruebas.

La aplicación incorporará medidas de seguridad
desde las primeras etapas de implementación.

## 10. Consideraciones de administración

El administrador podrá gestionar usuarios,
permisos, configuraciones y operaciones generales.

Se contemplará un mecanismo de revisión de
inactividad de las cuentas de propietarios,
sin eliminar automáticamente los historiales
médicos ni los registros clínicos asociados.

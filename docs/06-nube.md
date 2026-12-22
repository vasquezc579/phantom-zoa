# Despliegue Seguro en la Nube y Responsabilidad Compartida — PHANTOM ZOA

## 1. Plataforma y configuración segura

- **Proveedor en la nube:** Render (servicio web desplegado desde la imagen aprobada en GHCR).
- **Cifrado en tránsito:** Solo HTTPS habilitado (redirección automática de HTTP a HTTPS gestionada por Render).
- **Modo depuración:** `debug` apagado en producción.
- **Gestión de secretos:** Credenciales, llaves de sesión y configuraciones sensibles almacenadas únicamente como **variables de entorno en Render** (nunca en el repositorio).

---

## 2. Matriz de Responsabilidad Compartida (Render vs. Equipo)

| Componente / Área                             | Responsable Principal | Qué asegura Render                                                                     | Qué asegura el equipo (Phantom Zoa)                                                                                                       |
| :-------------------------------------------- | :-------------------: | :------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------- |
| **Infraestructura física y centros de datos** |      **Render**       | Seguridad física, energía, climatización y hardware del servidor.                      | No aplica (gestionado por el proveedor).                                                                                                  |
| **Red y protección perimetral**               |    **Compartida**     | Red del proveedor, aislamiento de servicios y mitigación básica a nivel de plataforma. | Configurar correctamente los endpoints expuestos y el _rate limiting_ en la aplicación.                                                   |
| **Sistema operativo del host**                |      **Render**       | Parches, mantenimiento y seguridad del SO subyacente que ejecuta los contenedores.     | Elegir y mantener una imagen base de contenedor (`Dockerfile`) mínima, actualizada y escaneada con Trivy.                                 |
| **TLS / HTTPS**                               |    **Compartida**     | Provisión, renovación automática de certificados TLS y terminación HTTPS.              | Forzar el uso de cookies `Secure`, `HttpOnly` y `SameSite=Lax` y cabeceras HSTS.                                                          |
| **Imagen de contenedor (Docker)**             |      **Equipo**       | Ejecución aislada del contenedor aprobado.                                             | Crear el `Dockerfile` sin usuario _root_, fijar versiones, escanear con Trivy y generar SBOM antes de publicar en GHCR.                   |
| **Código de la aplicación**                   |      **Equipo**       | No aplica.                                                                             | Desarrollo seguro en Python/FastAPI, validación de entradas, ORM/consultas parametrizadas, SAST en SonarQube Cloud y revisión de PRs.     |
| **Datos y base de datos**                     |      **Equipo**       | Almacenamiento de la infraestructura donde corre el servicio.                          | Uso exclusivo de datos ficticios, hash seguro de contraseñas (`Argon2id` o `bcrypt`) y control de acceso por rol/objeto (anti-IDOR).      |
| **Identidades y accesos**                     |      **Equipo**       | Control de acceso a la plataforma de Render mediante la cuenta del propietario.        | Gestión de roles y permisos dentro de la app (propietario vs. veterinario/admin), autenticación fuerte y cierre de sesión real.           |
| **Secretos y variables de entorno**           |    **Compartida**     | Almacenamiento cifrado en reposo de las variables de entorno configuradas en el panel. | No subir secretos al código/GitHub (verificado con Gitleaks), rotar llaves si ocurre una fuga y configurar valores fuertes en producción. |

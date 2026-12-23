# Despliegue Seguro en la Nube — PHANTOM ZOA

## 1. Datos del despliegue en Render

- **Proveedor:** Render (plan gratuito)
- **URL pública:** https://phantom-zoa.onrender.com
- **Enlace al pipeline que desplegó la imagen:** https://github.com/vasquezc579/phantom-zoa/actions/runs/51456772610
- **Panel de Render:** https://dashboard.render.com/web/srv-dcm5dbijnfac73cg1ddg

¡Y listo! Con eso terminas `docs/06-nube.md`. Avísame cuando lo guardes para pasar al siguiente paso (arreglar el PR #28 de Carlos).

- **Configuración de seguridad:**
  - Tráfico servido únicamente por **HTTPS** (TLS gestionado por Render).
  - Modo **debug desactivado** en producción.
  - Secretos configurados exclusivamente como **variables de entorno** en Render (nunca en el repositorio).

## 2. Matriz de Responsabilidad Compartida

| Capa / Componente                | Responsabilidad de Render                                                  | Responsabilidad del Equipo                                                                                   |
| :------------------------------- | :------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------- |
| **Infraestructura física y red** | Centros de datos, servidores físicos, red base y mitigación básica de red. | Configurar solo puertos/rutas necesarias de la aplicación.                                                   |
| **Sistema operativo base**       | Gestión del host y entorno donde corre el contenedor.                      | Mantener actualizada la imagen base del `Dockerfile` y ejecutar sin usuario `root`.                          |
| **TLS / HTTPS**                  | Provisión y renovación automática de certificados SSL/TLS.                 | Verificar que la app opere solo sobre HTTPS y usar cookies con atributo `Secure`.                            |
| **Imagen de contenedor**         | Almacenamiento/ejecución de la imagen aprobada.                            | Construir, escanear con Trivy y desplegar exactamente la imagen aprobada en GHCR.                            |
| **Código de la aplicación**      | No aplica.                                                                 | Seguridad del código, controles OWASP, SAST (SonarQube) y pruebas.                                           |
| **Datos de la aplicación**       | Disponibilidad básica del almacenamiento del servicio.                     | Usar solo datos ficticios, proteger consultas SQL y aplicar control de acceso (RBAC/IDOR).                   |
| **Identidades y acceso**         | Seguridad de la plataforma de cuentas de Render.                           | Gestión de roles/usuarios en la app, contraseñas con hash seguro y protección de la cuenta de GitHub/Render. |
| **Secretos y variables**         | Almacenamiento cifrado de las variables de entorno en el panel.            | No subir secretos a Git, rotarlos si se exponen y validarlos con Gitleaks.                                   |

```

```

# Informe de Incidente y Monitoreo — PHANTOM ZOA

## 1. Controles de monitoreo configurados

- **Endpoint de salud:** `/health` operativo para verificación continua.
- **Cabeceras de seguridad HTTP:** Configuradas en las respuestas de la aplicación.
- **Registro de eventos de seguridad (logs):** Sin exponer contraseñas, tokens ni datos personales.
- **Workflow de monitoreo:** `.github/workflows/monitoreo.yml` con alertas por correo.
  - **Enlace a ejecución en verde:** `[Pegar URL de la ejecución del workflow Monitoreo]`

## 2. Simulación de incidente (ataque de fuerza bruta)

- **Escenario simulado:** Múltiples intentos fallidos consecutivos de inicio de sesión contra `POST /auth/login` en la propia aplicación del equipo.
- **Objetivo:** Verificar que los eventos queden registrados en los logs y que el límite de intentos (_rate limiting_) detenga el ataque.

## 3. Línea de tiempo

- **`[HH:MM]`** — Inicio de la simulación de intentos fallidos contra `/auth/login`.
- **`[HH:MM]`** — El sistema registra los intentos fallidos en los logs de seguridad sin datos sensibles.
- **`[HH:MM]`** — El control de límite de intentos bloquea las solicitudes adicionales.
- **`[HH:MM]`** — Verificación de que el servicio sigue disponible (`/health` responde OK).

## 4. Detección, contención y evidencia

- **Cómo se detectó:** Revisión de los logs de la aplicación tras la ráfaga de respuestas de error de autenticación (`401` / bloqueo por límite de intentos).
- **Cómo se contuvo:** El mecanismo de _rate limiting_ bloqueó automáticamente los intentos repetidos sin afectar el resto de la aplicación.
- **Evidencia en logs:** `docs/evidencias/logs-incidente.png` _(pendiente de subir captura real)_.

## 5. Mejoras propuestas

- Integrar alertas automáticas con umbral de intentos fallidos por IP/usuario.
- Centralizar los logs en un servicio de observabilidad externo con retención histórica.
- Incorporar bloqueo temporal progresivo (_exponential backoff_) tras múltiples bloqueos seguidos.

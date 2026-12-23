# Análisis Estático de Seguridad (SAST) — PHANTOM ZOA

## 1. Proyecto en SonarQube Cloud

- **Enlace al proyecto:** `[Pegar URL pública de SonarQube Cloud]`
- **Estado del Quality Gate:** `[Verde / En ajuste de cobertura]`

## 2. Revisión de Security Hotspots (Triage)

| Hotspot       | Archivo        | Estado            | Justificación         |
| :------------ | :------------- | :---------------- | :-------------------- |
| `[Hotspot 1]` | `[archivo.py]` | Revisado / Seguro | `[Explicación breve]` |
| `[Hotspot 2]` | `[archivo.py]` | Corregido         | `[Explicación breve]` |

## 3. Hallazgos corregidos (antes y después)

### Hallazgo 1: Fuga de información por excepción no controlada en `/auth/login` (detectado en DAST/validación)

- **Antes:** Al recibir credenciales en un entorno sin la tabla `users` inicializada, `POST /auth/login` devolvía `500 Internal Server Error` exponiendo detalles internos.
- **Después:** Se inicializa correctamente el esquema SQLite mediante `initialize_database()` en `app/database.py` y el endpoint responde de forma controlada con `401 Unauthorized`.

### Hallazgo 2: `[Título del hallazgo 2 de SonarQube]`

- **Antes:** `[Pegar código o descripción antes de corregir]`
- **Después:** `[Pegar código o descripción después de corregir]`

### Hallazgo 3: `[Título del hallazgo 3 de SonarQube]`

- **Antes:** `[Pegar código o descripción antes de corregir]`
- **Después:** `[Pegar código o descripción después de corregir]`


from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.auth import router as auth_router
from app.pets import router as pets_router
from app.appointments import router as appointments_router
from app.medical_records import router as medical_records_router
from app.admin import router as admin_router


# =====================================================
# DIRECTORIOS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "app" / "templates"


# =====================================================
# FASTAPI
# =====================================================

app = FastAPI(
    title="Phantom Zoa",
    description="Sistema de gestión veterinaria segura",
    version="1.0.0"
)


# =====================================================
# ARCHIVOS ESTÁTICOS
# =====================================================

app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)


# =====================================================
# PLANTILLAS
# =====================================================

templates = Jinja2Templates(
    directory=TEMPLATES_DIR
)


# =====================================================
# CORS
# =====================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["Content-Type"]
)


# =====================================================
# ENCABEZADOS DE SEGURIDAD
# =====================================================

@app.middleware("http")
async def security_headers(request: Request, call_next):

    response = await call_next(request)

    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Cache-Control"] = "no-store"

    return response


# =====================================================
# INTEGRACIÓN DE MÓDULOS
# =====================================================

app.include_router(auth_router)
app.include_router(pets_router)
app.include_router(appointments_router)
app.include_router(medical_records_router)
app.include_router(admin_router)


# =====================================================
# PÁGINA PRINCIPAL
# =====================================================

@app.get("/", include_in_schema=False)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={}
    )


# =====================================================
# DASHBOARD PROPIETARIO
# =====================================================

@app.get("/dashboard", include_in_schema=False)
async def owner_dashboard(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="dashboard_owner.html",
        context={}
    )


# =====================================================
# ESTADO DEL SISTEMA
# =====================================================

@app.get("/health", tags=["Sistema"])
def health_check():

    return {
        "status": "healthy",
        "application": "Phantom Zoa",
        "version": "1.0.0"
    }

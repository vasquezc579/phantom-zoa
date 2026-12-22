
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Phantom Zoa",
    description="Sistema de gestión veterinaria segura",
    version="1.0.0"
)

# Configuración inicial de CORS.
# Se restringirá a los orígenes necesarios cuando
# definamos el despliegue de la aplicación.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["Content-Type"],
)


@app.middleware("http")
async def security_headers(request, call_next):
    response = await call_next(request)

    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Cache-Control"] = "no-store"

    return response


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <meta name="description" content="Phantom Zoa - Gestión veterinaria">
        <title>Phantom Zoa | Cuidado veterinario</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: Arial, sans-serif;
                background: #f4f8fb;
                color: #243447;
            }

            header {
                background: #123047;
                color: white;
                padding: 22px 8%;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }

            .logo {
                font-size: 25px;
                font-weight: bold;
                letter-spacing: 1px;
            }

            .logo span {
                color: #62d6c7;
            }

            .hero {
                min-height: 520px;
                padding: 90px 10%;
                display: flex;
                align-items: center;
                background: linear-gradient(
                    120deg,
                    #e5f5f4,
                    #f4f8fb
                );
            }

            .hero-content {
                max-width: 700px;
            }

            .tag {
                display: inline-block;
                background: #d3eeea;
                color: #176b64;
                padding: 9px 16px;
                border-radius: 20px;
                font-size: 13px;
                margin-bottom: 24px;
            }

            h1 {
                font-size: 52px;
                color: #123047;
                margin-bottom: 20px;
                line-height: 1.15;
            }

            .hero p {
                font-size: 18px;
                line-height: 1.7;
                color: #526576;
                margin-bottom: 30px;
            }

            .button {
                display: inline-block;
                background: #168f83;
                color: white;
                padding: 15px 27px;
                border-radius: 8px;
                text-decoration: none;
                font-weight: bold;
            }

            .button:hover {
                background: #11756c;
            }

            .services {
                padding: 65px 8%;
                text-align: center;
            }

            .services h2 {
                color: #123047;
                font-size: 30px;
                margin-bottom: 15px;
            }

            .services > p {
                color: #647789;
                margin-bottom: 35px;
            }

            .cards {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 22px;
            }

            .card {
                background: white;
                padding: 30px 22px;
                border-radius: 12px;
                box-shadow: 0 4px 18px rgba(0,0,0,0.05);
            }

            .card .icon {
                font-size: 35px;
                margin-bottom: 15px;
            }

            .card h3 {
                color: #123047;
                margin-bottom: 12px;
            }

            .card p {
                color: #647789;
                line-height: 1.6;
            }

            footer {
                background: #123047;
                color: #c7d6df;
                text-align: center;
                padding: 25px;
                font-size: 13px;
            }

            @media (max-width: 700px) {
                h1 {
                    font-size: 36px;
                }

                .cards {
                    grid-template-columns: 1fr;
                }

                header {
                    padding: 20px;
                }

                .hero {
                    padding: 65px 7%;
                }
            }
        </style>
    </head>

    <body>

        <header>
            <div class="logo">PHANTOM <span>ZOA</span></div>
            <div>Gestión veterinaria</div>
        </header>

        <main>
            <section class="hero">
                <div class="hero-content">

                    <span class="tag">
                        Cuidado y bienestar animal
                    </span>

                    <h1>
                        La salud de tu mascota
                        merece lo mejor.
                    </h1>

                    <p>
                        Bienvenido a Phantom Zoa, una plataforma
                        diseñada para facilitar la gestión veterinaria,
                        el seguimiento de mascotas y la organización
                        de sus citas.
                    </p>

                    <a href="/docs" class="button">
                        Explorar aplicación
                    </a>

                </div>
            </section>

            <section class="services">

                <h2>Nuestros servicios</h2>

                <p>
                    Una plataforma para organizar
                    el cuidado de tus mascotas.
                </p>

                <div class="cards">

                    <article class="card">
                        <div class="icon">🐾</div>
                        <h3>Mis mascotas</h3>
                        <p>
                            Registro y consulta de la información
                            de tus compañeros animales.
                        </p>
                    </article>

                    <article class="card">
                        <div class="icon">🩺</div>
                        <h3>Historial veterinario</h3>
                        <p>
                            Organización de consultas,
                            vacunaciones y registros médicos.
                        </p>
                    </article>

                    <article class="card">
                        <div class="icon">📅</div>
                        <h3>Citas</h3>
                        <p>
                            Gestión y organización de citas
                            veterinarias.
                        </p>
                    </article>

                </div>
            </section>
        </main>

        <footer>
            Phantom Zoa © 2026 |
            Proyecto académico de aplicaciones seguras
        </footer>

    </body>
    </html>
    """


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Phantom Zoa"
    }

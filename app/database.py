
import sqlite3
from pathlib import Path


# =====================================================
# CONFIGURACIÓN DE LA BASE DE DATOS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "phantom_zoa.db"


# =====================================================
# CONEXIÓN SQLITE
# =====================================================

def get_connection():

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# =====================================================
# INICIALIZACIÓN DE LA BASE DE DATOS
# =====================================================

def initialize_database():

    connection = get_connection()

    try:

        connection.executescript("""

            -- =========================================
            -- USUARIOS
            -- =========================================

            CREATE TABLE IF NOT EXISTS users (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                full_name TEXT NOT NULL,

                email TEXT NOT NULL UNIQUE COLLATE NOCASE,

                password_hash TEXT NOT NULL,

                role TEXT NOT NULL DEFAULT 'propietario'
                    CHECK (
                        role IN (
                            'administrador',
                            'propietario',
                            'veterinario'
                        )
                    ),

                active INTEGER NOT NULL DEFAULT 1
                    CHECK (active IN (0, 1)),

                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP

            );


            -- =========================================
            -- PERFIL PROFESIONAL DE VETERINARIOS
            -- =========================================

            CREATE TABLE IF NOT EXISTS veterinarian_profiles (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                user_id INTEGER NOT NULL UNIQUE,

                specialty TEXT NOT NULL,

                license_number TEXT NOT NULL UNIQUE,

                phone TEXT,

                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (user_id)
                    REFERENCES users(id)
                    ON DELETE RESTRICT

            );


            -- =========================================
            -- MASCOTAS
            -- =========================================

            CREATE TABLE IF NOT EXISTS pets (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                owner_id INTEGER NOT NULL,

                name TEXT NOT NULL,

                species TEXT NOT NULL,

                breed TEXT,

                birth_date TEXT,

                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (owner_id)
                    REFERENCES users(id)
                    ON DELETE RESTRICT

            );


            -- =========================================
            -- CITAS VETERINARIAS
            -- =========================================

            CREATE TABLE IF NOT EXISTS appointments (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                pet_id INTEGER NOT NULL,

                veterinarian_id INTEGER,

                appointment_date TEXT NOT NULL,

                reason TEXT NOT NULL,

                status TEXT NOT NULL DEFAULT 'pendiente'
                    CHECK (
                        status IN (
                            'pendiente',
                            'confirmada',
                            'cancelada',
                            'completada'
                        )
                    ),

                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (pet_id)
                    REFERENCES pets(id)
                    ON DELETE RESTRICT,

                FOREIGN KEY (veterinarian_id)
                    REFERENCES users(id)
                    ON DELETE RESTRICT

            );


            -- =========================================
            -- HISTORIALES MÉDICOS
            -- =========================================

            CREATE TABLE IF NOT EXISTS medical_records (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                pet_id INTEGER NOT NULL,

                veterinarian_id INTEGER NOT NULL,

                description TEXT NOT NULL,

                treatment TEXT,

                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (pet_id)
                    REFERENCES pets(id)
                    ON DELETE RESTRICT,

                FOREIGN KEY (veterinarian_id)
                    REFERENCES users(id)
                    ON DELETE RESTRICT

            );


            -- =========================================
            -- REGISTRO DE AUDITORÍA
            -- =========================================

            CREATE TABLE IF NOT EXISTS audit_logs (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                user_id INTEGER,

                action TEXT NOT NULL,

                details TEXT,

                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (user_id)
                    REFERENCES users(id)
                    ON DELETE SET NULL

            );

        """)


        # =============================================
        # MIGRACIÓN: VETERINARIO EN CITAS
        # =============================================

        columns = connection.execute(
            "PRAGMA table_info(appointments)"
        ).fetchall()

        column_names = [
            column["name"] for column in columns
        ]

        if "veterinarian_id" not in column_names:

            connection.execute("""
                ALTER TABLE appointments
                ADD COLUMN veterinarian_id INTEGER
                REFERENCES users(id)
                ON DELETE RESTRICT
            """)


        # =============================================
        # ÍNDICES DE RENDIMIENTO
        # =============================================

        indexes = [

            """
            CREATE INDEX IF NOT EXISTS idx_veterinarian_user
            ON veterinarian_profiles(user_id)
            """,

            """
            CREATE INDEX IF NOT EXISTS idx_pets_owner
            ON pets(owner_id)
            """,

            """
            CREATE INDEX IF NOT EXISTS idx_appointments_pet
            ON appointments(pet_id)
            """,

            """
            CREATE INDEX IF NOT EXISTS idx_appointments_veterinarian
            ON appointments(veterinarian_id)
            """,

            """
            CREATE INDEX IF NOT EXISTS idx_medical_records_pet
            ON medical_records(pet_id)
            """,

            """
            CREATE INDEX IF NOT EXISTS idx_medical_records_veterinarian
            ON medical_records(veterinarian_id)
            """,

            """
            CREATE INDEX IF NOT EXISTS idx_audit_user
            ON audit_logs(user_id)
            """

        ]

        for index in indexes:
            connection.execute(index)


        # =============================================
        # CONFIRMAR CAMBIOS
        # =============================================

        connection.commit()

        print(
            "Base de datos Phantom Zoa inicializada correctamente."
        )

    except Exception:

        connection.rollback()
        raise

    finally:

        connection.close()


# =====================================================
# EJECUCIÓN DIRECTA
# =====================================================

if __name__ == "__main__":

    initialize_database()

    print("Verificación de base de datos completada.")

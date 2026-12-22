
import sqlite3
from pathlib import Path

# Ubicación de la base de datos
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "phantom_zoa.db"


def get_connection():
    """
    Crea una conexión a SQLite con las restricciones
    de integridad referencial habilitadas.
    """
    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """
    Crea las tablas necesarias para Phantom Zoa.
    """

    connection = get_connection()

    try:
        connection.executescript("""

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

            CREATE TABLE IF NOT EXISTS appointments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pet_id INTEGER NOT NULL,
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
                    ON DELETE RESTRICT
            );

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

            CREATE INDEX IF NOT EXISTS idx_pets_owner
            ON pets(owner_id);

            CREATE INDEX IF NOT EXISTS idx_appointments_pet
            ON appointments(pet_id);

            CREATE INDEX IF NOT EXISTS idx_medical_records_pet
            ON medical_records(pet_id);

            CREATE INDEX IF NOT EXISTS idx_audit_user
            ON audit_logs(user_id);

        """)

        connection.commit()

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
    print("Base de datos Phantom Zoa inicializada correctamente.")

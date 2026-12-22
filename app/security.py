
import os
import secrets

from pwdlib import PasswordHash

# Algoritmo seguro para almacenar contraseñas.
password_hasher = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """
    Genera un hash Argon2id de la contraseña.
    Nunca almacena la contraseña original.
    """
    if not password or len(password) < 12:
        raise ValueError(
            "La contraseña debe tener al menos 12 caracteres"
        )

    if len(password) > 128:
        raise ValueError("La contraseña es demasiado larga")

    return password_hasher.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    """
    Comprueba una contraseña contra su hash.
    """
    if not plain_password or not hashed_password:
        return False

    return password_hasher.verify(
        plain_password,
        hashed_password
    )


def get_secret_key() -> str:
    """
    Obtiene la clave secreta desde una variable
    de entorno. Nunca se incorpora al código fuente.
    """
    secret_key = os.getenv("PHANTOM_SECRET_KEY")

    if not secret_key or len(secret_key) < 32:
        raise RuntimeError(
            "Configura PHANTOM_SECRET_KEY con una clave "
            "aleatoria de al menos 32 caracteres."
        )

    return secret_key

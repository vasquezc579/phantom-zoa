
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, Field
from pwdlib import PasswordHash

from app.database import get_connection
from app.security import hash_password, verify_password, get_secret_key


router = APIRouter(prefix="/auth", tags=["Autenticación"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 30

password_hasher = PasswordHash.recommended()


class RegisterRequest(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=5, max_length=150)
    password: str = Field(min_length=12, max_length=128)


def create_access_token(user_id: int) -> str:
    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + timedelta(minutes=TOKEN_EXPIRE_MINUTES)
    }

    return jwt.encode(
        payload,
        get_secret_key(),
        algorithm=ALGORITHM
    )


def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciales de autenticación inválidas",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = jwt.decode(
            token,
            get_secret_key(),
            algorithms=[ALGORITHM]
        )

        user_id = int(payload.get("sub"))

    except (jwt.InvalidTokenError, TypeError, ValueError):
        raise credentials_error

    connection = get_connection()

    try:
        user = connection.execute(
            """
            SELECT id, full_name, email, role, active
            FROM users
            WHERE id = ?
            """,
            (user_id,)
        ).fetchone()

    finally:
        connection.close()

    if user is None or user["active"] != 1:
        raise credentials_error

    return dict(user)


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(data: RegisterRequest):

    name = data.full_name.strip()
    email = data.email.strip().lower()

    if not name:
        raise HTTPException(422, "Nombre inválido")

    if "@" not in email or "." not in email.split("@")[-1]:
        raise HTTPException(422, "Correo electrónico inválido")

    if data.password.strip() != data.password:
        raise HTTPException(422, "La contraseña no debe tener espacios al inicio o al final")

    try:
        password_digest = hash_password(data.password)
    except ValueError as error:
        raise HTTPException(422, str(error))

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO users (full_name, email, password_hash, role)
            VALUES (?, ?, ?, 'propietario')
            """,
            (name, email, password_digest)
        )

        user_id = cursor.lastrowid

        connection.execute(
            """
            INSERT INTO audit_logs (user_id, action, details)
            VALUES (?, ?, ?)
            """,
            (user_id, "REGISTRO", "Registro de propietario")
        )

        connection.commit()

    except Exception as error:
        connection.rollback()

        if "UNIQUE constraint failed" in str(error):
            raise HTTPException(409, "El correo ya está registrado")

        raise

    finally:
        connection.close()

    return {
        "message": "Usuario registrado correctamente",
        "user_id": user_id,
        "role": "propietario"
    }


@router.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends()):

    email = form.username.strip().lower()

    connection = get_connection()

    try:
        user = connection.execute(
            """
            SELECT id, full_name, email, password_hash, role, active
            FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

        if user is None:
            raise HTTPException(
                401,
                "Correo o contraseña incorrectos"
            )

        if not verify_password(form.password, user["password_hash"]):
            raise HTTPException(
                401,
                "Correo o contraseña incorrectos"
            )

        if user["active"] != 1:
            raise HTTPException(
                403,
                "La cuenta se encuentra desactivada"
            )

        connection.execute(
            """
            INSERT INTO audit_logs (user_id, action, details)
            VALUES (?, ?, ?)
            """,
            (user["id"], "LOGIN", "Inicio de sesión")
        )

        connection.commit()

        token = create_access_token(user["id"])

        return {
            "access_token": token,
            "token_type": "bearer",
            "expires_in": TOKEN_EXPIRE_MINUTES * 60,
            "user": {
                "id": user["id"],
                "full_name": user["full_name"],
                "email": user["email"],
                "role": user["role"]
            }
        }

    finally:
        connection.close()


@router.get("/me")
def get_profile(user: dict = Depends(get_current_user)):
    return user

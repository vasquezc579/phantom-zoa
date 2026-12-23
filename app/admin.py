
import re
import sqlite3

from typing import Literal, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.database import get_connection
from app.auth import get_current_user
from app.security import hash_password


router = APIRouter(
    prefix="/admin",
    tags=["Administración"]
)


# =====================================================
# MODELOS
# =====================================================

class RoleUpdate(BaseModel):
    role: Literal[
        "administrador",
        "propietario",
        "veterinario"
    ]


class AccountStatusUpdate(BaseModel):
    active: bool


class VeterinarianCreate(BaseModel):

    full_name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=5, max_length=150)
    password: str = Field(min_length=12, max_length=128)
    specialty: str = Field(min_length=2, max_length=100)
    license_number: str = Field(min_length=3, max_length=50)
    phone: Optional[str] = Field(default=None, max_length=30)


class VeterinarianUpdate(BaseModel):

    specialty: str = Field(min_length=2, max_length=100)
    license_number: str = Field(min_length=3, max_length=50)
    phone: Optional[str] = Field(default=None, max_length=30)


# =====================================================
# VALIDACIÓN DE PERMISOS
# =====================================================

def verify_admin(user: dict):

    if user["role"] != "administrador":
        raise HTTPException(
            status_code=403,
            detail="Acceso exclusivo para administradores."
        )


# =====================================================
# REGISTRAR VETERINARIO
# =====================================================

@router.post(
    "/veterinarians",
    status_code=status.HTTP_201_CREATED
)
def create_veterinarian(
    data: VeterinarianCreate,
    user: dict = Depends(get_current_user)
):

    verify_admin(user)

    name = data.full_name.strip()
    email = data.email.strip().lower()
    specialty = data.specialty.strip()
    license_number = data.license_number.strip().upper()
    phone = data.phone.strip() if data.phone else None

    if not name or not specialty or not license_number:
        raise HTTPException(
            status_code=422,
            detail="Completa todos los campos obligatorios."
        )

<<<<<<< HEAD
    email_parts = email.split("@")

    if (
        len(email_parts) != 2
        or not email_parts[0]
        or not email_parts[1]
        or "." not in email_parts[1]
        or email_parts[1].startswith(".")
        or email_parts[1].endswith(".")
        or any(char.isspace() for char in email)
    ):
=======
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
>>>>>>> origin/main
        raise HTTPException(
            status_code=422,
            detail="Correo electrónico inválido."
        )

    if data.password.strip() != data.password:
        raise HTTPException(
            status_code=422,
            detail="La contraseña no debe tener espacios externos."
        )

    try:
        password_digest = hash_password(data.password)
    except ValueError as error:
        raise HTTPException(422, str(error))

    connection = get_connection()

    try:

        cursor = connection.execute(
            """
            INSERT INTO users (
                full_name,
                email,
                password_hash,
                role
            )
            VALUES (?, ?, ?, 'veterinario')
            """,
            (name, email, password_digest)
        )

        veterinarian_id = cursor.lastrowid

        connection.execute(
            """
            INSERT INTO veterinarian_profiles (
                user_id,
                specialty,
                license_number,
                phone
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                veterinarian_id,
                specialty,
                license_number,
                phone
            )
        )

        connection.execute(
            """
            INSERT INTO audit_logs (
                user_id,
                action,
                details
            )
            VALUES (?, ?, ?)
            """,
            (
                user["id"],
                "REGISTRO_VETERINARIO",
                f"Veterinario registrado: {name}, ID {veterinarian_id}"
            )
        )

        connection.commit()

        return {
            "message": "Veterinario registrado correctamente.",
            "veterinarian": {
                "id": veterinarian_id,
                "full_name": name,
                "email": email,
                "role": "veterinario",
                "specialty": specialty,
                "license_number": license_number,
                "phone": phone,
                "active": True
            }
        }

    except sqlite3.IntegrityError as error:

        connection.rollback()

        if "users.email" in str(error):
            detail = "El correo electrónico ya está registrado."
        elif "veterinarian_profiles.license_number" in str(error):
            detail = "La licencia profesional ya está registrada."
        else:
            detail = "No se pudo registrar el veterinario."

        raise HTTPException(409, detail)

    finally:
        connection.close()


# =====================================================
# CONSULTAR VETERINARIOS
# =====================================================

@router.get("/veterinarians")
def get_veterinarians(
    user: dict = Depends(get_current_user)
):

    verify_admin(user)

    connection = get_connection()

    try:

        veterinarians = connection.execute(
            """
            SELECT
                u.id,
                u.full_name,
                u.email,
                u.active,
                u.created_at,
                vp.specialty,
                vp.license_number,
                vp.phone
            FROM users u
            INNER JOIN veterinarian_profiles vp
                ON vp.user_id = u.id
            WHERE u.role = 'veterinario'
            ORDER BY u.full_name
            """
        ).fetchall()

        return {
            "total": len(veterinarians),
            "veterinarians": [
                dict(item) for item in veterinarians
            ]
        }

    finally:
        connection.close()


# =====================================================
# CONSULTAR UN VETERINARIO
# =====================================================

@router.get("/veterinarians/{user_id}")
def get_veterinarian(
    user_id: int,
    user: dict = Depends(get_current_user)
):

    verify_admin(user)

    connection = get_connection()

    try:

        veterinarian = connection.execute(
            """
            SELECT
                u.id,
                u.full_name,
                u.email,
                u.active,
                u.created_at,
                vp.specialty,
                vp.license_number,
                vp.phone
            FROM users u
            INNER JOIN veterinarian_profiles vp
                ON vp.user_id = u.id
            WHERE u.id = ?
            AND u.role = 'veterinario'
            """,
            (user_id,)
        ).fetchone()

        if not veterinarian:
            raise HTTPException(
                status_code=404,
                detail="Veterinario no encontrado."
            )

        return dict(veterinarian)

    finally:
        connection.close()


# =====================================================
# ACTUALIZAR DATOS PROFESIONALES
# =====================================================

@router.put("/veterinarians/{user_id}")
def update_veterinarian(
    user_id: int,
    data: VeterinarianUpdate,
    user: dict = Depends(get_current_user)
):

    verify_admin(user)

    specialty = data.specialty.strip()
    license_number = data.license_number.strip().upper()
    phone = data.phone.strip() if data.phone else None

    if not specialty or not license_number:
        raise HTTPException(
            status_code=422,
            detail="Especialidad y licencia son obligatorias."
        )

    connection = get_connection()

    try:

        veterinarian = connection.execute(
            """
            SELECT id
            FROM users
            WHERE id = ?
            AND role = 'veterinario'
            """,
            (user_id,)
        ).fetchone()

        if not veterinarian:
            raise HTTPException(
                status_code=404,
                detail="Veterinario no encontrado."
            )

        connection.execute(
            """
            UPDATE veterinarian_profiles
            SET specialty = ?,
                license_number = ?,
                phone = ?
            WHERE user_id = ?
            """,
            (
                specialty,
                license_number,
                phone,
                user_id
            )
        )

        connection.execute(
            """
            INSERT INTO audit_logs (
                user_id,
                action,
                details
            )
            VALUES (?, ?, ?)
            """,
            (
                user["id"],
                "ACTUALIZACION_VETERINARIO",
                f"Datos profesionales actualizados: ID {user_id}"
            )
        )

        connection.commit()

        return {
            "message": "Datos profesionales actualizados correctamente."
        }

    except sqlite3.IntegrityError:

        connection.rollback()

        raise HTTPException(
            status_code=409,
            detail="La licencia profesional ya pertenece a otro veterinario."
        )

    finally:
        connection.close()


# =====================================================
# CONSULTAR TODOS LOS USUARIOS
# =====================================================

@router.get("/users")
def get_users(
    user: dict = Depends(get_current_user)
):

    verify_admin(user)

    connection = get_connection()

    try:

        users = connection.execute(
            """
            SELECT
                id,
                full_name,
                email,
                role,
                active,
                created_at
            FROM users
            ORDER BY created_at DESC
            """
        ).fetchall()

        return {
            "total": len(users),
            "users": [
                dict(item) for item in users
            ]
        }

    finally:
        connection.close()


# =====================================================
# CONSULTAR UN USUARIO
# =====================================================

@router.get("/users/{user_id}")
def get_user(
    user_id: int,
    user: dict = Depends(get_current_user)
):

    verify_admin(user)

    connection = get_connection()

    try:

        result = connection.execute(
            """
            SELECT
                id,
                full_name,
                email,
                role,
                active,
                created_at
            FROM users
            WHERE id = ?
            """,
            (user_id,)
        ).fetchone()

        if not result:
            raise HTTPException(
                status_code=404,
                detail="Usuario no encontrado."
            )

        return dict(result)

    finally:
        connection.close()


# =====================================================
# CAMBIAR ROL
# =====================================================

@router.patch("/users/{user_id}/role")
def update_user_role(
    user_id: int,
    update: RoleUpdate,
    user: dict = Depends(get_current_user)
):

    verify_admin(user)

    connection = get_connection()

    try:

        target = connection.execute(
            """
            SELECT id, role, active
            FROM users
            WHERE id = ?
            """,
            (user_id,)
        ).fetchone()

        if not target:
            raise HTTPException(404, "Usuario no encontrado.")

        if user_id == user["id"] and update.role != "administrador":
            raise HTTPException(
                400,
                "No puedes modificar tu propio rol."
            )

        if update.role == "veterinario":
            profile = connection.execute(
                """
                SELECT id
                FROM veterinarian_profiles
                WHERE user_id = ?
                """,
                (user_id,)
            ).fetchone()

            if not profile:
                raise HTTPException(
                    400,
                    "Primero debes registrar el perfil profesional."
                )

        if (
            target["role"] == "administrador"
            and target["active"] == 1
            and update.role != "administrador"
        ):

            admins = connection.execute(
                """
                SELECT COUNT(*) AS total
                FROM users
                WHERE role = 'administrador'
                AND active = 1
                """
            ).fetchone()["total"]

            if admins <= 1:
                raise HTTPException(
                    400,
                    "No puedes quitar el rol al último administrador activo."
                )

        connection.execute(
            "UPDATE users SET role = ? WHERE id = ?",
            (update.role, user_id)
        )

        connection.execute(
            """
            INSERT INTO audit_logs (user_id, action, details)
            VALUES (?, ?, ?)
            """,
            (
                user["id"],
                "CAMBIO_ROL_USUARIO",
                f"Usuario {user_id}: nuevo rol {update.role}"
            )
        )

        connection.commit()

        return {
            "message": "Rol actualizado correctamente.",
            "user_id": user_id,
            "new_role": update.role
        }

    finally:
        connection.close()


# =====================================================
# ACTIVAR O DESACTIVAR CUENTA
# =====================================================

@router.patch("/users/{user_id}/status")
def update_user_status(
    user_id: int,
    update: AccountStatusUpdate,
    user: dict = Depends(get_current_user)
):

    verify_admin(user)

    connection = get_connection()

    try:

        target = connection.execute(
            """
            SELECT id, role, active
            FROM users
            WHERE id = ?
            """,
            (user_id,)
        ).fetchone()

        if not target:
            raise HTTPException(404, "Usuario no encontrado.")

        if user_id == user["id"] and not update.active:
            raise HTTPException(
                400,
                "No puedes desactivar tu propia cuenta."
            )

        if (
            target["role"] == "administrador"
            and target["active"] == 1
            and not update.active
        ):

            admins = connection.execute(
                """
                SELECT COUNT(*) AS total
                FROM users
                WHERE role = 'administrador'
                AND active = 1
                """
            ).fetchone()["total"]

            if admins <= 1:
                raise HTTPException(
                    400,
                    "No puedes desactivar al último administrador activo."
                )

        connection.execute(
            "UPDATE users SET active = ? WHERE id = ?",
            (int(update.active), user_id)
        )

        action = (
            "ACTIVACION_USUARIO"
            if update.active
            else "DESACTIVACION_USUARIO"
        )

        connection.execute(
            """
            INSERT INTO audit_logs (user_id, action, details)
            VALUES (?, ?, ?)
            """,
            (
                user["id"],
                action,
                f"Usuario {user_id}: activo = {int(update.active)}"
            )
        )

        connection.commit()

        return {
            "message": "Estado actualizado correctamente.",
            "user_id": user_id,
            "active": update.active
        }

    finally:
        connection.close()

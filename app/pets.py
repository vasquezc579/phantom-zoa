
import sqlite3

from datetime import date
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.database import get_connection
from app.auth import get_current_user


router = APIRouter(
    prefix="/pets",
    tags=["Mascotas"]
)


# =====================================================
# MODELOS DE DATOS
# =====================================================

class PetCreate(BaseModel):

    name: str = Field(min_length=1, max_length=100)

    species: str = Field(min_length=2, max_length=50)

    breed: Optional[str] = Field(
        default=None,
        max_length=100
    )

    birth_date: Optional[date] = None


class PetUpdate(BaseModel):

    name: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    species: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=50
    )

    breed: Optional[str] = Field(
        default=None,
        max_length=100
    )

    birth_date: Optional[date] = None


# =====================================================
# VALIDACIÓN DE PROPIETARIO
# =====================================================

def verify_owner(user: dict):

    if user["role"] != "propietario":

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes permisos para gestionar mascotas."
        )


# =====================================================
# CONSULTAR MASCOTA PROPIA
# =====================================================

def get_owned_pet(connection, pet_id: int, owner_id: int):

    pet = connection.execute(
        """
        SELECT
            id,
            owner_id,
            name,
            species,
            breed,
            birth_date,
            created_at
        FROM pets
        WHERE id = ? AND owner_id = ?
        """,
        (pet_id, owner_id)
    ).fetchone()

    if pet is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se encontró la mascota o no tienes permiso para acceder a ella."
        )

    return dict(pet)


# =====================================================
# REGISTRAR MASCOTA
# =====================================================

@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    summary="Register Pet"
)
def register_pet(
    data: PetCreate,
    user: dict = Depends(get_current_user)
):

    verify_owner(user)

    name = data.name.strip()
    species = data.species.strip()

    if not name or not species:

        raise HTTPException(
            status_code=422,
            detail="El nombre y la especie son obligatorios."
        )

    breed = data.breed.strip() if data.breed else None

    birth_date = (
        data.birth_date.isoformat()
        if data.birth_date
        else None
    )

    connection = get_connection()

    try:

        cursor = connection.execute(
            """
            INSERT INTO pets (
                owner_id,
                name,
                species,
                breed,
                birth_date
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                user["id"],
                name,
                species,
                breed,
                birth_date
            )
        )

        pet_id = cursor.lastrowid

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
                "REGISTRO_MASCOTA",
                f"Mascota registrada: {name} (ID: {pet_id})"
            )
        )

        connection.commit()

        return {
            "message": "Mascota registrada correctamente",
            "pet_id": pet_id,
            "owner_id": user["id"],
            "name": name
        }

    except Exception:

        connection.rollback()
        raise

    finally:

        connection.close()


# =====================================================
# LISTAR MASCOTAS DEL PROPIETARIO
# =====================================================

@router.get(
    "/my-pets",
    summary="Get My Pets"
)
def get_my_pets(
    user: dict = Depends(get_current_user)
):

    verify_owner(user)

    connection = get_connection()

    try:

        pets = connection.execute(
            """
            SELECT
                id,
                name,
                species,
                breed,
                birth_date,
                created_at
            FROM pets
            WHERE owner_id = ?
            ORDER BY created_at DESC
            """,
            (user["id"],)
        ).fetchall()

        return {
            "total": len(pets),
            "pets": [
                dict(pet) for pet in pets
            ]
        }

    finally:

        connection.close()


# =====================================================
# CONSULTAR MASCOTA POR ID
# =====================================================

@router.get(
    "/{pet_id}",
    summary="Get Pet Details"
)
def get_pet(
    pet_id: int,
    user: dict = Depends(get_current_user)
):

    verify_owner(user)

    connection = get_connection()

    try:

        return get_owned_pet(
            connection,
            pet_id,
            user["id"]
        )

    finally:

        connection.close()


# =====================================================
# EDITAR MASCOTA
# =====================================================

@router.put(
    "/{pet_id}",
    summary="Update Pet"
)
def update_pet(
    pet_id: int,
    data: PetUpdate,
    user: dict = Depends(get_current_user)
):

    verify_owner(user)

    changes = data.model_dump(exclude_unset=True)

    if not changes:

        raise HTTPException(
            status_code=422,
            detail="Debes proporcionar al menos un campo para actualizar."
        )

    if "name" in changes:

        if changes["name"] is None or not changes["name"].strip():

            raise HTTPException(
                status_code=422,
                detail="El nombre no puede estar vacío."
            )

        changes["name"] = changes["name"].strip()

    if "species" in changes:

        if changes["species"] is None or not changes["species"].strip():

            raise HTTPException(
                status_code=422,
                detail="La especie no puede estar vacía."
            )

        changes["species"] = changes["species"].strip()

    if "breed" in changes and changes["breed"] is not None:

        changes["breed"] = changes["breed"].strip() or None

    if "birth_date" in changes:

        changes["birth_date"] = (
            changes["birth_date"].isoformat()
            if changes["birth_date"]
            else None
        )

    allowed_fields = {
        "name",
        "species",
        "breed",
        "birth_date"
    }

    if not set(changes).issubset(allowed_fields):

        raise HTTPException(
            status_code=422,
            detail="Campos no permitidos."
        )

    connection = get_connection()

    try:

        get_owned_pet(
            connection,
            pet_id,
            user["id"]
        )

        fields = ", ".join(
            f"{field} = ?" for field in changes
        )

        values = list(changes.values())

        values.extend([
            pet_id,
            user["id"]
        ])

        connection.execute(
            f"""
            UPDATE pets
            SET {fields}
            WHERE id = ? AND owner_id = ?
            """,
            values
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
                "ACTUALIZACION_MASCOTA",
                f"Mascota actualizada (ID: {pet_id})"
            )
        )

        connection.commit()

        updated_pet = get_owned_pet(
            connection,
            pet_id,
            user["id"]
        )

        return {
            "message": "Mascota actualizada correctamente",
            "pet": updated_pet
        }

    except Exception:

        connection.rollback()
        raise

    finally:

        connection.close()


# =====================================================
# ELIMINAR MASCOTA
# =====================================================

@router.delete(
    "/{pet_id}",
    summary="Delete Pet"
)
def delete_pet(
    pet_id: int,
    user: dict = Depends(get_current_user)
):

    verify_owner(user)

    connection = get_connection()

    try:

        pet = get_owned_pet(
            connection,
            pet_id,
            user["id"]
        )

        connection.execute(
            """
            DELETE FROM pets
            WHERE id = ? AND owner_id = ?
            """,
            (
                pet_id,
                user["id"]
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
                "ELIMINACION_MASCOTA",
                f"Mascota eliminada: {pet['name']} (ID: {pet_id})"
            )
        )

        connection.commit()

        return {
            "message": "Mascota eliminada correctamente",
            "pet_id": pet_id
        }

    except sqlite3.IntegrityError:

        connection.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="No se puede eliminar esta mascota porque tiene citas o registros médicos asociados."
        )

    except Exception:

        connection.rollback()
        raise

    finally:

        connection.close()

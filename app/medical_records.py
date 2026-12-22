
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.database import get_connection
from app.auth import get_current_user


router = APIRouter(
    prefix="/medical-records",
    tags=["Historiales médicos"]
)


# =====================================================
# MODELOS
# =====================================================

class MedicalRecordCreate(BaseModel):
    pet_id: int
    description: str = Field(min_length=5, max_length=2000)
    treatment: str | None = Field(default=None, max_length=2000)


# =====================================================
# REGISTRAR HISTORIAL MÉDICO
# =====================================================

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_medical_record(
    record: MedicalRecordCreate,
    user: dict = Depends(get_current_user)
):

    if user["role"] not in ("administrador", "veterinario"):
        raise HTTPException(
            status_code=403,
            detail="Solo veterinarios y administradores pueden registrar historiales."
        )

    connection = get_connection()

    try:
        pet = connection.execute(
            """
            SELECT id, name
            FROM pets
            WHERE id = ?
            """,
            (record.pet_id,)
        ).fetchone()

        if not pet:
            raise HTTPException(
                status_code=404,
                detail="No se encontró la mascota."
            )

        cursor = connection.execute(
            """
            INSERT INTO medical_records (
                pet_id,
                veterinarian_id,
                description,
                treatment
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                record.pet_id,
                user["id"],
                record.description.strip(),
                record.treatment.strip() if record.treatment else None
            )
        )

        record_id = cursor.lastrowid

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
                "REGISTRO_HISTORIAL_MEDICO",
                f"Historial {record_id} registrado para mascota {record.pet_id}"
            )
        )

        connection.commit()

        return {
            "message": "Historial médico registrado correctamente.",
            "record_id": record_id,
            "pet_id": record.pet_id,
            "pet_name": pet["name"],
            "veterinarian_id": user["id"]
        }

    finally:
        connection.close()


# =====================================================
# CONSULTAR HISTORIALES DE UNA MASCOTA
# =====================================================

@router.get("/pet/{pet_id}")
def get_pet_medical_records(
    pet_id: int,
    user: dict = Depends(get_current_user)
):

    connection = get_connection()

    try:
        pet = connection.execute(
            """
            SELECT id, name, owner_id
            FROM pets
            WHERE id = ?
            """,
            (pet_id,)
        ).fetchone()

        if not pet:
            raise HTTPException(
                status_code=404,
                detail="No se encontró la mascota."
            )

        if (
            user["role"] == "propietario"
            and pet["owner_id"] != user["id"]
        ):
            raise HTTPException(
                status_code=403,
                detail="No tienes permiso para consultar este historial."
            )

        if user["role"] not in (
            "propietario",
            "veterinario",
            "administrador"
        ):
            raise HTTPException(
                status_code=403,
                detail="No tienes permisos para consultar historiales."
            )

        records = connection.execute(
            """
            SELECT
                mr.id,
                mr.pet_id,
                mr.veterinarian_id,
                u.full_name AS veterinarian_name,
                mr.description,
                mr.treatment,
                mr.created_at
            FROM medical_records mr
            INNER JOIN users u
                ON u.id = mr.veterinarian_id
            WHERE mr.pet_id = ?
            ORDER BY mr.created_at DESC
            """,
            (pet_id,)
        ).fetchall()

        return {
            "pet_id": pet_id,
            "pet_name": pet["name"],
            "total": len(records),
            "medical_records": [
                dict(record) for record in records
            ]
        }

    finally:
        connection.close()


# =====================================================
# CONSULTAR UN HISTORIAL INDIVIDUAL
# =====================================================

@router.get("/{record_id}")
def get_medical_record(
    record_id: int,
    user: dict = Depends(get_current_user)
):

    connection = get_connection()

    try:
        record = connection.execute(
            """
            SELECT
                mr.id,
                mr.pet_id,
                p.name AS pet_name,
                p.owner_id,
                mr.veterinarian_id,
                u.full_name AS veterinarian_name,
                mr.description,
                mr.treatment,
                mr.created_at
            FROM medical_records mr
            INNER JOIN pets p
                ON p.id = mr.pet_id
            INNER JOIN users u
                ON u.id = mr.veterinarian_id
            WHERE mr.id = ?
            """,
            (record_id,)
        ).fetchone()

        if not record:
            raise HTTPException(
                status_code=404,
                detail="No se encontró el historial médico."
            )

        if (
            user["role"] == "propietario"
            and record["owner_id"] != user["id"]
        ):
            raise HTTPException(
                status_code=403,
                detail="No tienes permiso para consultar este historial."
            )

        if user["role"] not in (
            "propietario",
            "veterinario",
            "administrador"
        ):
            raise HTTPException(
                status_code=403,
                detail="No tienes permisos para consultar historiales."
            )

        result = dict(record)
        result.pop("owner_id", None)

        return result

    finally:
        connection.close()

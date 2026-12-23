
from datetime import datetime
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.database import get_connection
from app.auth import get_current_user


router = APIRouter(
    prefix="/appointments",
    tags=["Citas veterinarias"]
)


# =====================================================
# MODELOS
# =====================================================

class AppointmentCreate(BaseModel):
    pet_id: int
    appointment_date: datetime
    reason: str = Field(min_length=3, max_length=500)


class AppointmentStatusUpdate(BaseModel):
    status: Literal[
        "pendiente",
        "confirmada",
        "cancelada",
        "completada"
    ]


# =====================================================
# REGISTRAR CITA
# =====================================================

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_appointment(
    appointment: AppointmentCreate,
    user: dict = Depends(get_current_user)
):

    appointment_date = appointment.appointment_date

    now = (
        datetime.now(appointment_date.tzinfo)
        if appointment_date.tzinfo
        else datetime.now()
    )

    if appointment_date <= now:
        raise HTTPException(
            status_code=400,
            detail="La fecha de la cita debe ser futura."
        )

    reason = appointment.reason.strip()

    if len(reason) < 3:
        raise HTTPException(
            status_code=422,
            detail="El motivo debe contener al menos 3 caracteres."
        )

    connection = get_connection()

    try:
        pet = connection.execute(
            """
            SELECT id, name
            FROM pets
            WHERE id = ? AND owner_id = ?
            """,
            (appointment.pet_id, user["id"])
        ).fetchone()

        if not pet:
            raise HTTPException(
                status_code=404,
                detail="Mascota no encontrada o sin permisos."
            )

        cursor = connection.execute(
            """
            INSERT INTO appointments (
                pet_id,
                appointment_date,
                reason,
                status
            )
            VALUES (?, ?, ?, 'pendiente')
            """,
            (
                appointment.pet_id,
                appointment_date.isoformat(),
                reason
            )
        )

        connection.commit()

        return {
            "message": "Cita registrada correctamente.",
            "appointment_id": cursor.lastrowid,
            "pet": pet["name"],
            "status": "pendiente"
        }

    finally:
        connection.close()


# =====================================================
# CONSULTAR CITAS DEL USUARIO
# =====================================================

@router.get("/my-appointments")
def get_my_appointments(
    user: dict = Depends(get_current_user)
):

    connection = get_connection()

    try:
        appointments = connection.execute(
            """
            SELECT
                a.id,
                a.pet_id,
                p.name AS pet_name,
                a.appointment_date,
                a.reason,
                a.status,
                a.created_at
            FROM appointments a
            INNER JOIN pets p ON p.id = a.pet_id
            WHERE p.owner_id = ?
            ORDER BY a.appointment_date ASC
            """,
            (user["id"],)
        ).fetchall()

        return {
            "total": len(appointments),
            "appointments": [
                dict(appointment)
                for appointment in appointments
            ]
        }

    finally:
        connection.close()


# =====================================================
# CONSULTAR UNA CITA
# =====================================================

@router.get("/{appointment_id}")
def get_appointment(
    appointment_id: int,
    user: dict = Depends(get_current_user)
):

    connection = get_connection()

    try:
        appointment = connection.execute(
            """
            SELECT
                a.id,
                a.pet_id,
                p.name AS pet_name,
                a.appointment_date,
                a.reason,
                a.status,
                a.created_at
            FROM appointments a
            INNER JOIN pets p ON p.id = a.pet_id
            WHERE a.id = ? AND p.owner_id = ?
            """,
            (appointment_id, user["id"])
        ).fetchone()

        if not appointment:
            raise HTTPException(
                status_code=404,
                detail="Cita no encontrada o sin permisos."
            )

        return dict(appointment)

    finally:
        connection.close()


# =====================================================
# ACTUALIZAR ESTADO DE UNA CITA
# =====================================================

@router.patch("/{appointment_id}/status")
def update_appointment_status(
    appointment_id: int,
    update: AppointmentStatusUpdate,
    user: dict = Depends(get_current_user)
):

    connection = get_connection()

    try:

        # Buscar la cita y su propietario
        appointment = connection.execute(
            """
            SELECT
                a.id,
                a.status,
                p.owner_id
            FROM appointments a
            INNER JOIN pets p ON p.id = a.pet_id
            WHERE a.id = ?
            """,
            (appointment_id,)
        ).fetchone()

        if not appointment:
            raise HTTPException(
                status_code=404,
                detail="Cita no encontrada o sin permisos."
            )

        # Validar primero los estados definitivos
        if appointment["status"] in ("cancelada", "completada"):
            raise HTTPException(
                status_code=400,
                detail="Esta cita ya no puede modificarse."
            )

        # Validar permisos del propietario
        if user["role"] == "propietario":

            if appointment["owner_id"] != user["id"]:
                raise HTTPException(
                    status_code=404,
                    detail="Cita no encontrada o sin permisos."
                )

            if update.status != "cancelada":
                raise HTTPException(
                    status_code=403,
                    detail="El propietario solamente puede cancelar citas."
                )

        # Administradores y veterinarios pueden gestionar citas
        elif user["role"] not in ("administrador", "veterinario"):

            raise HTTPException(
                status_code=403,
                detail="No tienes permisos para modificar citas."
            )

        # Actualizar estado
        connection.execute(
            """
            UPDATE appointments
            SET status = ?
            WHERE id = ?
            """,
            (update.status, appointment_id)
        )

        connection.commit()

        return {
            "message": "Estado de la cita actualizado correctamente.",
            "appointment_id": appointment_id,
            "status": update.status
        }

    finally:
        connection.close()

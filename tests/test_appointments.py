
import pytest
from datetime import datetime, timedelta
from fastapi.testclient import TestClient

from app.main import app
from app.auth import get_current_user
from app import database


@pytest.fixture
def db(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DATABASE_PATH",
        tmp_path / "test_appointments.db"
    )
    database.initialize_database()
    yield database.get_connection


@pytest.fixture
def auth_user():
    return {}


@pytest.fixture
def client(db, auth_user):
    connection = db()

    cursor = connection.execute(
        """
        INSERT INTO users (
            full_name, email, password_hash, role
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            "Propietario Prueba",
            "owner@test.com",
            "hash-prueba",
            "propietario"
        )
    )

    owner_id = cursor.lastrowid

    cursor = connection.execute(
        """
        INSERT INTO pets (
            owner_id, name, species, breed
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            owner_id,
            "Max",
            "Perro",
            "Labrador"
        )
    )

    pet_id = cursor.lastrowid

    connection.commit()
    connection.close()

    auth_user.update({
        "id": owner_id,
        "full_name": "Propietario Prueba",
        "email": "owner@test.com",
        "role": "propietario",
        "active": 1
    })

    app.dependency_overrides[get_current_user] = (
        lambda: auth_user
    )

    with TestClient(app) as test_client:
        test_client.pet_id = pet_id
        test_client.owner_id = owner_id
        yield test_client

    app.dependency_overrides.pop(get_current_user, None)


def create_appointment(client, pet_id=None):
    return client.post(
        "/appointments/",
        json={
            "pet_id": pet_id or client.pet_id,
            "appointment_date": (
                datetime.now() + timedelta(days=5)
            ).isoformat(),
            "reason": "Consulta veterinaria"
        }
    )


def insert_pet(db, owner_id, name="Luna"):
    connection = db()

    cursor = connection.execute(
        """
        INSERT INTO pets (
            owner_id, name, species
        )
        VALUES (?, ?, ?)
        """,
        (owner_id, name, "Gato")
    )

    pet_id = cursor.lastrowid
    connection.commit()
    connection.close()

    return pet_id


def insert_appointment(db, pet_id, status="pendiente"):
    connection = db()

    cursor = connection.execute(
        """
        INSERT INTO appointments (
            pet_id, appointment_date, reason, status
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            pet_id,
            (datetime.now() + timedelta(days=5)).isoformat(),
            "Consulta de prueba",
            status
        )
    )

    appointment_id = cursor.lastrowid
    connection.commit()
    connection.close()

    return appointment_id


# ==========================================
# REGISTRO DE CITAS
# ==========================================

def test_create_appointment_success(client):
    response = create_appointment(client)

    assert response.status_code == 201
    assert response.json()["pet"] == "Max"
    assert response.json()["status"] == "pendiente"


def test_create_appointment_past_date(client):
    response = client.post(
        "/appointments/",
        json={
            "pet_id": client.pet_id,
            "appointment_date": (
                datetime.now() - timedelta(days=1)
            ).isoformat(),
            "reason": "Consulta veterinaria"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "La fecha de la cita debe ser futura."
    )


def test_create_appointment_pet_not_found(client):
    response = create_appointment(client, pet_id=9999)

    assert response.status_code == 404


def test_create_appointment_foreign_pet(client, db):
    connection = db()

    cursor = connection.execute(
        """
        INSERT INTO users (
            full_name, email, password_hash, role
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            "Otro Propietario",
            "other@test.com",
            "hash-prueba",
            "propietario"
        )
    )

    other_owner = cursor.lastrowid
    connection.commit()
    connection.close()

    foreign_pet = insert_pet(db, other_owner)

    response = create_appointment(
        client,
        pet_id=foreign_pet
    )

    assert response.status_code == 404


def test_create_appointment_short_reason(client):
    response = client.post(
        "/appointments/",
        json={
            "pet_id": client.pet_id,
            "appointment_date": (
                datetime.now() + timedelta(days=5)
            ).isoformat(),
            "reason": "OK"
        }
    )

    assert response.status_code == 422


# ==========================================
# CONSULTAR CITAS DEL USUARIO
# ==========================================

def test_get_my_appointments_success(client):
    create_appointment(client)

    response = client.get(
        "/appointments/my-appointments"
    )

    assert response.status_code == 200
    assert response.json()["total"] == 1
    assert response.json()["appointments"][0]["pet_name"] == "Max"


def test_get_my_appointments_empty(client):
    response = client.get(
        "/appointments/my-appointments"
    )

    assert response.status_code == 200
    assert response.json()["total"] == 0
    assert response.json()["appointments"] == []


def test_get_my_appointments_only_owner(client, db):
    create_appointment(client)

    connection = db()

    cursor = connection.execute(
        """
        INSERT INTO users (
            full_name, email, password_hash, role
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            "Otro Propietario",
            "other@test.com",
            "hash-prueba",
            "propietario"
        )
    )

    other_owner = cursor.lastrowid
    connection.commit()
    connection.close()

    other_pet = insert_pet(db, other_owner)

    insert_appointment(db, other_pet)

    response = client.get(
        "/appointments/my-appointments"
    )

    assert response.status_code == 200
    assert response.json()["total"] == 1


# ==========================================
# CONSULTAR UNA CITA
# ==========================================

def test_get_appointment_success(client):
    created = create_appointment(client)
    appointment_id = created.json()["appointment_id"]

    response = client.get(
        f"/appointments/{appointment_id}"
    )

    assert response.status_code == 200
    assert response.json()["pet_name"] == "Max"


def test_get_appointment_not_found(client):
    response = client.get("/appointments/9999")

    assert response.status_code == 404


def test_get_appointment_foreign_owner(client, db):
    connection = db()

    cursor = connection.execute(
        """
        INSERT INTO users (
            full_name, email, password_hash, role
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            "Otro Propietario",
            "other@test.com",
            "hash-prueba",
            "propietario"
        )
    )

    other_owner = cursor.lastrowid
    connection.commit()
    connection.close()

    other_pet = insert_pet(db, other_owner)
    appointment_id = insert_appointment(db, other_pet)

    response = client.get(
        f"/appointments/{appointment_id}"
    )

    assert response.status_code == 404


# ==========================================
# ACTUALIZAR ESTADO DE UNA CITA
# ==========================================

def test_owner_cannot_confirm_appointment(client):
    created = create_appointment(client)
    appointment_id = created.json()["appointment_id"]

    response = client.patch(
        f"/appointments/{appointment_id}/status",
        json={"status": "confirmada"}
    )

    assert response.status_code == 403


def test_owner_can_cancel_appointment(client):
    created = create_appointment(client)
    appointment_id = created.json()["appointment_id"]

    response = client.patch(
        f"/appointments/{appointment_id}/status",
        json={"status": "cancelada"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "cancelada"


def test_admin_can_update_appointment(client, auth_user):
    created = create_appointment(client)
    appointment_id = created.json()["appointment_id"]

    auth_user["role"] = "administrador"

    response = client.patch(
        f"/appointments/{appointment_id}/status",
        json={"status": "confirmada"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "confirmada"


def test_veterinarian_can_update_appointment(client, auth_user):
    created = create_appointment(client)
    appointment_id = created.json()["appointment_id"]

    auth_user["role"] = "veterinario"

    response = client.patch(
        f"/appointments/{appointment_id}/status",
        json={"status": "completada"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "completada"


def test_invalid_role_cannot_update_appointment(client, auth_user):
    created = create_appointment(client)
    appointment_id = created.json()["appointment_id"]

    auth_user["role"] = "recepcionista"

    response = client.patch(
        f"/appointments/{appointment_id}/status",
        json={"status": "confirmada"}
    )

    assert response.status_code == 403


def test_update_appointment_not_found(client):
    response = client.patch(
        "/appointments/9999/status",
        json={"status": "cancelada"}
    )

    assert response.status_code == 404


@pytest.mark.parametrize(
    "appointment_status",
    ["cancelada", "completada"]
)
def test_terminal_appointment_cannot_be_modified(
    client, db, appointment_status
):
    appointment_id = insert_appointment(
        db,
        client.pet_id,
        appointment_status
    )

    response = client.patch(
        f"/appointments/{appointment_id}/status",
        json={"status": "confirmada"}
    )

    assert response.status_code == 400


def test_invalid_appointment_status(client):
    created = create_appointment(client)
    appointment_id = created.json()["appointment_id"]

    response = client.patch(
        f"/appointments/{appointment_id}/status",
        json={"status": "rechazada"}
    )

    assert response.status_code == 422

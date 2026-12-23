
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.auth import get_current_user
from app import database


@pytest.fixture
def db(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DATABASE_PATH",
        tmp_path / "test_admin.db"
    )
    database.initialize_database()
    yield database.get_connection


@pytest.fixture
def client(db):
    connection = db()

    cursor = connection.execute(
        """
        INSERT INTO users (
            full_name, email, password_hash, role
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            "Administrador Prueba",
            "admin@test.com",
            "hash-prueba",
            "administrador"
        )
    )

    admin_id = cursor.lastrowid
    connection.commit()
    connection.close()

    app.dependency_overrides[get_current_user] = lambda: {
        "id": admin_id,
        "full_name": "Administrador Prueba",
        "email": "admin@test.com",
        "role": "administrador",
        "active": 1
    }

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.pop(get_current_user, None)


def insert_user(db, name, email, role="propietario"):
    connection = db()

    cursor = connection.execute(
        """
        INSERT INTO users (
            full_name, email, password_hash, role
        )
        VALUES (?, ?, ?, ?)
        """,
        (name, email, "hash-prueba", role)
    )

    user_id = cursor.lastrowid
    connection.commit()
    connection.close()

    return user_id


def create_vet(client, email="vet@test.com",
               license_number="LIC001"):
    return client.post(
        "/admin/veterinarians",
        json={
            "full_name": "Veterinario Prueba",
            "email": email,
            "password": "PasswordSeguro123",
            "specialty": "Cirugía",
            "license_number": license_number,
            "phone": "60000000"
        }
    )


# ==========================================
# REGISTRO DE VETERINARIOS
# ==========================================

def test_create_veterinarian_success(client):
    response = create_vet(client)

    assert response.status_code == 201
    data = response.json()["veterinarian"]

    assert data["email"] == "vet@test.com"
    assert data["role"] == "veterinario"
    assert data["active"] is True


def test_create_veterinarian_invalid_email(client):
    response = create_vet(
        client,
        email="correo-invalido"
    )

    assert response.status_code == 422


def test_create_veterinarian_password_spaces(client):
    response = client.post(
        "/admin/veterinarians",
        json={
            "full_name": "Veterinario Prueba",
            "email": "vet2@test.com",
            "password": " PasswordSeguro123 ",
            "specialty": "Cirugía",
            "license_number": "LIC002"
        }
    )

    assert response.status_code == 422


def test_create_veterinarian_duplicate_email(client):
    create_vet(client)

    response = create_vet(
        client,
        license_number="LIC003"
    )

    assert response.status_code == 409


def test_create_veterinarian_duplicate_license(client):
    create_vet(client)

    response = create_vet(
        client,
        email="otro@test.com"
    )

    assert response.status_code == 409


# ==========================================
# CONSULTA DE VETERINARIOS
# ==========================================

def test_get_veterinarians(client):
    create_vet(client)

    response = client.get("/admin/veterinarians")

    assert response.status_code == 200
    assert response.json()["total"] == 1


def test_get_veterinarian_success(client):
    created = create_vet(client)
    vet_id = created.json()["veterinarian"]["id"]

    response = client.get(
        f"/admin/veterinarians/{vet_id}"
    )

    assert response.status_code == 200
    assert response.json()["specialty"] == "Cirugía"


def test_get_veterinarian_not_found(client):
    response = client.get("/admin/veterinarians/9999")

    assert response.status_code == 404


# ==========================================
# ACTUALIZACIÓN DE VETERINARIOS
# ==========================================

def test_update_veterinarian_success(client):
    created = create_vet(client)
    vet_id = created.json()["veterinarian"]["id"]

    response = client.put(
        f"/admin/veterinarians/{vet_id}",
        json={
            "specialty": "Dermatología",
            "license_number": "LIC010",
            "phone": "61111111"
        }
    )

    assert response.status_code == 200


def test_update_veterinarian_not_found(client):
    response = client.put(
        "/admin/veterinarians/9999",
        json={
            "specialty": "Cirugía",
            "license_number": "LIC999",
            "phone": "60000000"
        }
    )

    assert response.status_code == 404


def test_update_veterinarian_duplicate_license(client):
    first = create_vet(client)
    second = create_vet(
        client,
        email="vet2@test.com",
        license_number="LIC002"
    )

    first_id = first.json()["veterinarian"]["id"]
    second_license = second.json()["veterinarian"]["license_number"]

    response = client.put(
        f"/admin/veterinarians/{first_id}",
        json={
            "specialty": "Cirugía",
            "license_number": second_license,
            "phone": "60000000"
        }
    )

    assert response.status_code == 409


# ==========================================
# CONSULTA DE USUARIOS
# ==========================================

def test_get_users(client, db):
    insert_user(
        db,
        "Propietario Prueba",
        "owner@test.com"
    )

    response = client.get("/admin/users")

    assert response.status_code == 200
    assert response.json()["total"] == 2


def test_get_user_success(client, db):
    user_id = insert_user(
        db,
        "Propietario Prueba",
        "owner@test.com"
    )

    response = client.get(
        f"/admin/users/{user_id}"
    )

    assert response.status_code == 200
    assert response.json()["email"] == "owner@test.com"


def test_get_user_not_found(client):
    response = client.get("/admin/users/9999")

    assert response.status_code == 404


# ==========================================
# GESTIÓN DE ROLES
# ==========================================

def test_update_own_role_forbidden(client):
    response = client.patch(
        "/admin/users/1/role",
        json={"role": "propietario"}
    )

    assert response.status_code == 400


def test_update_role_requires_veterinarian_profile(client, db):
    user_id = insert_user(
        db,
        "Usuario Prueba",
        "user@test.com"
    )

    response = client.patch(
        f"/admin/users/{user_id}/role",
        json={"role": "veterinario"}
    )

    assert response.status_code == 400


def test_update_role_success(client, db):
    user_id = insert_user(
        db,
        "Usuario Prueba",
        "user@test.com"
    )

    response = client.patch(
        f"/admin/users/{user_id}/role",
        json={"role": "administrador"}
    )

    assert response.status_code == 200
    assert response.json()["new_role"] == "administrador"


# ==========================================
# ACTIVAR Y DESACTIVAR USUARIOS
# ==========================================

def test_cannot_deactivate_own_account(client):
    response = client.patch(
        "/admin/users/1/status",
        json={"active": False}
    )

    assert response.status_code == 400


def test_deactivate_user_success(client, db):
    user_id = insert_user(
        db,
        "Usuario Prueba",
        "user@test.com"
    )

    response = client.patch(
        f"/admin/users/{user_id}/status",
        json={"active": False}
    )

    assert response.status_code == 200
    assert response.json()["active"] is False


def test_activate_user_success(client, db):
    user_id = insert_user(
        db,
        "Usuario Prueba",
        "user@test.com"
    )

    connection = db()
    connection.execute(
        "UPDATE users SET active = 0 WHERE id = ?",
        (user_id,)
    )
    connection.commit()
    connection.close()

    response = client.patch(
        f"/admin/users/{user_id}/status",
        json={"active": True}
    )

    assert response.status_code == 200
    assert response.json()["active"] is True


def test_update_status_user_not_found(client):
    response = client.patch(
        "/admin/users/9999/status",
        json={"active": False}
    )

    assert response.status_code == 404


# ==========================================
# CONTROL DE PERMISOS
# ==========================================

def test_non_admin_cannot_access_admin(client):
    app.dependency_overrides[get_current_user] = lambda: {
        "id": 2,
        "full_name": "Usuario",
        "email": "user@test.com",
        "role": "propietario",
        "active": 1
    }

    response = client.get("/admin/users")

    assert response.status_code == 403

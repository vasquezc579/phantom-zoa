
import pytest

from fastapi.testclient import TestClient

from app.main import app
from app import database, auth
from app.security import hash_password


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DATABASE_PATH",
        tmp_path / "test_phantom.db"
    )

    monkeypatch.setenv(
        "PHANTOM_SECRET_KEY",
        "clave_de_prueba_segura_de_32_caracteres"
    )

    database.initialize_database()

    monkeypatch.setattr(
        auth,
        "get_connection",
        database.get_connection
    )

    return TestClient(app)


def test_register_success(client):
    response = client.post(
        "/auth/register",
        json={
            "full_name": "Carlos Prueba",
            "email": "carlos@test.com",
            "password": "ClaveSegura123!"
        }
    )

    assert response.status_code == 201
    assert response.json()["role"] == "propietario"


def test_register_duplicate_email(client):
    data = {
        "full_name": "Carlos Prueba",
        "email": "carlos@test.com",
        "password": "ClaveSegura123!"
    }

    client.post("/auth/register", json=data)

    response = client.post("/auth/register", json=data)

    assert response.status_code == 409


def test_register_invalid_email(client):
    response = client.post(
        "/auth/register",
        json={
            "full_name": "Carlos Prueba",
            "email": "correo_invalido",
            "password": "ClaveSegura123!"
        }
    )

    assert response.status_code == 422


def test_register_password_with_spaces(client):
    response = client.post(
        "/auth/register",
        json={
            "full_name": "Carlos Prueba",
            "email": "carlos@test.com",
            "password": " ClaveSegura123! "
        }
    )

    assert response.status_code == 422


def test_login_success(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Carlos Prueba",
            "email": "carlos@test.com",
            "password": "ClaveSegura123!"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "carlos@test.com",
            "password": "ClaveSegura123!"
        }
    )

    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert "access_token" in response.json()


def test_login_wrong_password(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Carlos Prueba",
            "email": "carlos@test.com",
            "password": "ClaveSegura123!"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "carlos@test.com",
            "password": "ClaveIncorrecta123!"
        }
    )

    assert response.status_code == 401


def test_login_inactive_user(client):
    connection = database.get_connection()

    connection.execute(
        """
        INSERT INTO users
        (full_name, email, password_hash, role, active)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            "Usuario Inactivo",
            "inactivo@test.com",
            hash_password("ClaveSegura123!"),
            "propietario",
            0
        )
    )

    connection.commit()
    connection.close()

    response = client.post(
        "/auth/login",
        data={
            "username": "inactivo@test.com",
            "password": "ClaveSegura123!"
        }
    )

    assert response.status_code == 403


def test_profile_without_token(client):
    response = client.get("/auth/me")

    assert response.status_code == 401


def test_profile_with_token(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Carlos Prueba",
            "email": "carlos@test.com",
            "password": "ClaveSegura123!"
        }
    )

    login = client.post(
        "/auth/login",
        data={
            "username": "carlos@test.com",
            "password": "ClaveSegura123!"
        }
    )

    token = login.json()["access_token"]

    response = client.get(
        "/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["email"] == "carlos@test.com"

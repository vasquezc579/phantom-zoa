
import pytest
from datetime import date
from fastapi.testclient import TestClient

from app.main import app
from app.auth import get_current_user
from app import database


# =====================================================
# FIXTURES
# =====================================================

@pytest.fixture
def db(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DATABASE_PATH",
        tmp_path / "test_pets.db"
    )

    database.initialize_database()

    yield database.get_connection


def create_user(db, name, email, role="propietario"):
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


@pytest.fixture
def owner_id(db):
    return create_user(
        db,
        "Propietario Prueba",
        "owner@test.com"
    )


@pytest.fixture
def client(db, owner_id):
    app.dependency_overrides[get_current_user] = lambda: {
        "id": owner_id,
        "full_name": "Propietario Prueba",
        "email": "owner@test.com",
        "role": "propietario",
        "active": 1
    }

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.pop(get_current_user, None)


def insert_pet(
    db,
    owner_id,
    name="Firulais",
    species="Perro",
    breed="Labrador",
    birth_date="2022-01-15"
):
    connection = db()

    cursor = connection.execute(
        """
        INSERT INTO pets (
            owner_id, name, species, breed, birth_date
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (owner_id, name, species, breed, birth_date)
    )

    pet_id = cursor.lastrowid
    connection.commit()
    connection.close()

    return pet_id


# =====================================================
# REGISTRO DE MASCOTAS
# =====================================================

def test_register_pet_success(client):
    response = client.post(
        "/pets/",
        json={
            "name": "Max",
            "species": "Perro",
            "breed": "Pastor Alemán",
            "birth_date": "2022-05-10"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Max"
    assert response.json()["pet_id"] > 0


def test_register_pet_without_optional_fields(client):
    response = client.post(
        "/pets/",
        json={
            "name": "Michi",
            "species": "Gato"
        }
    )

    assert response.status_code == 201


def test_register_pet_trims_spaces(client):
    response = client.post(
        "/pets/",
        json={
            "name": "  Max  ",
            "species": "  Perro  ",
            "breed": "  Labrador  "
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Max"


def test_register_pet_empty_name(client):
    response = client.post(
        "/pets/",
        json={
            "name": "   ",
            "species": "Perro"
        }
    )

    assert response.status_code == 422


def test_register_pet_empty_species(client):
    response = client.post(
        "/pets/",
        json={
            "name": "Max",
            "species": "   "
        }
    )

    assert response.status_code == 422


def test_register_pet_invalid_name(client):
    response = client.post(
        "/pets/",
        json={
            "name": "",
            "species": "Perro"
        }
    )

    assert response.status_code == 422


def test_register_pet_invalid_species(client):
    response = client.post(
        "/pets/",
        json={
            "name": "Max",
            "species": "P"
        }
    )

    assert response.status_code == 422


# =====================================================
# LISTAR MASCOTAS
# =====================================================

def test_get_my_pets_success(client, db, owner_id):
    insert_pet(db, owner_id, "Max")
    insert_pet(db, owner_id, "Luna")

    response = client.get("/pets/my-pets")

    assert response.status_code == 200
    assert response.json()["total"] == 2
    assert len(response.json()["pets"]) == 2


def test_get_my_pets_empty(client):
    response = client.get("/pets/my-pets")

    assert response.status_code == 200
    assert response.json()["total"] == 0
    assert response.json()["pets"] == []


def test_get_my_pets_only_owner(client, db, owner_id):
    other_owner = create_user(
        db,
        "Otro Propietario",
        "other@test.com"
    )

    insert_pet(db, owner_id, "Max")
    insert_pet(db, other_owner, "Luna")

    response = client.get("/pets/my-pets")

    assert response.status_code == 200
    assert response.json()["total"] == 1
    assert response.json()["pets"][0]["name"] == "Max"


# =====================================================
# CONSULTAR MASCOTA
# =====================================================

def test_get_pet_success(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    response = client.get(f"/pets/{pet_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Firulais"
    assert response.json()["species"] == "Perro"


def test_get_pet_not_found(client):
    response = client.get("/pets/9999")

    assert response.status_code == 404


def test_get_pet_foreign_owner(client, db):
    other_owner = create_user(
        db,
        "Otro Propietario",
        "foreign@test.com"
    )

    pet_id = insert_pet(db, other_owner)

    response = client.get(f"/pets/{pet_id}")

    assert response.status_code == 404


# =====================================================
# ACTUALIZAR MASCOTA
# =====================================================

def test_update_pet_success(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    response = client.put(
        f"/pets/{pet_id}",
        json={
            "name": "Max Actualizado",
            "species": "Perro",
            "breed": "Golden Retriever",
            "birth_date": "2021-06-15"
        }
    )

    assert response.status_code == 200
    assert response.json()["pet"]["name"] == "Max Actualizado"
    assert response.json()["pet"]["breed"] == "Golden Retriever"


def test_update_pet_partial(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    response = client.put(
        f"/pets/{pet_id}",
        json={
            "name": "Nuevo Nombre"
        }
    )

    assert response.status_code == 200
    assert response.json()["pet"]["name"] == "Nuevo Nombre"
    assert response.json()["pet"]["species"] == "Perro"


def test_update_pet_not_found(client):
    response = client.put(
        "/pets/9999",
        json={"name": "Max"}
    )

    assert response.status_code == 404


def test_update_pet_foreign_owner(client, db):
    other_owner = create_user(
        db,
        "Otro Propietario",
        "foreign2@test.com"
    )

    pet_id = insert_pet(db, other_owner)

    response = client.put(
        f"/pets/{pet_id}",
        json={"name": "Intento de cambio"}
    )

    assert response.status_code == 404


def test_update_pet_without_fields(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    response = client.put(
        f"/pets/{pet_id}",
        json={}
    )

    assert response.status_code == 422


def test_update_pet_empty_name(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    response = client.put(
        f"/pets/{pet_id}",
        json={"name": "   "}
    )

    assert response.status_code == 422


def test_update_pet_null_name(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    response = client.put(
        f"/pets/{pet_id}",
        json={"name": None}
    )

    assert response.status_code == 422


def test_update_pet_empty_species(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    response = client.put(
        f"/pets/{pet_id}",
        json={"species": "   "}
    )

    assert response.status_code == 422


def test_update_pet_null_species(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    response = client.put(
        f"/pets/{pet_id}",
        json={"species": None}
    )

    assert response.status_code == 422


def test_update_pet_empty_breed(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    response = client.put(
        f"/pets/{pet_id}",
        json={"breed": "   "}
    )

    assert response.status_code == 200
    assert response.json()["pet"]["breed"] is None


def test_update_pet_clear_optional_fields(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    response = client.put(
        f"/pets/{pet_id}",
        json={
            "breed": None,
            "birth_date": None
        }
    )

    assert response.status_code == 200
    assert response.json()["pet"]["breed"] is None
    assert response.json()["pet"]["birth_date"] is None


# =====================================================
# ELIMINAR MASCOTA
# =====================================================

def test_delete_pet_success(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    response = client.delete(f"/pets/{pet_id}")

    assert response.status_code == 200
    assert response.json()["pet_id"] == pet_id

    connection = db()

    pet = connection.execute(
        "SELECT id FROM pets WHERE id = ?",
        (pet_id,)
    ).fetchone()

    connection.close()

    assert pet is None


def test_delete_pet_not_found(client):
    response = client.delete("/pets/9999")

    assert response.status_code == 404


def test_delete_pet_foreign_owner(client, db):
    other_owner = create_user(
        db,
        "Otro Propietario",
        "foreign3@test.com"
    )

    pet_id = insert_pet(db, other_owner)

    response = client.delete(f"/pets/{pet_id}")

    assert response.status_code == 404


def test_delete_pet_with_appointment(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    connection = db()

    connection.execute(
        """
        INSERT INTO appointments (
            pet_id,
            appointment_date,
            reason
        )
        VALUES (?, ?, ?)
        """,
        (
            pet_id,
            "2030-01-15T10:00:00",
            "Consulta veterinaria"
        )
    )

    connection.commit()
    connection.close()

    response = client.delete(f"/pets/{pet_id}")

    assert response.status_code == 409


def test_delete_pet_with_medical_record(client, db, owner_id):
    pet_id = insert_pet(db, owner_id)

    veterinarian_id = create_user(
        db,
        "Veterinario Prueba",
        "vet-pets@test.com",
        "veterinario"
    )

    connection = db()

    connection.execute(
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
            pet_id,
            veterinarian_id,
            "Consulta de prueba",
            "Tratamiento de prueba"
        )
    )

    connection.commit()
    connection.close()

    response = client.delete(f"/pets/{pet_id}")

    assert response.status_code == 409


# =====================================================
# CONTROL DE PERMISOS
# =====================================================

@pytest.mark.parametrize(
    "method,path,data",
    [
        ("post", "/pets/", {
            "name": "Max",
            "species": "Perro"
        }),
        ("get", "/pets/my-pets", None),
        ("get", "/pets/1", None),
        ("put", "/pets/1", {
            "name": "Max"
        }),
        ("delete", "/pets/1", None)
    ]
)
def test_non_owner_cannot_manage_pets(
    client,
    db,
    method,
    path,
    data
):
    admin_id = create_user(
        db,
        "Administrador",
        "admin-pets@test.com",
        "administrador"
    )

    app.dependency_overrides[get_current_user] = lambda: {
        "id": admin_id,
        "full_name": "Administrador",
        "email": "admin-pets@test.com",
        "role": "administrador",
        "active": 1
    }

    response = getattr(client, method)(
        path,
        json=data
    ) if data is not None else getattr(client, method)(path)

    assert response.status_code == 403

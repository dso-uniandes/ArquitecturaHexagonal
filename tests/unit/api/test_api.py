import json
import os
import tempfile

import pytest

from aeroalpes.api import create_app, importar_modelos_alchemy

db_dir = os.path.abspath(os.path.dirname(__file__))
unique_db_path = None
unique_db_fd = 0

@pytest.fixture
def app():
    """Create and configure a new app instance for each test."""
    
    global unique_db_path, unique_db_fd
    if unique_db_path is None:
        # create a temporary file to isolate the database for each test
        db_fd, db_path = tempfile.mkstemp(dir = db_dir, suffix = ".db")
        unique_db_path = db_path
        unique_db_fd = db_fd
    # create the app with common test config
    app = create_app({"TESTING": True, "DATABASE": unique_db_path})

    # create the database and load test data
    with app.app_context():
        from aeroalpes.config.db import db

        importar_modelos_alchemy()
        db.create_all()

    yield app

@pytest.fixture
def client(app):
    """A test client for the app."""
    return app.test_client()

@pytest.fixture
def runner(app):
    """A test runner for the app's Click commands."""
    return app.test_cli_runner()

@pytest.fixture(scope="session", autouse=True)
def only_teardown():
    print("this is setup")
    yield
    print("this is teardown")
    # close and remove the temporary database
    os.close(unique_db_fd)
    os.unlink(unique_db_path)

def test_servidor_levanta(client):

    # Dado un cliente a endpoint health
    rv = client.get('/health')

    # Devuelve estados the UP el servidor
    assert rv.data is not None
    assert rv.status_code == 200

    response = json.loads(rv.data)

    assert response['status'] == 'up'

def reserva_correcta():
    return {
    "itinerarios": [
        {
            "odos": [
                {
                    "segmentos": [
                        {
                            "legs": [
                                {
                                    "fecha_salida": "2022-11-22T13:11:00Z",
                                    "fecha_llegada": "2022-11-22T15:11:00Z",
                                    "destino": {
                                        "codigo": "JFK",
                                        "nombre": "John F. Kennedy International Airport"
                                    },
                                    "origen": {
                                        "codigo": "BOG",
                                        "nombre": "El Dorado - Bogotá International Airport (BOG)"
                                    }

                                },
                                {
                                    "fecha_salida": "2022-11-22T16:00:00Z",
                                    "fecha_llegada": "2022-11-22T23:55:00Z",
                                    "destino": {
                                        "codigo": "LAX",
                                        "nombre": "Aeropuerto Internacional de Los Ángeles (Los Angeles International Airport)"
                                    },
                                    "origen": {
                                        "codigo": "JFK",
                                        "nombre": "El Dorado - Bogotá International Airport (BOG)"
                                    }

                                }
                            ]
                        }
                    ]
                }

            ]
        }
    ]
}

def test_reservar_vuelo(client):
    rv = client.post('/vuelos/reserva', data=json.dumps(reserva_correcta()), content_type='application/json')
    response = rv.json
    assert rv is not None
    assert rv.status_code == 200
    assert len(response["itinerarios"]) == 0

def test_reservar_vuelo_error_informacion_duplicada(client):
    rv = client.post('/vuelos/reserva', data=json.dumps(reserva_correcta()), content_type='application/json')
    assert rv is not None
    assert rv.status_code == 500


def usuario_natural_correcto():
    return {
        "nombres": "Ana",
        "apellidos": "Gomez",
        "email_address": "ana.gomez",
        "email_dominio": "example.com",
        "cedula_numero": 1234567890,
        "ciudad": {
            "codigo": "BOG",
            "nombre": "Bogota",
            "pais": {"codigo": "CO", "nombre": "Colombia"},
        },
        "fecha_nacimiento": "1990-01-01",
    }


def metodo_pago_correcto():
    return {
        "tipo": "TARJETA_CREDITO",
        "nombre": "Mi Visa",
        "token_seguridad": "tok-abc",
        "datos_ofuscados": "**** 1234",
    }


def test_registrar_usuario_natural(client):
    rv = client.post(
        "/cliente/usuario",
        data=json.dumps(usuario_natural_correcto()),
        content_type="application/json",
    )
    response = rv.get_json()

    assert rv.status_code == 200
    assert response["nombres"] == "Ana"
    assert response["apellidos"] == "Gomez"
    assert response["id"]


def test_registrar_usuario_email_duplicado(client):
    rv = client.post(
        "/cliente/usuario",
        data=json.dumps(usuario_natural_correcto()),
        content_type="application/json",
    )

    assert rv.status_code == 400
    assert "correo electrónico" in rv.get_json()["error"]


def test_registrar_usuario_nombre_invalido(client):
    payload = usuario_natural_correcto()
    payload["nombres"] = "Ana123"
    payload["email_address"] = "ana.invalida"

    rv = client.post(
        "/cliente/usuario",
        data=json.dumps(payload),
        content_type="application/json",
    )

    assert rv.status_code == 400
    assert "nombre" in rv.get_json()["error"].lower()


def test_ciclo_metodo_pago(client):
    usuario = usuario_natural_correcto()
    usuario["email_address"] = "ana.metodos"

    rv = client.post(
        "/cliente/usuario",
        data=json.dumps(usuario),
        content_type="application/json",
    )
    usuario_id = rv.get_json()["id"]

    rv = client.post(
        f"/cliente/usuario/{usuario_id}/metodos-pago",
        data=json.dumps(metodo_pago_correcto()),
        content_type="application/json",
    )
    assert rv.status_code == 200
    assert len(rv.get_json()["metodos_pago"]) == 1

    rv = client.put(
        f"/cliente/usuario/{usuario_id}/metodos-pago/tok-abc",
        data=json.dumps({"nombre": "Visa Personal"}),
        content_type="application/json",
    )
    assert rv.status_code == 200
    assert rv.get_json()["metodos_pago"][0]["nombre"] == "Visa Personal"

    rv = client.delete(f"/cliente/usuario/{usuario_id}/metodos-pago/tok-abc")
    assert rv.status_code == 200
    assert rv.get_json()["metodos_pago"] == []


def test_metodo_pago_duplicado_y_eliminacion_inexistente(client):
    usuario = usuario_natural_correcto()
    usuario["email_address"] = "ana.excepciones"

    rv = client.post(
        "/cliente/usuario",
        data=json.dumps(usuario),
        content_type="application/json",
    )
    usuario_id = rv.get_json()["id"]

    client.post(
        f"/cliente/usuario/{usuario_id}/metodos-pago",
        data=json.dumps(metodo_pago_correcto()),
        content_type="application/json",
    )

    rv = client.post(
        f"/cliente/usuario/{usuario_id}/metodos-pago",
        data=json.dumps(metodo_pago_correcto()),
        content_type="application/json",
    )
    assert rv.status_code == 400
    assert "mismo token" in rv.get_json()["error"]

    rv = client.delete(f"/cliente/usuario/{usuario_id}/metodos-pago/no-existe")
    assert rv.status_code == 400
    assert "no existe" in rv.get_json()["error"].lower()
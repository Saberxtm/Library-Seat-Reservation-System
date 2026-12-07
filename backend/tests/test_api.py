import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

from database import Base
from models import Seat
from main import app

import repository


@pytest.fixture
def client(tmp_path, monkeypatch):

    engine = create_engine(
        f"sqlite:///{tmp_path / 'api_test.db'}",
        connect_args={"check_same_thread": False}
    )

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(engine)

    TestSession = sessionmaker(bind=engine)

    monkeypatch.setattr(
        repository, "SessionLocal", TestSession
    )

    with TestSession() as db:
        db.add(Seat(id=1, number=101))
        db.commit()

    with TestClient(app) as test_client:
        yield test_client

    engine.dispose()


def test_frontend_available(client):

    response = client.get("/")

    assert response.status_code == 200
    assert "SDU Library" in response.text


def test_get_seats(client):

    response = client.get("/seats")

    assert response.status_code == 200

    assert response.json()["seats"] == [
        {"id": 1, "number": 101}
    ]


def test_create_reservation_api(client):

    response = client.post("/reservations", json={
        "student_id": 12345,
        "seat_id": 1,
        "date": "2026-12-20",
        "time": "10:00"
    })

    assert response.status_code == 201

    reservations = client.get("/reservations").json()

    assert len(reservations["reservations"]) == 1

    notifications = client.get("/notifications").json()

    assert len(notifications["notifications"]) == 1


def test_duplicate_reservation_api(client):

    reservation = {
        "student_id": 12345,
        "seat_id": 1,
        "date": "2026-12-20",
        "time": "10:00"
    }

    first = client.post("/reservations", json=reservation)

    second = client.post("/reservations", json=reservation)

    assert first.status_code == 201
    assert second.status_code == 409


def test_invalid_seat_api(client):

    response = client.post("/reservations", json={
        "student_id": 12345,
        "seat_id": 999,
        "date": "2026-12-20",
        "time": "10:00"
    })

    assert response.status_code == 404


def test_invalid_student_id_api(client):

    response = client.post("/reservations", json={
        "student_id": -123,
        "seat_id": 1,
        "date": "2026-12-20",
        "time": "10:00"
    })

    assert response.status_code == 422


def test_invalid_date_api(client):

    response = client.post("/reservations", json={
        "student_id": 12345,
        "seat_id": 1,
        "date": "wrong-date",
        "time": "10:00"
    })

    assert response.status_code == 422


def test_invalid_time_api(client):

    response = client.post("/reservations", json={
        "student_id": 12345,
        "seat_id": 1,
        "date": "2026-12-20",
        "time": "99:99"
    })

    assert response.status_code == 422


def test_cancel_reservation_api(client):

    response = client.post("/reservations", json={
        "student_id": 12345,
        "seat_id": 1,
        "date": "2026-12-20",
        "time": "10:00"
    })

    assert response.status_code == 201

    reservation_id = response.json()["reservation"]["id"]

    cancelled = client.delete(
        f"/reservations/{reservation_id}"
    )

    assert cancelled.status_code == 200

    reservations = client.get("/reservations").json()

    assert len(reservations["reservations"]) == 0

    notifications = client.get("/notifications").json()

    assert len(notifications["cancellations"]) == 1
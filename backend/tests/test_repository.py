import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

from database import Base
from models import Seat
from repository import ReservationRepository

import repository


@pytest.fixture
def repo(tmp_path, monkeypatch):

    engine = create_engine(
        f"sqlite:///{tmp_path / 'test.db'}"
    )

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(engine)

    TestSession = sessionmaker(bind=engine)

    with TestSession() as db:
        db.add(Seat(id=1, number=101))
        db.commit()

    monkeypatch.setattr(
        repository, "SessionLocal", TestSession
    )

    yield ReservationRepository()

    engine.dispose()


def test_database_persistence(repo):

    reservation = {
        "student_id": 123,
        "seat_id": 1,
        "date": "2026-12-01",
        "time": "10:00"
    }

    saved = repo.save(reservation)

    reservations = repo.get_all()

    assert len(reservations) == 1
    assert reservations[0] == saved


def test_database_duplicate_booking(repo):

    reservation = {
        "student_id": 123,
        "seat_id": 1,
        "date": "2026-12-01",
        "time": "10:00"
    }

    repo.save(reservation)

    with pytest.raises(
        ValueError,
        match="Seat is already reserved"
    ):
        repo.save(reservation)

    assert len(repo.get_all()) == 1


def test_database_cancellation(repo):

    reservation = {
        "student_id": 123,
        "seat_id": 1,
        "date": "2026-12-01",
        "time": "10:00"
    }

    saved = repo.save(reservation)

    deleted = repo.delete(saved["id"])

    assert deleted["id"] == saved["id"]
    assert len(repo.get_all()) == 0


def test_database_student_double_booking(repo):

    with repository.SessionLocal() as db:
        db.add(Seat(id=2, number=102))
        db.commit()

    repo.save({
        "student_id": 123,
        "seat_id": 1,
        "date": "2026-12-01",
        "time": "10:00"
    })

    with pytest.raises(
        ValueError,
        match="Student already has a reservation at this time"
    ):
        repo.save({
            "student_id": 123,
            "seat_id": 2,
            "date": "2026-12-01",
            "time": "10:00"
        })

    assert len(repo.get_all()) == 1


def test_database_cancel_missing_reservation(repo):

    with pytest.raises(ValueError, match="Reservation not found"):
        repo.delete(999)

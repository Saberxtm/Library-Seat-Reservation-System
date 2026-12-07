from datetime import datetime, timezone

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database import Base
from models import Seat

from repository import (
    ReservationRepository,
    NotificationRepository
)

from consumers import NotificationConsumer
from events import ReservationCreated

import repository


def test_reservation_survives_restart(tmp_path, monkeypatch):

    database_url = f"sqlite:///{tmp_path / 'restart.db'}"

    engine = create_engine(database_url)

    Base.metadata.create_all(engine)

    TestSession = sessionmaker(bind=engine)

    monkeypatch.setattr(
        repository, "SessionLocal", TestSession
    )

    with TestSession() as db:
        db.add(Seat(id=1, number=101))
        db.commit()

    repo = ReservationRepository()

    saved = repo.save({
        "student_id": 12345,
        "seat_id": 1,
        "date": "2026-12-15",
        "time": "10:00"
    })

    # Close original database connections
    engine.dispose()

    # Simulate application restart
    new_engine = create_engine(database_url)

    NewSession = sessionmaker(bind=new_engine)

    monkeypatch.setattr(
        repository, "SessionLocal", NewSession
    )

    new_repo = ReservationRepository()

    assert new_repo.get_all() == [saved]

    new_engine.dispose()


def test_notification_survives_restart(tmp_path, monkeypatch):

    database_url = f"sqlite:///{tmp_path / 'events.db'}"

    engine = create_engine(database_url)

    Base.metadata.create_all(engine)

    TestSession = sessionmaker(bind=engine)

    monkeypatch.setattr(
        repository, "SessionLocal", TestSession
    )

    event = ReservationCreated(
        eventId="persistent-event-001",
        reservationId=1,
        studentId=12345,
        occurredAt=datetime.now(timezone.utc)
    )

    consumer = NotificationConsumer(
        NotificationRepository()
    )

    consumer.handle(event)

    # Close original database connections
    engine.dispose()

    # Simulate application restart
    new_engine = create_engine(database_url)

    NewSession = sessionmaker(bind=new_engine)

    monkeypatch.setattr(
        repository, "SessionLocal", NewSession
    )

    new_repository = NotificationRepository()

    new_consumer = NotificationConsumer(
        new_repository
    )

    # Deliver the same event again
    new_consumer.handle(event)

    notifications = new_repository.get_all("created")

    assert len(notifications) == 1

    assert notifications[0]["studentId"] == 12345

    new_engine.dispose()
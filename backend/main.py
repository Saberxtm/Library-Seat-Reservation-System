from pathlib import Path
from datetime import date, time, datetime

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, field_validator, model_validator

from repository import (
    ReservationRepository,
    SeatRepository,
    NotificationRepository
)

from services import ReservationService

from exceptions import (
    SeatNotFound,
    SeatAlreadyReserved,
    StudentAlreadyBooked,
    ReservationNotFound
)

from events import (
    EventBus,
    ReservationCreated,
    ReservationCancelled
)

from consumers import (
    NotificationConsumer,
    CancellationConsumer
)


app = FastAPI(
    title="Library Seat Reservation System"
)


# Frontend configuration

FRONTEND_DIR = Path(__file__).resolve().parent / "frontend"

app.mount(
    "/static",
    StaticFiles(directory=str(FRONTEND_DIR)),
    name="static"
)


# Database repositories

repository = ReservationRepository()
seat_repository = SeatRepository()
notification_repository = NotificationRepository()


# Event-driven communication

event_bus = EventBus()

notification_consumer = NotificationConsumer(
    notification_repository
)

cancellation_consumer = CancellationConsumer(
    notification_repository
)

event_bus.subscribe(
    notification_consumer,
    ReservationCreated
)

event_bus.subscribe(
    cancellation_consumer,
    ReservationCancelled
)

service = ReservationService(repository, event_bus)


# Request validation

OPENING_HOUR = 8
LAST_SLOT_HOUR = 20


class Reservation(BaseModel):
    student_id: int = Field(gt=0)
    seat_id: int = Field(gt=0)
    date: date
    time: time

    @field_validator("date")
    @classmethod
    def date_not_in_past(cls, value):
        if value < date.today():
            raise ValueError("Reservation date cannot be in the past")
        return value

    @field_validator("time")
    @classmethod
    def time_is_valid_slot(cls, value):
        if (
            value.minute != 0
            or value.second != 0
            or value.microsecond != 0
            or not OPENING_HOUR <= value.hour <= LAST_SLOT_HOUR
        ):
            raise ValueError(
                "Reservation time must be a full hour "
                "between 08:00 and 20:00"
            )
        return value

    @model_validator(mode="after")
    def slot_not_started(self):
        now = datetime.now()

        if self.date == now.date() and self.time.hour < now.hour:
            raise ValueError("This time slot has already passed")

        return self


# Frontend endpoint

@app.get("/")
def home():
    return FileResponse(
        FRONTEND_DIR / "index.html"
    )


# Retrieve library seats

@app.get("/seats")
def get_seats():
    return {
        "seats": seat_repository.get_all()
    }


# Create reservation

@app.post("/reservations", status_code=201)
def create_reservation(reservation: Reservation):

    try:
        reservation_data = reservation.model_dump()

        reservation_data["date"] = (
            reservation.date.isoformat()
        )

        reservation_data["time"] = (
            reservation.time.strftime("%H:%M")
        )

        result = service.create(
            reservation_data,
            seat_repository.get_all()
        )

        return {
            "message": "Reservation created successfully",
            "reservation": result
        }

    except SeatNotFound as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except (SeatAlreadyReserved, StudentAlreadyBooked) as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )


# Retrieve reservations

@app.get("/reservations")
def get_reservations():
    return {
        "reservations": repository.get_all()
    }


# Retrieve persistent notifications

@app.get("/notifications")
def get_notifications():
    return {
        "notifications": notification_repository.get_all(
            "created"
        ),
        "cancellations": notification_repository.get_all(
            "cancelled"
        )
    }


# Cancel reservation

@app.delete("/reservations/{reservation_id}")
def cancel_reservation(reservation_id: int):

    try:
        result = service.cancel(reservation_id)

        return {
            "message": "Reservation cancelled successfully",
            "reservation": result
        }

    except ReservationNotFound as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
from pathlib import Path
from datetime import date, time

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from repository import (
    ReservationRepository,
    SeatRepository,
    NotificationRepository
)

from services import ReservationService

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

class Reservation(BaseModel):
    student_id: int = Field(gt=0)
    seat_id: int = Field(gt=0)
    date: date
    time: time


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

    except ValueError as error:

        if str(error) == "Seat not found":
            raise HTTPException(
                status_code=404,
                detail=str(error)
            )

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

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
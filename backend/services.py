from uuid import uuid4
from datetime import datetime, timezone
from events import (
    ReservationCreated,
    ReservationCancelled,
    EventBus
)
from exceptions import (
    SeatNotFound,
    SeatAlreadyReserved,
    StudentAlreadyBooked
)


class ReservationService:

    def __init__(self, repository, event_bus=None):
        self.repository = repository
        self.event_bus = event_bus or EventBus()

    def create(self, reservation, seats):

        if not any(
            seat["id"] == reservation["seat_id"] for seat in seats
        ):
            raise SeatNotFound()

        for existing in self.repository.get_all():
            same_slot = (
                existing["date"] == reservation["date"]
                and existing["time"] == reservation["time"]
            )

            if not same_slot:
                continue

            if existing["seat_id"] == reservation["seat_id"]:
                raise SeatAlreadyReserved()

            if existing["student_id"] == reservation["student_id"]:
                raise StudentAlreadyBooked()

        result = self.repository.save(reservation)

        event = ReservationCreated(
            eventId=str(uuid4()),
            reservationId=result["id"],
            studentId=reservation["student_id"],
            occurredAt=datetime.now(timezone.utc)
        )

        self.event_bus.publish(event)

        return result

    def cancel(self, reservation_id):

        result = self.repository.delete(reservation_id)

        event = ReservationCancelled(
            eventId=str(uuid4()),
            reservationId=result["id"],
            studentId=result["student_id"],
            occurredAt=datetime.now(timezone.utc)
        )

        self.event_bus.publish(event)

        return result
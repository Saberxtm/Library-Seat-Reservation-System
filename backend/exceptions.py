class ReservationError(ValueError):
    """Base class for reservation business-rule errors."""


class SeatNotFound(ReservationError):
    def __init__(self):
        super().__init__("Seat not found")


class SeatAlreadyReserved(ReservationError):
    def __init__(self):
        super().__init__("Seat is already reserved")


class StudentAlreadyBooked(ReservationError):
    def __init__(self):
        super().__init__(
            "Student already has a reservation at this time"
        )


class ReservationNotFound(ReservationError):
    def __init__(self):
        super().__init__("Reservation not found")

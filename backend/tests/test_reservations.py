import pytest
from services import ReservationService


# Fake repository for testing
class FakeRepository:
    def __init__(self):
        self.reservations = []

    def get_all(self):
        return self.reservations

    def save(self, reservation):
        saved = reservation.copy()
        saved["id"] = len(self.reservations) + 1
        self.reservations.append(saved)
        return saved


# Test 1: Successful reservation
def test_successful_reservation():
    repo = FakeRepository()
    service = ReservationService(repo)

    seats = [{"id": 1, "number": 101}]

    reservation = {
        "student_id": 123,
        "seat_id": 1,
        "date": "2026-11-12",
        "time": "10:00"
    }

    result = service.create(reservation, seats)

    assert result["seat_id"] == 1
    assert len(repo.get_all()) == 1


# Test 2: Invalid seat
def test_invalid_seat():
    repo = FakeRepository()
    service = ReservationService(repo)

    seats = [{"id": 1, "number": 101}]

    reservation = {
        "student_id": 123,
        "seat_id": 999,
        "date": "2026-11-12",
        "time": "10:00"
    }

    with pytest.raises(ValueError, match="Seat not found"):
        service.create(reservation, seats)

    assert len(repo.get_all()) == 0


# Test 3: Prevent double booking
def test_double_booking():
    repo = FakeRepository()
    service = ReservationService(repo)

    seats = [{"id": 1, "number": 101}]

    reservation = {
        "student_id": 123,
        "seat_id": 1,
        "date": "2026-11-12",
        "time": "10:00"
    }

    service.create(reservation.copy(), seats)

    with pytest.raises(ValueError, match="Seat is already reserved"):
        service.create(reservation.copy(), seats)

    assert len(repo.get_all()) == 1


# Test 4: A student cannot hold two seats in the same time slot
def test_student_double_booking():
    repo = FakeRepository()
    service = ReservationService(repo)

    seats = [{"id": 1, "number": 101}, {"id": 2, "number": 102}]

    reservation = {
        "student_id": 123,
        "seat_id": 1,
        "date": "2026-11-12",
        "time": "10:00"
    }

    service.create(reservation.copy(), seats)

    second = reservation.copy()
    second["seat_id"] = 2

    with pytest.raises(
        ValueError,
        match="Student already has a reservation at this time"
    ):
        service.create(second, seats)

    assert len(repo.get_all()) == 1

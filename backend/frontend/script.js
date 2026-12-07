let seats = [];
let reservations = [];
let notifications = [];
let selectedSeat = null;
let busy = false;

const studentInput = document.getElementById("studentId");
const dateInput = document.getElementById("date");
const timeInput = document.getElementById("time");
const reserveButton = document.getElementById("reserveButton");


// Configure date and time options

function localDateString(day) {
    return [
        day.getFullYear(),
        String(day.getMonth() + 1).padStart(2, "0"),
        String(day.getDate()).padStart(2, "0")
    ].join("-");
}

const localDate = localDateString(new Date());

dateInput.value = localDate;
dateInput.min = localDate;

for (let hour = 8; hour <= 20; hour++) {
    const time = String(hour).padStart(2, "0") + ":00";

    const option = document.createElement("option");
    option.value = time;
    option.textContent = time;

    timeInput.appendChild(option);
}


// Communicate with FastAPI

async function request(url, options = {}) {
    const response = await fetch(url, options);

    // Server errors (e.g. 500) may not return JSON
    const data = await response.json().catch(() => ({}));

    if (!response.ok) {
        throw new Error(describeError(data.detail, response.status));
    }

    return data;
}


// Turn a FastAPI error into a readable message

function describeError(detail, status) {
    if (typeof detail === "string") {
        return detail;
    }

    // 422 validation errors arrive as a list
    if (Array.isArray(detail) && detail.length > 0) {
        return detail
            .map(item => String(item.msg).replace(/^Value error, /, ""))
            .join(" ");
    }

    return "Request failed (HTTP " + status + ")";
}


// Disable time slots that have already passed today

function updateTimeOptions() {
    const now = new Date();
    const isToday = dateInput.value === localDateString(now);

    Array.from(timeInput.options).forEach(option => {
        const hour = Number(option.value.slice(0, 2));
        option.disabled = isToday && hour < now.getHours();
    });

    if (timeInput.selectedOptions[0]?.disabled) {
        const firstOpen = Array.from(timeInput.options)
            .find(option => !option.disabled);

        if (firstOpen) {
            timeInput.value = firstOpen.value;
        }
    }

    // Keep the reserve button off when no slot is left today
    timeInput.dataset.noSlots =
        Array.from(timeInput.options).every(o => o.disabled)
            ? "true" : "";
}


// Retrieve information from PostgreSQL through FastAPI

async function loadData() {
    const [seatData, reservationData, notificationData] =
        await Promise.all([
            request("/seats"),
            request("/reservations"),
            request("/notifications")
        ]);

    seats = seatData.seats;
    reservations = reservationData.reservations;

    notifications = [
        ...notificationData.notifications,
        ...notificationData.cancellations
    ];

    render();
}


// Check whether a seat is reserved

function isReserved(seatId) {
    return reservations.some(reservation =>
        reservation.seat_id === seatId &&
        reservation.date === dateInput.value &&
        reservation.time === timeInput.value
    );
}


// Display library seats

function renderSeats() {
    const grid = document.getElementById("seatGrid");
    grid.innerHTML = "";

    let reservedCount = 0;

    if (selectedSeat !== null && isReserved(selectedSeat)) {
        selectedSeat = null;
    }

    seats.forEach(seat => {
        const reserved = isReserved(seat.id);
        const button = document.createElement("button");

        button.className = "seat";

        if (reserved) {
            button.classList.add("reserved");
            button.disabled = true;
            reservedCount++;
        }

        if (selectedSeat === seat.id) {
            button.classList.add("selected");
        }

        const icon = document.createElement("span");
        icon.className = "seat-icon";
        icon.textContent = "🪑";

        const number = document.createElement("span");
        number.textContent = "Seat " + seat.number;

        const status = document.createElement("small");

        status.textContent = reserved
            ? "Reserved"
            : selectedSeat === seat.id
                ? "Selected"
                : "Available";

        button.append(icon, number, status);

        button.addEventListener("click", () => {
            selectedSeat = seat.id;
            renderSeats();
        });

        grid.appendChild(button);
    });

    document.getElementById("totalSeats").textContent =
        seats.length;

    document.getElementById("availableSeats").textContent =
        seats.length - reservedCount;

    document.getElementById("reservedSeats").textContent =
        reservedCount;

    const seat = seats.find(s => s.id === selectedSeat);

    document.getElementById("selectedSeatText").textContent =
        seat ? "Selected seat: " + seat.number
             : "No seat selected";

    reserveButton.disabled =
        busy || !seat || !studentInput.value ||
        !studentInput.checkValidity() ||
        !dateInput.value || !dateInput.checkValidity() ||
        timeInput.dataset.noSlots === "true";
}


// Display student's reservations

function renderReservations() {
    const list = document.getElementById("reservationList");
    list.innerHTML = "";

    if (!studentInput.value) {
        list.textContent = "Enter your student ID.";
        return;
    }

    const myReservations = reservations.filter(
        r => r.student_id === Number(studentInput.value)
    );

    if (myReservations.length === 0) {
        list.textContent = "You have no reservations.";
        return;
    }

    myReservations.forEach(reservation => {
        const seat = seats.find(
            s => s.id === reservation.seat_id
        );

        const record = document.createElement("div");
        record.className = "record";

        const details = document.createElement("div");

        const title = document.createElement("strong");
        title.textContent =
            "Seat " + (seat ? seat.number : reservation.seat_id);

        const dateTime = document.createElement("p");
        dateTime.textContent =
            reservation.date + " | " + reservation.time;

        details.append(title, dateTime);

        const button = document.createElement("button");
        button.className = "cancel";
        button.textContent = "Cancel";
        button.disabled = busy;

        button.addEventListener("click", () => {
            cancelReservation(reservation.id);
        });

        record.append(details, button);
        list.appendChild(record);
    });
}


// Display student's notifications

function renderNotifications() {
    const list = document.getElementById("notificationList");
    list.innerHTML = "";

    if (!studentInput.value) {
        list.textContent = "Enter your student ID.";
        return;
    }

    const myNotifications = notifications.filter(
        n => n.studentId === Number(studentInput.value)
    );

    if (myNotifications.length === 0) {
        list.textContent = "No notifications yet.";
        return;
    }

    myNotifications.forEach(notification => {
        const record = document.createElement("div");
        record.className = "record";

        const details = document.createElement("div");

        const message = document.createElement("strong");
        message.textContent = notification.message;

        const reference = document.createElement("p");
        reference.textContent =
            "Reservation #" + notification.reservationId;

        details.append(message, reference);
        record.appendChild(details);
        list.appendChild(record);
    });
}


// Display messages

function showMessage(message, success) {
    const element = document.getElementById("message");

    element.textContent = message;
    element.className = success ? "success" : "error";
}


// Create reservation

async function createReservation() {
    if (busy || reserveButton.disabled) return;

    busy = true;
    render();

    try {
        await request("/reservations", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                student_id: Number(studentInput.value),
                seat_id: selectedSeat,
                date: dateInput.value,
                time: timeInput.value
            })
        });

        selectedSeat = null;
        showMessage("Reservation created successfully!", true);

        await loadData();

    } catch (error) {
        showMessage(error.message, false);

        try {
            await loadData();
        } catch (_) {}

    } finally {
        busy = false;
        render();
    }
}


// Cancel reservation

async function cancelReservation(id) {
    if (busy) return;

    if (!confirm("Are you sure you want to cancel?")) {
        return;
    }

    busy = true;
    render();

    try {
        await request("/reservations/" + id, {
            method: "DELETE"
        });

        showMessage("Reservation cancelled successfully!", true);

        await loadData();

    } catch (error) {
        showMessage(error.message, false);

    } finally {
        busy = false;
        render();
    }
}


// Render all website sections

function render() {
    renderSeats();
    renderReservations();
    renderNotifications();
}


// Handle user interactions

studentInput.addEventListener("input", render);

dateInput.addEventListener("change", () => {
    selectedSeat = null;
    updateTimeOptions();
    renderSeats();
});

timeInput.addEventListener("change", () => {
    selectedSeat = null;
    renderSeats();
});

reserveButton.addEventListener("click", createReservation);


// Load data when website opens

updateTimeOptions();

loadData().catch(error => {
    showMessage("Could not load data: " + error.message, false);
});


// Refresh availability every 10 seconds

setInterval(() => {
    if (!busy) {
        updateTimeOptions();
        loadData().catch(error => {
            showMessage(error.message, false);
        });
    }
}, 10000);
class NotificationConsumer:

    def __init__(self, repository=None):
        self.repository = repository
        self.notifications = []
        self.processedEvents = set()

    def handle(self, event):

        if self.repository is not None:
            self.repository.save(
                event,
                "Your reservation is confirmed",
                "created"
            )
            return

        if event.eventId in self.processedEvents:
            return

        self.notifications.append({
            "studentId": event.studentId,
            "reservationId": event.reservationId,
            "message": "Your reservation is confirmed"
        })

        self.processedEvents.add(event.eventId)


class CancellationConsumer:

    def __init__(self, repository=None):
        self.repository = repository
        self.notifications = []
        self.processedEvents = set()

    def handle(self, event):

        if self.repository is not None:
            self.repository.save(
                event,
                "Your reservation is cancelled",
                "cancelled"
            )
            return

        if event.eventId in self.processedEvents:
            return

        self.notifications.append({
            "studentId": event.studentId,
            "reservationId": event.reservationId,
            "message": "Your reservation is cancelled"
        })

        self.processedEvents.add(event.eventId)
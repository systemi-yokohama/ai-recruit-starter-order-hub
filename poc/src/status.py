from enum import Enum


class Status(Enum):
    PENDING = "pending"
    FILED = "filed"
    SENT = "sent"
    CONFIRMED = "confirmed"
    ERRORED = "errored"
    UNCONFIRMED = "unconfirmed"

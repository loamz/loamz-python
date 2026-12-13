from enum import StrEnum


class SessionState(StrEnum):
    FAILED = "failed"
    IDLE = "idle"
    QUEUED = "queued"
    WAITING = "waiting"
    WORKING = "working"

    def __str__(self) -> str:
        return str(self.value)

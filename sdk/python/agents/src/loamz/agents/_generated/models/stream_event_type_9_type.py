from enum import StrEnum


class StreamEventType9Type(StrEnum):
    SESSION_CHANGED = "session.changed"

    def __str__(self) -> str:
        return str(self.value)

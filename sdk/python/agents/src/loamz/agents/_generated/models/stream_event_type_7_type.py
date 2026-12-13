from enum import StrEnum


class StreamEventType7Type(StrEnum):
    RUN_WAITING = "run.waiting"

    def __str__(self) -> str:
        return str(self.value)

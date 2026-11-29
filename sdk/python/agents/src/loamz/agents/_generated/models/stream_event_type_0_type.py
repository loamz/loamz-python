from enum import StrEnum


class StreamEventType0Type(StrEnum):
    RUN_STARTED = "run.started"

    def __str__(self) -> str:
        return str(self.value)

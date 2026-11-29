from enum import StrEnum


class ServingState(StrEnum):
    FAILED = "failed"
    READY = "ready"
    STARTING = "starting"
    STOPPED = "stopped"

    def __str__(self) -> str:
        return str(self.value)

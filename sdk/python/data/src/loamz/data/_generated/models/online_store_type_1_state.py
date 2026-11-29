from enum import StrEnum


class OnlineStoreType1State(StrEnum):
    READY = "ready"

    def __str__(self) -> str:
        return str(self.value)

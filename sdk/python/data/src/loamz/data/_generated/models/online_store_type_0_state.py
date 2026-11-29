from enum import StrEnum


class OnlineStoreType0State(StrEnum):
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)

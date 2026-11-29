from enum import StrEnum


class OnlineStoreType2State(StrEnum):
    UNREACHABLE = "unreachable"

    def __str__(self) -> str:
        return str(self.value)

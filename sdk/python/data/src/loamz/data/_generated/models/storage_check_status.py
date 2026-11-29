from enum import StrEnum


class StorageCheckStatus(StrEnum):
    DENIED = "denied"
    UNAVAILABLE = "unavailable"
    USABLE = "usable"

    def __str__(self) -> str:
        return str(self.value)

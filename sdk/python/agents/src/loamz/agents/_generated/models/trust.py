from enum import StrEnum


class Trust(StrEnum):
    COMMUNITY = "community"
    PUBLISHER = "publisher"
    VERIFIED = "verified"

    def __str__(self) -> str:
        return str(self.value)

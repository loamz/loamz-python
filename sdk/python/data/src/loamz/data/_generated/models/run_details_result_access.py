from enum import StrEnum


class RunDetailsResultAccess(StrEnum):
    AVAILABLE = "available"
    RESTRICTED = "restricted"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class NotifyConfigType1Kind(StrEnum):
    EMAIL = "email"

    def __str__(self) -> str:
        return str(self.value)

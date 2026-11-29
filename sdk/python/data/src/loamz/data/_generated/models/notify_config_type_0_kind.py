from enum import StrEnum


class NotifyConfigType0Kind(StrEnum):
    WEBHOOK = "webhook"

    def __str__(self) -> str:
        return str(self.value)

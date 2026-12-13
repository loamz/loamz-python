from enum import StrEnum


class SessionKindView(StrEnum):
    ALWAYS_ON = "always_on"
    CHAT = "chat"

    def __str__(self) -> str:
        return str(self.value)

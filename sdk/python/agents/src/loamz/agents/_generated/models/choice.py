from enum import StrEnum


class Choice(StrEnum):
    ALLOW = "allow"
    ASK = "ask"
    BLOCK = "block"

    def __str__(self) -> str:
        return str(self.value)

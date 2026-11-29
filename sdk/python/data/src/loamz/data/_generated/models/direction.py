from enum import StrEnum


class Direction(StrEnum):
    BOTH = "both"
    DOWN = "down"
    UP = "up"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class StepType0Kind(StrEnum):
    AGENT = "agent"

    def __str__(self) -> str:
        return str(self.value)

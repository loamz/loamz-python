from enum import StrEnum


class StepType1Kind(StrEnum):
    APPROVAL = "approval"

    def __str__(self) -> str:
        return str(self.value)

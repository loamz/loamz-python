from enum import StrEnum


class RunDetailsKind(StrEnum):
    JOB = "job"
    SQL = "sql"

    def __str__(self) -> str:
        return str(self.value)

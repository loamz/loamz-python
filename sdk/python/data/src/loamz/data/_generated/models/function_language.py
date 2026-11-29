from enum import StrEnum


class FunctionLanguage(StrEnum):
    PYTHON = "python"
    SQL = "sql"

    def __str__(self) -> str:
        return str(self.value)

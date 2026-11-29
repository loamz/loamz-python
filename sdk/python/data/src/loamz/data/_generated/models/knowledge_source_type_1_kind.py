from enum import StrEnum


class KnowledgeSourceType1Kind(StrEnum):
    TABLE = "table"

    def __str__(self) -> str:
        return str(self.value)

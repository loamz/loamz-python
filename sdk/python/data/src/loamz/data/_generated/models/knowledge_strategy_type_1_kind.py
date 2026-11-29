from enum import StrEnum


class KnowledgeStrategyType1Kind(StrEnum):
    TREE = "tree"

    def __str__(self) -> str:
        return str(self.value)

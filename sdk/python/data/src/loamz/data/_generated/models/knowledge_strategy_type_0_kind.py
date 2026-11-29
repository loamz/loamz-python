from enum import StrEnum


class KnowledgeStrategyType0Kind(StrEnum):
    HYBRID = "hybrid"

    def __str__(self) -> str:
        return str(self.value)

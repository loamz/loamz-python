from enum import StrEnum


class KnowledgeStrategyType2Kind(StrEnum):
    GRAPH = "graph"

    def __str__(self) -> str:
        return str(self.value)

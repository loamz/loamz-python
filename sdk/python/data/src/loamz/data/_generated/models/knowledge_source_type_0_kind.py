from enum import StrEnum


class KnowledgeSourceType0Kind(StrEnum):
    VOLUME = "volume"

    def __str__(self) -> str:
        return str(self.value)

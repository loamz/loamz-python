from enum import StrEnum


class KnowledgeRefreshMode(StrEnum):
    MANUAL = "manual"
    ON_CHANGE = "on_change"

    def __str__(self) -> str:
        return str(self.value)

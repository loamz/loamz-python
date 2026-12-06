from enum import StrEnum


class Kind(StrEnum):
    AGENT = "agent"
    CONNECTOR = "connector"
    PLUGIN = "plugin"
    SKILL = "skill"
    TOOL = "tool"

    def __str__(self) -> str:
        return str(self.value)

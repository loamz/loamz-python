from enum import StrEnum


class StreamEventType3Type(StrEnum):
    TOOL_FINISHED = "tool.finished"

    def __str__(self) -> str:
        return str(self.value)

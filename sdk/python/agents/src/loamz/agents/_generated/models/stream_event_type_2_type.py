from enum import StrEnum


class StreamEventType2Type(StrEnum):
    TOOL_STARTED = "tool.started"

    def __str__(self) -> str:
        return str(self.value)

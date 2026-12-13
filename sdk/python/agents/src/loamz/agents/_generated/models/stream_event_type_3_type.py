from enum import StrEnum


class StreamEventType3Type(StrEnum):
    MESSAGE_RESET = "message.reset"

    def __str__(self) -> str:
        return str(self.value)

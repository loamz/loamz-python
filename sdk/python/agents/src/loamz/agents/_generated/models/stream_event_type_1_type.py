from enum import StrEnum


class StreamEventType1Type(StrEnum):
    MESSAGE_DELTA = "message.delta"

    def __str__(self) -> str:
        return str(self.value)

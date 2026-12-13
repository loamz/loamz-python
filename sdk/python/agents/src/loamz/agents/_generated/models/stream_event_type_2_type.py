from enum import StrEnum


class StreamEventType2Type(StrEnum):
    MESSAGE_DELTA = "message.delta"

    def __str__(self) -> str:
        return str(self.value)

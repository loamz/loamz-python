from enum import StrEnum


class StreamEventType0Type(StrEnum):
    MESSAGE_TAKEN = "message.taken"

    def __str__(self) -> str:
        return str(self.value)

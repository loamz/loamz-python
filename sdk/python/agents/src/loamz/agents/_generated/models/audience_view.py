from enum import StrEnum


class AudienceView(StrEnum):
    OWNER = "owner"
    WORKSPACE = "workspace"

    def __str__(self) -> str:
        return str(self.value)

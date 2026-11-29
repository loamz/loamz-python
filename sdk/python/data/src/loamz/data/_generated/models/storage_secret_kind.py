from enum import StrEnum


class StorageSecretKind(StrEnum):
    STS = "sts"

    def __str__(self) -> str:
        return str(self.value)

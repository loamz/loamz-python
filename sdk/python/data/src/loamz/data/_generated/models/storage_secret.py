from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.storage_secret_kind import StorageSecretKind

T = TypeVar("T", bound="StorageSecret")


@_attrs_define
class StorageSecret:
    """The write-only key material accepted by a `RustFS` credential.

    Attributes:
        access_key_id (str):
        kind (StorageSecretKind):
        secret_access_key (str):
    """

    access_key_id: str
    kind: StorageSecretKind
    secret_access_key: str

    def to_dict(self) -> dict[str, Any]:
        access_key_id = self.access_key_id

        kind = self.kind.value

        secret_access_key = self.secret_access_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "access_key_id": access_key_id,
                "kind": kind,
                "secret_access_key": secret_access_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        access_key_id = d.pop("access_key_id")

        kind = StorageSecretKind(d.pop("kind"))

        secret_access_key = d.pop("secret_access_key")

        storage_secret = cls(
            access_key_id=access_key_id,
            kind=kind,
            secret_access_key=secret_access_key,
        )

        return storage_secret

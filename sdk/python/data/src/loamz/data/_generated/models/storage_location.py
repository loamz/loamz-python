from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="StorageLocation")


@_attrs_define
class StorageLocation:
    """
    Attributes:
        bucket (str):
        created_by (str):
        created_ms (int):
        credential_id (str):
        id (str):
        name (str):
        prefix (str):
    """

    bucket: str
    created_by: str
    created_ms: int
    credential_id: str
    id: str
    name: str
    prefix: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        created_by = self.created_by

        created_ms = self.created_ms

        credential_id = self.credential_id

        id = self.id

        name = self.name

        prefix = self.prefix

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bucket": bucket,
                "created_by": created_by,
                "created_ms": created_ms,
                "credential_id": credential_id,
                "id": id,
                "name": name,
                "prefix": prefix,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        bucket = d.pop("bucket")

        created_by = d.pop("created_by")

        created_ms = d.pop("created_ms")

        credential_id = d.pop("credential_id")

        id = d.pop("id")

        name = d.pop("name")

        prefix = d.pop("prefix")

        storage_location = cls(
            bucket=bucket,
            created_by=created_by,
            created_ms=created_ms,
            credential_id=credential_id,
            id=id,
            name=name,
            prefix=prefix,
        )

        storage_location.additional_properties = d
        return storage_location

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

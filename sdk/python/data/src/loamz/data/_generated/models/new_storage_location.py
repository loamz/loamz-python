from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NewStorageLocation")


@_attrs_define
class NewStorageLocation:
    """
    Attributes:
        bucket (str):
        credential_id (str):
        name (str):
        prefix (str | Unset): A folder in the bucket, with no leading or trailing slash; empty is the whole bucket.
    """

    bucket: str
    credential_id: str
    name: str
    prefix: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        credential_id = self.credential_id

        name = self.name

        prefix = self.prefix

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bucket": bucket,
                "credential_id": credential_id,
                "name": name,
            }
        )
        if prefix is not UNSET:
            field_dict["prefix"] = prefix

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        bucket = d.pop("bucket")

        credential_id = d.pop("credential_id")

        name = d.pop("name")

        prefix = d.pop("prefix", UNSET)

        new_storage_location = cls(
            bucket=bucket,
            credential_id=credential_id,
            name=name,
            prefix=prefix,
        )

        new_storage_location.additional_properties = d
        return new_storage_location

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

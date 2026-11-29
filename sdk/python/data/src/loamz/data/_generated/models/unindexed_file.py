from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UnindexedFile")


@_attrs_define
class UnindexedFile:
    """A file the index leaves out, kept with the run that left it out.

    Attributes:
        content_hash (str):
        path (str):
        reason (str):
        source_id (str):
    """

    content_hash: str
    path: str
    reason: str
    source_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        content_hash = self.content_hash

        path = self.path

        reason = self.reason

        source_id = self.source_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "content_hash": content_hash,
                "path": path,
                "reason": reason,
                "source_id": source_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        content_hash = d.pop("content_hash")

        path = d.pop("path")

        reason = d.pop("reason")

        source_id = d.pop("source_id")

        unindexed_file = cls(
            content_hash=content_hash,
            path=path,
            reason=reason,
            source_id=source_id,
        )

        unindexed_file.additional_properties = d
        return unindexed_file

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="Import")


@_attrs_define
class Import:
    """
    Attributes:
        path (str):
        volume (str):
    """

    path: str
    volume: str

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        volume = self.volume

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "volume": volume,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        path = d.pop("path")

        volume = d.pop("volume")

        import_ = cls(
            path=path,
            volume=volume,
        )

        return import_

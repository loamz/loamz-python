from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Import")


@_attrs_define
class Import:
    """
    Attributes:
        path (str): A folder of the volume, or empty for all of it.
        volume (str):
        connection_id (None | str | Unset): The connection the volume is in. Left out for a volume that this server
            keeps itself.
    """

    path: str
    volume: str
    connection_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        volume = self.volume

        connection_id: None | str | Unset
        if isinstance(self.connection_id, Unset):
            connection_id = UNSET
        else:
            connection_id = self.connection_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "volume": volume,
            }
        )
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        path = d.pop("path")

        volume = d.pop("volume")

        def _parse_connection_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connection_id = _parse_connection_id(d.pop("connection_id", UNSET))

        import_ = cls(
            path=path,
            volume=volume,
            connection_id=connection_id,
        )

        return import_

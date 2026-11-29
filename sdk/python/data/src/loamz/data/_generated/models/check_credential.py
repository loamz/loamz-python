from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CheckCredential")


@_attrs_define
class CheckCredential:
    """
    Attributes:
        location_id (str):
    """

    location_id: str

    def to_dict(self) -> dict[str, Any]:
        location_id = self.location_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "location_id": location_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        location_id = d.pop("location_id")

        check_credential = cls(
            location_id=location_id,
        )

        return check_credential

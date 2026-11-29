from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Filters")


@_attrs_define
class Filters:
    """
    Attributes:
        path_prefix (str | Unset):
    """

    path_prefix: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        path_prefix = self.path_prefix

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if path_prefix is not UNSET:
            field_dict["path_prefix"] = path_prefix

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        path_prefix = d.pop("path_prefix", UNSET)

        filters = cls(
            path_prefix=path_prefix,
        )

        return filters

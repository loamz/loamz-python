from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="IndexBody")


@_attrs_define
class IndexBody:
    """
    Attributes:
        rebuild (bool | Unset): Index every document again from scratch (after the embedding endpoint's model changed).
    """

    rebuild: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        rebuild = self.rebuild

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if rebuild is not UNSET:
            field_dict["rebuild"] = rebuild

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rebuild = d.pop("rebuild", UNSET)

        index_body = cls(
            rebuild=rebuild,
        )

        return index_body

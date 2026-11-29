from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="FeatureEntity")


@_attrs_define
class FeatureEntity:
    """
    Attributes:
        key (str): The column of the source table that identifies it, which is also how a caller names it when asking
            for values.
        name (str): What the entity is called (Feast's entity name).
        type_ (str):
    """

    key: str
    name: str
    type_: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        name = self.name

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "name": name,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key")

        name = d.pop("name")

        type_ = d.pop("type")

        feature_entity = cls(
            key=key,
            name=name,
            type_=type_,
        )

        return feature_entity

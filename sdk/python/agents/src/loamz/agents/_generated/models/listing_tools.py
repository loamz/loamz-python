from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.group import Group

T = TypeVar("T", bound="ListingTools")


@_attrs_define
class ListingTools:
    """Which group each of the server's tools belongs to; a tool not listed counts as `write`."""

    additional_properties: dict[str, Group] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.value

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        listing_tools = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = Group(prop_dict)

            additional_properties[prop_name] = additional_property

        listing_tools.additional_properties = additional_properties
        return listing_tools

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Group:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Group) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.git_credential import GitCredential


T = TypeVar("T", bound="GitCredentials")


@_attrs_define
class GitCredentials:
    """
    Attributes:
        hosts (list[str]):
        items (list[GitCredential]):
    """

    hosts: list[str]
    items: list[GitCredential]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hosts = self.hosts

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hosts": hosts,
                "items": items,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.git_credential import GitCredential

        d = dict(src_dict)
        hosts = cast(list[str], d.pop("hosts"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = GitCredential.from_dict(items_item_data)

            items.append(items_item)

        git_credentials = cls(
            hosts=hosts,
            items=items,
        )

        git_credentials.additional_properties = d
        return git_credentials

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

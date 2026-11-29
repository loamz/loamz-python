from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="NewOrganization")


@_attrs_define
class NewOrganization:
    """What the installation's admin gives to make an organization.

    Attributes:
        admin_email (str):
        admin_name (str):
        alias (str):
    """

    admin_email: str
    admin_name: str
    alias: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        admin_email = self.admin_email

        admin_name = self.admin_name

        alias = self.alias

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "admin_email": admin_email,
                "admin_name": admin_name,
                "alias": alias,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        admin_email = d.pop("admin_email")

        admin_name = d.pop("admin_name")

        alias = d.pop("alias")

        new_organization = cls(
            admin_email=admin_email,
            admin_name=admin_name,
            alias=alias,
        )

        new_organization.additional_properties = d
        return new_organization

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

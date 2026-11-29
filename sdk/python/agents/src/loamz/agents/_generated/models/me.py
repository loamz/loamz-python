from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Me")


@_attrs_define
class Me:
    """
    Attributes:
        may_create_workspaces (bool): Whether the caller may create workspaces here.
        name (str):
        standalone (bool): Whether the server has its own workspaces (no Loamz Data).
        subject (str): Who the caller is: what a member is added by.
    """

    may_create_workspaces: bool
    name: str
    standalone: bool
    subject: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        may_create_workspaces = self.may_create_workspaces

        name = self.name

        standalone = self.standalone

        subject = self.subject

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "may_create_workspaces": may_create_workspaces,
                "name": name,
                "standalone": standalone,
                "subject": subject,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        may_create_workspaces = d.pop("may_create_workspaces")

        name = d.pop("name")

        standalone = d.pop("standalone")

        subject = d.pop("subject")

        me = cls(
            may_create_workspaces=may_create_workspaces,
            name=name,
            standalone=standalone,
            subject=subject,
        )

        me.additional_properties = d
        return me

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

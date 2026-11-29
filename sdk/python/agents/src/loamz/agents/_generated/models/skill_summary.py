from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SkillSummary")


@_attrs_define
class SkillSummary:
    """
    Attributes:
        builtin (bool):
        description (str):
        mine (bool):
        name (str):
        published_version (int): Zero means the workspace has no published version.
        version (int):
    """

    builtin: bool
    description: str
    mine: bool
    name: str
    published_version: int
    version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        builtin = self.builtin

        description = self.description

        mine = self.mine

        name = self.name

        published_version = self.published_version

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "builtin": builtin,
                "description": description,
                "mine": mine,
                "name": name,
                "published_version": published_version,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        builtin = d.pop("builtin")

        description = d.pop("description")

        mine = d.pop("mine")

        name = d.pop("name")

        published_version = d.pop("published_version")

        version = d.pop("version")

        skill_summary = cls(
            builtin=builtin,
            description=description,
            mine=mine,
            name=name,
            published_version=published_version,
            version=version,
        )

        skill_summary.additional_properties = d
        return skill_summary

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

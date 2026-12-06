from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.version_view import VersionView


T = TypeVar("T", bound="AgentDetail")


@_attrs_define
class AgentDetail:
    """
    Attributes:
        created_ms (int):
        id (str):
        latest_version (int): The newest version saved (only the owner sees what is newer than the published one).
        mine (bool): Whether the caller made it.
        name (str):
        published_version (int): The version the workspace talks to; 0 when none is published.
        summary (str): The start of what the agent is told, for a list to show what it is for; empty when there is none.
        updated_ms (int):
        versions (list[VersionView]): The owner sees every version, newest first; anyone else only the published one.
    """

    created_ms: int
    id: str
    latest_version: int
    mine: bool
    name: str
    published_version: int
    summary: str
    updated_ms: int
    versions: list[VersionView]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_ms = self.created_ms

        id = self.id

        latest_version = self.latest_version

        mine = self.mine

        name = self.name

        published_version = self.published_version

        summary = self.summary

        updated_ms = self.updated_ms

        versions = []
        for versions_item_data in self.versions:
            versions_item = versions_item_data.to_dict()
            versions.append(versions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_ms": created_ms,
                "id": id,
                "latest_version": latest_version,
                "mine": mine,
                "name": name,
                "published_version": published_version,
                "summary": summary,
                "updated_ms": updated_ms,
                "versions": versions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.version_view import VersionView

        d = dict(src_dict)
        created_ms = d.pop("created_ms")

        id = d.pop("id")

        latest_version = d.pop("latest_version")

        mine = d.pop("mine")

        name = d.pop("name")

        published_version = d.pop("published_version")

        summary = d.pop("summary")

        updated_ms = d.pop("updated_ms")

        versions = []
        _versions = d.pop("versions")
        for versions_item_data in _versions:
            versions_item = VersionView.from_dict(versions_item_data)

            versions.append(versions_item)

        agent_detail = cls(
            created_ms=created_ms,
            id=id,
            latest_version=latest_version,
            mine=mine,
            name=name,
            published_version=published_version,
            summary=summary,
            updated_ms=updated_ms,
            versions=versions,
        )

        agent_detail.additional_properties = d
        return agent_detail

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

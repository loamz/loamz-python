from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.version_view_connections import VersionViewConnections


T = TypeVar("T", bound="VersionView")


@_attrs_define
class VersionView:
    """One saved definition of an agent.

    Attributes:
        connections (VersionViewConnections): The parts of connections it may use, by id: such as the catalogs of
            `loamz-data`. Of a part that is not named it sees nothing.
        created_by (str):
        created_ms (int):
        instructions (str):
        knowledge (list[str]):
        skills (list[str]):
        tools (list[str]): The tools it may use.
        version (int):
    """

    connections: VersionViewConnections
    created_by: str
    created_ms: int
    instructions: str
    knowledge: list[str]
    skills: list[str]
    tools: list[str]
    version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connections = self.connections.to_dict()

        created_by = self.created_by

        created_ms = self.created_ms

        instructions = self.instructions

        knowledge = self.knowledge

        skills = self.skills

        tools = self.tools

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "connections": connections,
                "created_by": created_by,
                "created_ms": created_ms,
                "instructions": instructions,
                "knowledge": knowledge,
                "skills": skills,
                "tools": tools,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.version_view_connections import VersionViewConnections

        d = dict(src_dict)
        connections = VersionViewConnections.from_dict(d.pop("connections"))

        created_by = d.pop("created_by")

        created_ms = d.pop("created_ms")

        instructions = d.pop("instructions")

        knowledge = cast(list[str], d.pop("knowledge"))

        skills = cast(list[str], d.pop("skills"))

        tools = cast(list[str], d.pop("tools"))

        version = d.pop("version")

        version_view = cls(
            connections=connections,
            created_by=created_by,
            created_ms=created_ms,
            instructions=instructions,
            knowledge=knowledge,
            skills=skills,
            tools=tools,
            version=version,
        )

        version_view.additional_properties = d
        return version_view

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

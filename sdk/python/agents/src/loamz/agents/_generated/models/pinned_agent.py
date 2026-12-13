from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pinned_agent_connections import PinnedAgentConnections


T = TypeVar("T", bound="PinnedAgent")


@_attrs_define
class PinnedAgent:
    """An agent as it is pinned by an approval: what an admin should read before approving.

    Attributes:
        agent_id (str):
        connections (PinnedAgentConnections): The parts of connections it may use, such as the catalogs of `loamz-data`,
            by id.
        name (str):
        tools (list[str]):
        version (int):
    """

    agent_id: str
    connections: PinnedAgentConnections
    name: str
    tools: list[str]
    version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        connections = self.connections.to_dict()

        name = self.name

        tools = self.tools

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_id": agent_id,
                "connections": connections,
                "name": name,
                "tools": tools,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pinned_agent_connections import PinnedAgentConnections

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        connections = PinnedAgentConnections.from_dict(d.pop("connections"))

        name = d.pop("name")

        tools = cast(list[str], d.pop("tools"))

        version = d.pop("version")

        pinned_agent = cls(
            agent_id=agent_id,
            connections=connections,
            name=name,
            tools=tools,
            version=version,
        )

        pinned_agent.additional_properties = d
        return pinned_agent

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

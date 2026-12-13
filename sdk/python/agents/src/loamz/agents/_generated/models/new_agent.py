from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_definition_connections import AgentDefinitionConnections


T = TypeVar("T", bound="NewAgent")


@_attrs_define
class NewAgent:
    """
    Attributes:
        instructions (str): What the agent is for and how it behaves.
        name (str): Unique in the workspace.
        connections (AgentDefinitionConnections | Unset): The parts of connections it may use, by id, under what the
            connection's tools are named after: `{"loamz-data": ["<catalog>"]}`.
        knowledge (list[str] | Unset): The workspace collections the agent may search.
        skills (list[str] | Unset): Published workspace or built-in skills, by name. Saving pins their versions.
        tools (list[str] | Unset): The names of the tools it may use (see the tools list).
    """

    instructions: str
    name: str
    connections: AgentDefinitionConnections | Unset = UNSET
    knowledge: list[str] | Unset = UNSET
    skills: list[str] | Unset = UNSET
    tools: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        instructions = self.instructions

        name = self.name

        connections: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connections, Unset):
            connections = self.connections.to_dict()

        knowledge: list[str] | Unset = UNSET
        if not isinstance(self.knowledge, Unset):
            knowledge = self.knowledge

        skills: list[str] | Unset = UNSET
        if not isinstance(self.skills, Unset):
            skills = self.skills

        tools: list[str] | Unset = UNSET
        if not isinstance(self.tools, Unset):
            tools = self.tools

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "instructions": instructions,
                "name": name,
            }
        )
        if connections is not UNSET:
            field_dict["connections"] = connections
        if knowledge is not UNSET:
            field_dict["knowledge"] = knowledge
        if skills is not UNSET:
            field_dict["skills"] = skills
        if tools is not UNSET:
            field_dict["tools"] = tools

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.agent_definition_connections import AgentDefinitionConnections

        d = dict(src_dict)
        instructions = d.pop("instructions")

        name = d.pop("name")

        _connections = d.pop("connections", UNSET)
        connections: AgentDefinitionConnections | Unset
        if isinstance(_connections, Unset):
            connections = UNSET
        else:
            connections = AgentDefinitionConnections.from_dict(_connections)

        knowledge = cast(list[str], d.pop("knowledge", UNSET))

        skills = cast(list[str], d.pop("skills", UNSET))

        tools = cast(list[str], d.pop("tools", UNSET))

        new_agent = cls(
            instructions=instructions,
            name=name,
            connections=connections,
            knowledge=knowledge,
            skills=skills,
            tools=tools,
        )

        new_agent.additional_properties = d
        return new_agent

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

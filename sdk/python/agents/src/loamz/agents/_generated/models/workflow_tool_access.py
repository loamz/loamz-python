from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pinned_agent import PinnedAgent


T = TypeVar("T", bound="WorkflowToolAccess")


@_attrs_define
class WorkflowToolAccess:
    """
    Attributes:
        agents (list[PinnedAgent]): The agents of its steps: the pinned versions once approved, else what approving now
            would pin.
        approved (bool): Whether the agents of this version may use their tools.
    """

    agents: list[PinnedAgent]
    approved: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agents = []
        for agents_item_data in self.agents:
            agents_item = agents_item_data.to_dict()
            agents.append(agents_item)

        approved = self.approved

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agents": agents,
                "approved": approved,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pinned_agent import PinnedAgent

        d = dict(src_dict)
        agents = []
        _agents = d.pop("agents")
        for agents_item_data in _agents:
            agents_item = PinnedAgent.from_dict(agents_item_data)

            agents.append(agents_item)

        approved = d.pop("approved")

        workflow_tool_access = cls(
            agents=agents,
            approved=approved,
        )

        workflow_tool_access.additional_properties = d
        return workflow_tool_access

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

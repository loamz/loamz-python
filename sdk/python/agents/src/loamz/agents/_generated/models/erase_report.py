from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EraseReport")


@_attrs_define
class EraseReport:
    """
    Attributes:
        agents_deleted (int): Agents and workflows never published, deleted.
        conversations (int): Conversations whose messages were deleted.
        workflow_runs (int): Workflow runs whose input and outputs were deleted.
        workflows_deleted (int):
    """

    agents_deleted: int
    conversations: int
    workflow_runs: int
    workflows_deleted: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agents_deleted = self.agents_deleted

        conversations = self.conversations

        workflow_runs = self.workflow_runs

        workflows_deleted = self.workflows_deleted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agents_deleted": agents_deleted,
                "conversations": conversations,
                "workflow_runs": workflow_runs,
                "workflows_deleted": workflows_deleted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        agents_deleted = d.pop("agents_deleted")

        conversations = d.pop("conversations")

        workflow_runs = d.pop("workflow_runs")

        workflows_deleted = d.pop("workflows_deleted")

        erase_report = cls(
            agents_deleted=agents_deleted,
            conversations=conversations,
            workflow_runs=workflow_runs,
            workflows_deleted=workflows_deleted,
        )

        erase_report.additional_properties = d
        return erase_report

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

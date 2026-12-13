from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ApprovalStep")


@_attrs_define
class ApprovalStep:
    """
    Attributes:
        run_id (str):
        started_by (str):
        step_id (str):
        workflow_name (str):
    """

    run_id: str
    started_by: str
    step_id: str
    workflow_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        run_id = self.run_id

        started_by = self.started_by

        step_id = self.step_id

        workflow_name = self.workflow_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "run_id": run_id,
                "started_by": started_by,
                "step_id": step_id,
                "workflow_name": workflow_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        run_id = d.pop("run_id")

        started_by = d.pop("started_by")

        step_id = d.pop("step_id")

        workflow_name = d.pop("workflow_name")

        approval_step = cls(
            run_id=run_id,
            started_by=started_by,
            step_id=step_id,
            workflow_name=workflow_name,
        )

        approval_step.additional_properties = d
        return approval_step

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

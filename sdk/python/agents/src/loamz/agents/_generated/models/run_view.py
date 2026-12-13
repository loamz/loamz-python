from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.approval import Approval
    from ..models.step_view import StepView


T = TypeVar("T", bound="RunView")


@_attrs_define
class RunView:
    """
    Attributes:
        approvals (list[Approval]): What in it waits for the caller to decide.
        created_ms (int):
        finished_ms (int):
        id (str):
        started_by (str):
        state (str): `running`, `succeeded`, `failed` or `stopped`.
        steps (list[StepView]):
        version (int):
        workflow_id (str):
        workflow_name (str):
    """

    approvals: list[Approval]
    created_ms: int
    finished_ms: int
    id: str
    started_by: str
    state: str
    steps: list[StepView]
    version: int
    workflow_id: str
    workflow_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        approvals = []
        for approvals_item_data in self.approvals:
            approvals_item = approvals_item_data.to_dict()
            approvals.append(approvals_item)

        created_ms = self.created_ms

        finished_ms = self.finished_ms

        id = self.id

        started_by = self.started_by

        state = self.state

        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)

        version = self.version

        workflow_id = self.workflow_id

        workflow_name = self.workflow_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "approvals": approvals,
                "created_ms": created_ms,
                "finished_ms": finished_ms,
                "id": id,
                "started_by": started_by,
                "state": state,
                "steps": steps,
                "version": version,
                "workflow_id": workflow_id,
                "workflow_name": workflow_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval import Approval
        from ..models.step_view import StepView

        d = dict(src_dict)
        approvals = []
        _approvals = d.pop("approvals")
        for approvals_item_data in _approvals:
            approvals_item = Approval.from_dict(approvals_item_data)

            approvals.append(approvals_item)

        created_ms = d.pop("created_ms")

        finished_ms = d.pop("finished_ms")

        id = d.pop("id")

        started_by = d.pop("started_by")

        state = d.pop("state")

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in _steps:
            steps_item = StepView.from_dict(steps_item_data)

            steps.append(steps_item)

        version = d.pop("version")

        workflow_id = d.pop("workflow_id")

        workflow_name = d.pop("workflow_name")

        run_view = cls(
            approvals=approvals,
            created_ms=created_ms,
            finished_ms=finished_ms,
            id=id,
            started_by=started_by,
            state=state,
            steps=steps,
            version=version,
            workflow_id=workflow_id,
            workflow_name=workflow_name,
        )

        run_view.additional_properties = d
        return run_view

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="StepView")


@_attrs_define
class StepView:
    """How far one step of a run has got.

    Attributes:
        attempt (int):
        decided_by (str): Who decided an approval.
        error (str):
        id (str):
        output (str):
        state (str): `pending`, `running`, `awaiting_approval`, `succeeded`, `failed` or `skipped`.
    """

    attempt: int
    decided_by: str
    error: str
    id: str
    output: str
    state: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attempt = self.attempt

        decided_by = self.decided_by

        error = self.error

        id = self.id

        output = self.output

        state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attempt": attempt,
                "decided_by": decided_by,
                "error": error,
                "id": id,
                "output": output,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        attempt = d.pop("attempt")

        decided_by = d.pop("decided_by")

        error = d.pop("error")

        id = d.pop("id")

        output = d.pop("output")

        state = d.pop("state")

        step_view = cls(
            attempt=attempt,
            decided_by=decided_by,
            error=error,
            id=id,
            output=output,
            state=state,
        )

        step_view.additional_properties = d
        return step_view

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

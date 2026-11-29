from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.step_run_item import StepRunItem


T = TypeVar("T", bound="PipelineRunItem")


@_attrs_define
class PipelineRunItem:
    """
    Attributes:
        id (str):
        state (str):
        steps (list[StepRunItem]):
        trigger (str):
        duration_ms (int | None | Unset):
        finished_ms (int | None | Unset):
        params (Any | Unset): The values the run was started with (empty for a scheduled run, which uses the defaults).
        started_ms (int | None | Unset):
    """

    id: str
    state: str
    steps: list[StepRunItem]
    trigger: str
    duration_ms: int | None | Unset = UNSET
    finished_ms: int | None | Unset = UNSET
    params: Any | Unset = UNSET
    started_ms: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        state = self.state

        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)

        trigger = self.trigger

        duration_ms: int | None | Unset
        if isinstance(self.duration_ms, Unset):
            duration_ms = UNSET
        else:
            duration_ms = self.duration_ms

        finished_ms: int | None | Unset
        if isinstance(self.finished_ms, Unset):
            finished_ms = UNSET
        else:
            finished_ms = self.finished_ms

        params = self.params

        started_ms: int | None | Unset
        if isinstance(self.started_ms, Unset):
            started_ms = UNSET
        else:
            started_ms = self.started_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "state": state,
                "steps": steps,
                "trigger": trigger,
            }
        )
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if finished_ms is not UNSET:
            field_dict["finished_ms"] = finished_ms
        if params is not UNSET:
            field_dict["params"] = params
        if started_ms is not UNSET:
            field_dict["started_ms"] = started_ms

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.step_run_item import StepRunItem

        d = dict(src_dict)
        id = d.pop("id")

        state = d.pop("state")

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in _steps:
            steps_item = StepRunItem.from_dict(steps_item_data)

            steps.append(steps_item)

        trigger = d.pop("trigger")

        def _parse_duration_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_ms = _parse_duration_ms(d.pop("duration_ms", UNSET))

        def _parse_finished_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        finished_ms = _parse_finished_ms(d.pop("finished_ms", UNSET))

        params = d.pop("params", UNSET)

        def _parse_started_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        started_ms = _parse_started_ms(d.pop("started_ms", UNSET))

        pipeline_run_item = cls(
            id=id,
            state=state,
            steps=steps,
            trigger=trigger,
            duration_ms=duration_ms,
            finished_ms=finished_ms,
            params=params,
            started_ms=started_ms,
        )

        pipeline_run_item.additional_properties = d
        return pipeline_run_item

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

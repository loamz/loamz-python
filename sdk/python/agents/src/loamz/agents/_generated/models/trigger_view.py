from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.schedule_view import ScheduleView


T = TypeVar("T", bound="TriggerView")


@_attrs_define
class TriggerView:
    """
    Attributes:
        created_by (str):
        created_ms (int):
        id (str):
        message (str): What the agent is told when its schedule comes.
        always_on_agent_id (None | str | Unset):
        schedule (None | ScheduleView | Unset):
        topic (None | str | Unset):
        workflow_id (None | str | Unset):
    """

    created_by: str
    created_ms: int
    id: str
    message: str
    always_on_agent_id: None | str | Unset = UNSET
    schedule: None | ScheduleView | Unset = UNSET
    topic: None | str | Unset = UNSET
    workflow_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.schedule_view import ScheduleView

        created_by = self.created_by

        created_ms = self.created_ms

        id = self.id

        message = self.message

        always_on_agent_id: None | str | Unset
        if isinstance(self.always_on_agent_id, Unset):
            always_on_agent_id = UNSET
        else:
            always_on_agent_id = self.always_on_agent_id

        schedule: dict[str, Any] | None | Unset
        if isinstance(self.schedule, Unset):
            schedule = UNSET
        elif isinstance(self.schedule, ScheduleView):
            schedule = self.schedule.to_dict()
        else:
            schedule = self.schedule

        topic: None | str | Unset
        if isinstance(self.topic, Unset):
            topic = UNSET
        else:
            topic = self.topic

        workflow_id: None | str | Unset
        if isinstance(self.workflow_id, Unset):
            workflow_id = UNSET
        else:
            workflow_id = self.workflow_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_by": created_by,
                "created_ms": created_ms,
                "id": id,
                "message": message,
            }
        )
        if always_on_agent_id is not UNSET:
            field_dict["always_on_agent_id"] = always_on_agent_id
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if topic is not UNSET:
            field_dict["topic"] = topic
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.schedule_view import ScheduleView

        d = dict(src_dict)
        created_by = d.pop("created_by")

        created_ms = d.pop("created_ms")

        id = d.pop("id")

        message = d.pop("message")

        def _parse_always_on_agent_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        always_on_agent_id = _parse_always_on_agent_id(
            d.pop("always_on_agent_id", UNSET)
        )

        def _parse_schedule(data: object) -> None | ScheduleView | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schedule_type_0 = ScheduleView.from_dict(data)

                return schedule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ScheduleView | Unset, data)

        schedule = _parse_schedule(d.pop("schedule", UNSET))

        def _parse_topic(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        topic = _parse_topic(d.pop("topic", UNSET))

        def _parse_workflow_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workflow_id = _parse_workflow_id(d.pop("workflow_id", UNSET))

        trigger_view = cls(
            created_by=created_by,
            created_ms=created_ms,
            id=id,
            message=message,
            always_on_agent_id=always_on_agent_id,
            schedule=schedule,
            topic=topic,
            workflow_id=workflow_id,
        )

        trigger_view.additional_properties = d
        return trigger_view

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

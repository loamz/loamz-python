from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.schedule_view import ScheduleView


T = TypeVar("T", bound="NewTriggerBody")


@_attrs_define
class NewTriggerBody:
    """Name what it starts (one of the two) and when (one of the two).

    Attributes:
        always_on_agent_id (None | str | Unset):
        message (str | Unset): What the agent is told when its schedule comes, at most 2000 characters.
        schedule (None | ScheduleView | Unset):
        topic (None | str | Unset): Every message published to this topic wakes the agent or starts a run.
        workflow_id (None | str | Unset):
    """

    always_on_agent_id: None | str | Unset = UNSET
    message: str | Unset = UNSET
    schedule: None | ScheduleView | Unset = UNSET
    topic: None | str | Unset = UNSET
    workflow_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.schedule_view import ScheduleView

        always_on_agent_id: None | str | Unset
        if isinstance(self.always_on_agent_id, Unset):
            always_on_agent_id = UNSET
        else:
            always_on_agent_id = self.always_on_agent_id

        message = self.message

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

        field_dict.update({})
        if always_on_agent_id is not UNSET:
            field_dict["always_on_agent_id"] = always_on_agent_id
        if message is not UNSET:
            field_dict["message"] = message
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

        def _parse_always_on_agent_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        always_on_agent_id = _parse_always_on_agent_id(
            d.pop("always_on_agent_id", UNSET)
        )

        message = d.pop("message", UNSET)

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

        new_trigger_body = cls(
            always_on_agent_id=always_on_agent_id,
            message=message,
            schedule=schedule,
            topic=topic,
            workflow_id=workflow_id,
        )

        return new_trigger_body

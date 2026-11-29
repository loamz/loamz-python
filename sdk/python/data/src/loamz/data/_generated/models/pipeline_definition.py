from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notify_config_type_0 import NotifyConfigType0
    from ..models.notify_config_type_1 import NotifyConfigType1
    from ..models.pipeline_parameter import PipelineParameter
    from ..models.pipeline_step import PipelineStep


T = TypeVar("T", bound="PipelineDefinition")


@_attrs_define
class PipelineDefinition:
    """
    Attributes:
        steps (list[PipelineStep]):
        description (str | Unset):
        max_active_runs (int | None | Unset): How many runs of this pipeline may go at the same time (default 1, at most
            16); more wait their turn.
        notify (None | NotifyConfigType0 | NotifyConfigType1 | Unset):
        params (list[PipelineParameter] | Unset): Values a run may be given; a SQL step names one as `${name}`.
        schedule (None | str | Unset): A cron expression of five fields, or none to run only when asked.
        tags (list[str] | Unset): Short labels people group and filter pipelines by (`prod`, `team:sales`).
        webhook_ref (None | str | Unset): Optional webhook secret reference when a pipeline run fails.
    """

    steps: list[PipelineStep]
    description: str | Unset = UNSET
    max_active_runs: int | None | Unset = UNSET
    notify: None | NotifyConfigType0 | NotifyConfigType1 | Unset = UNSET
    params: list[PipelineParameter] | Unset = UNSET
    schedule: None | str | Unset = UNSET
    tags: list[str] | Unset = UNSET
    webhook_ref: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.notify_config_type_0 import NotifyConfigType0
        from ..models.notify_config_type_1 import NotifyConfigType1

        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)

        description = self.description

        max_active_runs: int | None | Unset
        if isinstance(self.max_active_runs, Unset):
            max_active_runs = UNSET
        else:
            max_active_runs = self.max_active_runs

        notify: dict[str, Any] | None | Unset
        if isinstance(self.notify, Unset):
            notify = UNSET
        elif isinstance(self.notify, NotifyConfigType0) or isinstance(
            self.notify, NotifyConfigType1
        ):
            notify = self.notify.to_dict()
        else:
            notify = self.notify

        params: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = []
            for params_item_data in self.params:
                params_item = params_item_data.to_dict()
                params.append(params_item)

        schedule: None | str | Unset
        if isinstance(self.schedule, Unset):
            schedule = UNSET
        else:
            schedule = self.schedule

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        webhook_ref: None | str | Unset
        if isinstance(self.webhook_ref, Unset):
            webhook_ref = UNSET
        else:
            webhook_ref = self.webhook_ref

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "steps": steps,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if max_active_runs is not UNSET:
            field_dict["max_active_runs"] = max_active_runs
        if notify is not UNSET:
            field_dict["notify"] = notify
        if params is not UNSET:
            field_dict["params"] = params
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if tags is not UNSET:
            field_dict["tags"] = tags
        if webhook_ref is not UNSET:
            field_dict["webhook_ref"] = webhook_ref

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.notify_config_type_0 import NotifyConfigType0
        from ..models.notify_config_type_1 import NotifyConfigType1
        from ..models.pipeline_parameter import PipelineParameter
        from ..models.pipeline_step import PipelineStep

        d = dict(src_dict)
        steps = []
        _steps = d.pop("steps")
        for steps_item_data in _steps:
            steps_item = PipelineStep.from_dict(steps_item_data)

            steps.append(steps_item)

        description = d.pop("description", UNSET)

        def _parse_max_active_runs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_active_runs = _parse_max_active_runs(d.pop("max_active_runs", UNSET))

        def _parse_notify(
            data: object,
        ) -> None | NotifyConfigType0 | NotifyConfigType1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_notify_config_type_0 = NotifyConfigType0.from_dict(
                    data
                )

                return componentsschemas_notify_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_notify_config_type_1 = NotifyConfigType1.from_dict(
                    data
                )

                return componentsschemas_notify_config_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NotifyConfigType0 | NotifyConfigType1 | Unset, data)

        notify = _parse_notify(d.pop("notify", UNSET))

        _params = d.pop("params", UNSET)
        params: list[PipelineParameter] | Unset = UNSET
        if _params is not UNSET:
            params = []
            for params_item_data in _params:
                params_item = PipelineParameter.from_dict(params_item_data)

                params.append(params_item)

        def _parse_schedule(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schedule = _parse_schedule(d.pop("schedule", UNSET))

        tags = cast(list[str], d.pop("tags", UNSET))

        def _parse_webhook_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        webhook_ref = _parse_webhook_ref(d.pop("webhook_ref", UNSET))

        pipeline_definition = cls(
            steps=steps,
            description=description,
            max_active_runs=max_active_runs,
            notify=notify,
            params=params,
            schedule=schedule,
            tags=tags,
            webhook_ref=webhook_ref,
        )

        return pipeline_definition

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.last_run_summary import LastRunSummary


T = TypeVar("T", bound="PipelineSummaryItem")


@_attrs_define
class PipelineSummaryItem:
    """
    Attributes:
        description (str):
        failed_runs_24h (int): How many of its runs failed in the last 24 hours, however it went since.
        id (str):
        name (str):
        owner (str):
        path (str):
        paused (bool):
        recent_runs (list[str]): The states of the newest runs (`success`, `failed`, `running`, `queued`), newest first,
            for the dots in the list.
        state (str): `starting` (Airflow has not read the pipeline's file yet), `active` or `paused`.
        steps (int):
        tags (list[str]):
        last_run (LastRunSummary | None | Unset):
        next_run_ms (int | None | Unset):
        schedule (None | str | Unset):
    """

    description: str
    failed_runs_24h: int
    id: str
    name: str
    owner: str
    path: str
    paused: bool
    recent_runs: list[str]
    state: str
    steps: int
    tags: list[str]
    last_run: LastRunSummary | None | Unset = UNSET
    next_run_ms: int | None | Unset = UNSET
    schedule: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.last_run_summary import LastRunSummary

        description = self.description

        failed_runs_24h = self.failed_runs_24h

        id = self.id

        name = self.name

        owner = self.owner

        path = self.path

        paused = self.paused

        recent_runs = self.recent_runs

        state = self.state

        steps = self.steps

        tags = self.tags

        last_run: dict[str, Any] | None | Unset
        if isinstance(self.last_run, Unset):
            last_run = UNSET
        elif isinstance(self.last_run, LastRunSummary):
            last_run = self.last_run.to_dict()
        else:
            last_run = self.last_run

        next_run_ms: int | None | Unset
        if isinstance(self.next_run_ms, Unset):
            next_run_ms = UNSET
        else:
            next_run_ms = self.next_run_ms

        schedule: None | str | Unset
        if isinstance(self.schedule, Unset):
            schedule = UNSET
        else:
            schedule = self.schedule

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "description": description,
                "failed_runs_24h": failed_runs_24h,
                "id": id,
                "name": name,
                "owner": owner,
                "path": path,
                "paused": paused,
                "recent_runs": recent_runs,
                "state": state,
                "steps": steps,
                "tags": tags,
            }
        )
        if last_run is not UNSET:
            field_dict["last_run"] = last_run
        if next_run_ms is not UNSET:
            field_dict["next_run_ms"] = next_run_ms
        if schedule is not UNSET:
            field_dict["schedule"] = schedule

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.last_run_summary import LastRunSummary

        d = dict(src_dict)
        description = d.pop("description")

        failed_runs_24h = d.pop("failed_runs_24h")

        id = d.pop("id")

        name = d.pop("name")

        owner = d.pop("owner")

        path = d.pop("path")

        paused = d.pop("paused")

        recent_runs = cast(list[str], d.pop("recent_runs"))

        state = d.pop("state")

        steps = d.pop("steps")

        tags = cast(list[str], d.pop("tags"))

        def _parse_last_run(data: object) -> LastRunSummary | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_run_type_0 = LastRunSummary.from_dict(data)

                return last_run_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LastRunSummary | None | Unset, data)

        last_run = _parse_last_run(d.pop("last_run", UNSET))

        def _parse_next_run_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        next_run_ms = _parse_next_run_ms(d.pop("next_run_ms", UNSET))

        def _parse_schedule(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schedule = _parse_schedule(d.pop("schedule", UNSET))

        pipeline_summary_item = cls(
            description=description,
            failed_runs_24h=failed_runs_24h,
            id=id,
            name=name,
            owner=owner,
            path=path,
            paused=paused,
            recent_runs=recent_runs,
            state=state,
            steps=steps,
            tags=tags,
            last_run=last_run,
            next_run_ms=next_run_ms,
            schedule=schedule,
        )

        pipeline_summary_item.additional_properties = d
        return pipeline_summary_item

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ListSummary")


@_attrs_define
class ListSummary:
    """The counts above the list, over every pipeline the caller can see.

    Attributes:
        failed_pipelines_24h (int): Pipelines with at least one failed run in the last 24 hours, and how many such runs.
        failed_runs_24h (int):
        paused (int):
        running (int): Pipelines whose newest run is running or queued.
        starting (int):
        total (int):
    """

    failed_pipelines_24h: int
    failed_runs_24h: int
    paused: int
    running: int
    starting: int
    total: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        failed_pipelines_24h = self.failed_pipelines_24h

        failed_runs_24h = self.failed_runs_24h

        paused = self.paused

        running = self.running

        starting = self.starting

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "failed_pipelines_24h": failed_pipelines_24h,
                "failed_runs_24h": failed_runs_24h,
                "paused": paused,
                "running": running,
                "starting": starting,
                "total": total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        failed_pipelines_24h = d.pop("failed_pipelines_24h")

        failed_runs_24h = d.pop("failed_runs_24h")

        paused = d.pop("paused")

        running = d.pop("running")

        starting = d.pop("starting")

        total = d.pop("total")

        list_summary = cls(
            failed_pipelines_24h=failed_pipelines_24h,
            failed_runs_24h=failed_runs_24h,
            paused=paused,
            running=running,
            starting=starting,
            total=total,
        )

        list_summary.additional_properties = d
        return list_summary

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="FeatureRun")


@_attrs_define
class FeatureRun:
    """
    Attributes:
        created_ms (int):
        finished_ms (int):
        op (str):
        requested_by (str):
        rows (int | None):
        run_id (str):
        started_ms (int):
        state (str):
    """

    created_ms: int
    finished_ms: int
    op: str
    requested_by: str
    rows: int | None
    run_id: str
    started_ms: int
    state: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_ms = self.created_ms

        finished_ms = self.finished_ms

        op = self.op

        requested_by = self.requested_by

        rows: int | None
        rows = self.rows

        run_id = self.run_id

        started_ms = self.started_ms

        state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_ms": created_ms,
                "finished_ms": finished_ms,
                "op": op,
                "requested_by": requested_by,
                "rows": rows,
                "run_id": run_id,
                "started_ms": started_ms,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_ms = d.pop("created_ms")

        finished_ms = d.pop("finished_ms")

        op = d.pop("op")

        requested_by = d.pop("requested_by")

        def _parse_rows(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        rows = _parse_rows(d.pop("rows"))

        run_id = d.pop("run_id")

        started_ms = d.pop("started_ms")

        state = d.pop("state")

        feature_run = cls(
            created_ms=created_ms,
            finished_ms=finished_ms,
            op=op,
            requested_by=requested_by,
            rows=rows,
            run_id=run_id,
            started_ms=started_ms,
            state=state,
        )

        feature_run.additional_properties = d
        return feature_run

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

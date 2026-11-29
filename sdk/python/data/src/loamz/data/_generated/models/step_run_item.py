from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StepRunItem")


@_attrs_define
class StepRunItem:
    """
    Attributes:
        id (str):
        state (str):
        tries (int):
        finished_ms (int | None | Unset):
        loamz_run_id (None | str | Unset):
        started_ms (int | None | Unset):
    """

    id: str
    state: str
    tries: int
    finished_ms: int | None | Unset = UNSET
    loamz_run_id: None | str | Unset = UNSET
    started_ms: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        state = self.state

        tries = self.tries

        finished_ms: int | None | Unset
        if isinstance(self.finished_ms, Unset):
            finished_ms = UNSET
        else:
            finished_ms = self.finished_ms

        loamz_run_id: None | str | Unset
        if isinstance(self.loamz_run_id, Unset):
            loamz_run_id = UNSET
        else:
            loamz_run_id = self.loamz_run_id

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
                "tries": tries,
            }
        )
        if finished_ms is not UNSET:
            field_dict["finished_ms"] = finished_ms
        if loamz_run_id is not UNSET:
            field_dict["loamz_run_id"] = loamz_run_id
        if started_ms is not UNSET:
            field_dict["started_ms"] = started_ms

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        state = d.pop("state")

        tries = d.pop("tries")

        def _parse_finished_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        finished_ms = _parse_finished_ms(d.pop("finished_ms", UNSET))

        def _parse_loamz_run_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        loamz_run_id = _parse_loamz_run_id(d.pop("loamz_run_id", UNSET))

        def _parse_started_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        started_ms = _parse_started_ms(d.pop("started_ms", UNSET))

        step_run_item = cls(
            id=id,
            state=state,
            tries=tries,
            finished_ms=finished_ms,
            loamz_run_id=loamz_run_id,
            started_ms=started_ms,
        )

        step_run_item.additional_properties = d
        return step_run_item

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

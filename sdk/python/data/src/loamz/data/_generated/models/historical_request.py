from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="HistoricalRequest")


@_attrs_define
class HistoricalRequest:
    """
    Attributes:
        entity_table (str): The table of who and when: one row per training example, with the entities' key columns and
            a timestamp.
        output (str): The table to make with each row's features as they were at its timestamp.
        views (list[str]):
        target (None | str | Unset):
        timestamp (str | Unset): The entity table's timestamp column.
    """

    entity_table: str
    output: str
    views: list[str]
    target: None | str | Unset = UNSET
    timestamp: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entity_table = self.entity_table

        output = self.output

        views = self.views

        target: None | str | Unset
        if isinstance(self.target, Unset):
            target = UNSET
        else:
            target = self.target

        timestamp = self.timestamp

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entity_table": entity_table,
                "output": output,
                "views": views,
            }
        )
        if target is not UNSET:
            field_dict["target"] = target
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        entity_table = d.pop("entity_table")

        output = d.pop("output")

        views = cast(list[str], d.pop("views"))

        def _parse_target(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target = _parse_target(d.pop("target", UNSET))

        timestamp = d.pop("timestamp", UNSET)

        historical_request = cls(
            entity_table=entity_table,
            output=output,
            views=views,
            target=target,
            timestamp=timestamp,
        )

        historical_request.additional_properties = d
        return historical_request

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

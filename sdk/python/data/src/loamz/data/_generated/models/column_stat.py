from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ColumnStat")


@_attrs_define
class ColumnStat:
    """One column of the table, over all its files.

    Attributes:
        id (int):
        max_ (None | str):
        min_ (None | str):
        name (str):
        nulls (int | None):
        values (int | None): `None` when some file did not record it: unknown, which is not zero.
    """

    id: int
    max_: None | str
    min_: None | str
    name: str
    nulls: int | None
    values: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        max_: None | str
        max_ = self.max_

        min_: None | str
        min_ = self.min_

        name = self.name

        nulls: int | None
        nulls = self.nulls

        values: int | None
        values = self.values

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "max": max_,
                "min": min_,
                "name": name,
                "nulls": nulls,
                "values": values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_max_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        max_ = _parse_max_(d.pop("max"))

        def _parse_min_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        min_ = _parse_min_(d.pop("min"))

        name = d.pop("name")

        def _parse_nulls(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        nulls = _parse_nulls(d.pop("nulls"))

        def _parse_values(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        values = _parse_values(d.pop("values"))

        column_stat = cls(
            id=id,
            max_=max_,
            min_=min_,
            name=name,
            nulls=nulls,
            values=values,
        )

        column_stat.additional_properties = d
        return column_stat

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

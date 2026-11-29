from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TableSnapshot")


@_attrs_define
class TableSnapshot:
    """
    Attributes:
        at_ms (int | None):
        files (None | str):
        id (str):
        operation (None | str):
        records (None | str):
    """

    at_ms: int | None
    files: None | str
    id: str
    operation: None | str
    records: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at_ms: int | None
        at_ms = self.at_ms

        files: None | str
        files = self.files

        id = self.id

        operation: None | str
        operation = self.operation

        records: None | str
        records = self.records

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "at_ms": at_ms,
                "files": files,
                "id": id,
                "operation": operation,
                "records": records,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_at_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        at_ms = _parse_at_ms(d.pop("at_ms"))

        def _parse_files(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        files = _parse_files(d.pop("files"))

        id = d.pop("id")

        def _parse_operation(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        operation = _parse_operation(d.pop("operation"))

        def _parse_records(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        records = _parse_records(d.pop("records"))

        table_snapshot = cls(
            at_ms=at_ms,
            files=files,
            id=id,
            operation=operation,
            records=records,
        )

        table_snapshot.additional_properties = d
        return table_snapshot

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

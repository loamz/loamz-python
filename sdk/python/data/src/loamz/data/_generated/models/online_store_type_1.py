from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.online_store_type_1_state import OnlineStoreType1State

T = TypeVar("T", bound="OnlineStoreType1")


@_attrs_define
class OnlineStoreType1:
    """
    Attributes:
        entities (int):
        state (OnlineStoreType1State):
        written_ms (int | None):
    """

    entities: int
    state: OnlineStoreType1State
    written_ms: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entities = self.entities

        state = self.state.value

        written_ms: int | None
        written_ms = self.written_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entities": entities,
                "state": state,
                "written_ms": written_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        entities = d.pop("entities")

        state = OnlineStoreType1State(d.pop("state"))

        def _parse_written_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        written_ms = _parse_written_ms(d.pop("written_ms"))

        online_store_type_1 = cls(
            entities=entities,
            state=state,
            written_ms=written_ms,
        )

        online_store_type_1.additional_properties = d
        return online_store_type_1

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

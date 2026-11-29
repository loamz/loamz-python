from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.stream_event_type_3_type import StreamEventType3Type

T = TypeVar("T", bound="StreamEventType3")


@_attrs_define
class StreamEventType3:
    """
    Attributes:
        id (str):
        name (str):
        ok (bool):
        output (str):
        type_ (StreamEventType3Type):
    """

    id: str
    name: str
    ok: bool
    output: str
    type_: StreamEventType3Type
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        ok = self.ok

        output = self.output

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "ok": ok,
                "output": output,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        ok = d.pop("ok")

        output = d.pop("output")

        type_ = StreamEventType3Type(d.pop("type"))

        stream_event_type_3 = cls(
            id=id,
            name=name,
            ok=ok,
            output=output,
            type_=type_,
        )

        stream_event_type_3.additional_properties = d
        return stream_event_type_3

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

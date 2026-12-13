from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.stream_event_type_0_type import StreamEventType0Type

T = TypeVar("T", bound="StreamEventType0")


@_attrs_define
class StreamEventType0:
    """The agent has read a message: it is now part of the conversation, behind everything that was said before.

    Attributes:
        cause (str): `message`, `schedule`, `timer` or `event`.
        created_ms (int):
        files (list[str]):
        id (str):
        text (str):
        type_ (StreamEventType0Type):
    """

    cause: str
    created_ms: int
    files: list[str]
    id: str
    text: str
    type_: StreamEventType0Type
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cause = self.cause

        created_ms = self.created_ms

        files = self.files

        id = self.id

        text = self.text

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cause": cause,
                "created_ms": created_ms,
                "files": files,
                "id": id,
                "text": text,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        cause = d.pop("cause")

        created_ms = d.pop("created_ms")

        files = cast(list[str], d.pop("files"))

        id = d.pop("id")

        text = d.pop("text")

        type_ = StreamEventType0Type(d.pop("type"))

        stream_event_type_0 = cls(
            cause=cause,
            created_ms=created_ms,
            files=files,
            id=id,
            text=text,
            type_=type_,
        )

        stream_event_type_0.additional_properties = d
        return stream_event_type_0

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

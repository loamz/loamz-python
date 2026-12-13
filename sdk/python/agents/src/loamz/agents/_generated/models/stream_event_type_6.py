from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.stream_event_type_6_type import StreamEventType6Type

T = TypeVar("T", bound="StreamEventType6")


@_attrs_define
class StreamEventType6:
    """
    Attributes:
        cached_tokens (int): The part of the input that the model provider still had from an earlier request.
        input_tokens (int):
        output_tokens (int):
        text (str):
        type_ (StreamEventType6Type):
    """

    cached_tokens: int
    input_tokens: int
    output_tokens: int
    text: str
    type_: StreamEventType6Type
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cached_tokens = self.cached_tokens

        input_tokens = self.input_tokens

        output_tokens = self.output_tokens

        text = self.text

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cached_tokens": cached_tokens,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "text": text,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        cached_tokens = d.pop("cached_tokens")

        input_tokens = d.pop("input_tokens")

        output_tokens = d.pop("output_tokens")

        text = d.pop("text")

        type_ = StreamEventType6Type(d.pop("type"))

        stream_event_type_6 = cls(
            cached_tokens=cached_tokens,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            text=text,
            type_=type_,
        )

        stream_event_type_6.additional_properties = d
        return stream_event_type_6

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

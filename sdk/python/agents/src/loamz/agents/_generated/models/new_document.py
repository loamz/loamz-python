from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="NewDocument")


@_attrs_define
class NewDocument:
    """
    Attributes:
        source (str):
        text (str):
    """

    source: str
    text: str

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "source": source,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        source = d.pop("source")

        text = d.pop("text")

        new_document = cls(
            source=source,
            text=text,
        )

        return new_document

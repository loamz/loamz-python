from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Passage")


@_attrs_define
class Passage:
    """
    Attributes:
        path (str):
        score (float):
        section (str):
        source (str):
        strategy (str):
        text (str):
    """

    path: str
    score: float
    section: str
    source: str
    strategy: str
    text: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        score = self.score

        section = self.section

        source = self.source

        strategy = self.strategy

        text = self.text

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "path": path,
                "score": score,
                "section": section,
                "source": source,
                "strategy": strategy,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        path = d.pop("path")

        score = d.pop("score")

        section = d.pop("section")

        source = d.pop("source")

        strategy = d.pop("strategy")

        text = d.pop("text")

        passage = cls(
            path=path,
            score=score,
            section=section,
            source=source,
            strategy=strategy,
            text=text,
        )

        passage.additional_properties = d
        return passage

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Section")


@_attrs_define
class Section:
    """
    Attributes:
        level (int):
        node_id (str):
        parent_id (str):
        path (str):
        score (float):
        source (str):
        strategy (str):
        text (str):
        title (str):
    """

    level: int
    node_id: str
    parent_id: str
    path: str
    score: float
    source: str
    strategy: str
    text: str
    title: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level = self.level

        node_id = self.node_id

        parent_id = self.parent_id

        path = self.path

        score = self.score

        source = self.source

        strategy = self.strategy

        text = self.text

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "node_id": node_id,
                "parent_id": parent_id,
                "path": path,
                "score": score,
                "source": source,
                "strategy": strategy,
                "text": text,
                "title": title,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        level = d.pop("level")

        node_id = d.pop("node_id")

        parent_id = d.pop("parent_id")

        path = d.pop("path")

        score = d.pop("score")

        source = d.pop("source")

        strategy = d.pop("strategy")

        text = d.pop("text")

        title = d.pop("title")

        section = cls(
            level=level,
            node_id=node_id,
            parent_id=parent_id,
            path=path,
            score=score,
            source=source,
            strategy=strategy,
            text=text,
            title=title,
        )

        section.additional_properties = d
        return section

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

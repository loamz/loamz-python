from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_strategy_type_2_kind import KnowledgeStrategyType2Kind

T = TypeVar("T", bound="KnowledgeStrategyType2")


@_attrs_define
class KnowledgeStrategyType2:
    """Entities and relations a chat endpoint of the gateway reads out of each chunk.

    Attributes:
        extractor (str):
        kind (KnowledgeStrategyType2Kind):
    """

    extractor: str
    kind: KnowledgeStrategyType2Kind
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        extractor = self.extractor

        kind = self.kind.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "extractor": extractor,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        extractor = d.pop("extractor")

        kind = KnowledgeStrategyType2Kind(d.pop("kind"))

        knowledge_strategy_type_2 = cls(
            extractor=extractor,
            kind=kind,
        )

        knowledge_strategy_type_2.additional_properties = d
        return knowledge_strategy_type_2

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

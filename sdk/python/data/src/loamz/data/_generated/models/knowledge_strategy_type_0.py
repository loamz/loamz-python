from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_strategy_type_0_kind import KnowledgeStrategyType0Kind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.knowledge_chunking import KnowledgeChunking


T = TypeVar("T", bound="KnowledgeStrategyType0")


@_attrs_define
class KnowledgeStrategyType0:
    """
    Attributes:
        kind (KnowledgeStrategyType0Kind):
        chunk (KnowledgeChunking | Unset):
    """

    kind: KnowledgeStrategyType0Kind
    chunk: KnowledgeChunking | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        chunk: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chunk, Unset):
            chunk = self.chunk.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
            }
        )
        if chunk is not UNSET:
            field_dict["chunk"] = chunk

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.knowledge_chunking import KnowledgeChunking

        d = dict(src_dict)
        kind = KnowledgeStrategyType0Kind(d.pop("kind"))

        _chunk = d.pop("chunk", UNSET)
        chunk: KnowledgeChunking | Unset
        if isinstance(_chunk, Unset):
            chunk = UNSET
        else:
            chunk = KnowledgeChunking.from_dict(_chunk)

        knowledge_strategy_type_0 = cls(
            kind=kind,
            chunk=chunk,
        )

        knowledge_strategy_type_0.additional_properties = d
        return knowledge_strategy_type_0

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

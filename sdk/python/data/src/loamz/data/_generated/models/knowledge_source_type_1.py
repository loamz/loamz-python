from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_source_type_1_kind import KnowledgeSourceType1Kind

T = TypeVar("T", bound="KnowledgeSourceType1")


@_attrs_define
class KnowledgeSourceType1:
    """
    Attributes:
        id_column (str):
        kind (KnowledgeSourceType1Kind):
        path (str):
        text_column (str):
    """

    id_column: str
    kind: KnowledgeSourceType1Kind
    path: str
    text_column: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id_column = self.id_column

        kind = self.kind.value

        path = self.path

        text_column = self.text_column

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id_column": id_column,
                "kind": kind,
                "path": path,
                "text_column": text_column,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id_column = d.pop("id_column")

        kind = KnowledgeSourceType1Kind(d.pop("kind"))

        path = d.pop("path")

        text_column = d.pop("text_column")

        knowledge_source_type_1 = cls(
            id_column=id_column,
            kind=kind,
            path=path,
            text_column=text_column,
        )

        knowledge_source_type_1.additional_properties = d
        return knowledge_source_type_1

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

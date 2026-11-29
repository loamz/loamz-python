from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.knowledge_source_type_0_kind import KnowledgeSourceType0Kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="KnowledgeSourceType0")


@_attrs_define
class KnowledgeSourceType0:
    """
    Attributes:
        kind (KnowledgeSourceType0Kind):
        path (str):
        globs (list[str] | Unset):
    """

    kind: KnowledgeSourceType0Kind
    path: str
    globs: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        path = self.path

        globs: list[str] | Unset = UNSET
        if not isinstance(self.globs, Unset):
            globs = self.globs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "path": path,
            }
        )
        if globs is not UNSET:
            field_dict["globs"] = globs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = KnowledgeSourceType0Kind(d.pop("kind"))

        path = d.pop("path")

        globs = cast(list[str], d.pop("globs", UNSET))

        knowledge_source_type_0 = cls(
            kind=kind,
            path=path,
            globs=globs,
        )

        knowledge_source_type_0.additional_properties = d
        return knowledge_source_type_0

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

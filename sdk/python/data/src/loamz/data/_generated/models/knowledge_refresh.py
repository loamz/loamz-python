from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.knowledge_refresh_mode import KnowledgeRefreshMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="KnowledgeRefresh")


@_attrs_define
class KnowledgeRefresh:
    """
    Attributes:
        mode (KnowledgeRefreshMode | Unset): When an index is made again: when a person asks (`manual`), or when the
            server finds that a source's files changed (`on_change`: a check
            every 15 minutes, as the knowledge base's owner, at most twice an hour).
    """

    mode: KnowledgeRefreshMode | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if mode is not UNSET:
            field_dict["mode"] = mode

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _mode = d.pop("mode", UNSET)
        mode: KnowledgeRefreshMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = KnowledgeRefreshMode(_mode)

        knowledge_refresh = cls(
            mode=mode,
        )

        return knowledge_refresh

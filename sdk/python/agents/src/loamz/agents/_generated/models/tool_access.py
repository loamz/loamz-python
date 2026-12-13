from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ToolAccess")


@_attrs_define
class ToolAccess:
    """Which version may use its tools.

    Attributes:
        version (int): A version of the agent; from then on that version runs, until this is changed or taken back.
    """

    version: int

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        version = d.pop("version")

        tool_access = cls(
            version=version,
        )

        return tool_access

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.call_arguments import CallArguments


T = TypeVar("T", bound="Call")


@_attrs_define
class Call:
    """
    Attributes:
        arguments (CallArguments):
        wait_s (int | None | Unset):
    """

    arguments: CallArguments
    wait_s: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        arguments = self.arguments.to_dict()

        wait_s: int | None | Unset
        if isinstance(self.wait_s, Unset):
            wait_s = UNSET
        else:
            wait_s = self.wait_s

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "arguments": arguments,
            }
        )
        if wait_s is not UNSET:
            field_dict["wait_s"] = wait_s

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.call_arguments import CallArguments

        d = dict(src_dict)
        arguments = CallArguments.from_dict(d.pop("arguments"))

        def _parse_wait_s(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        wait_s = _parse_wait_s(d.pop("wait_s", UNSET))

        call = cls(
            arguments=arguments,
            wait_s=wait_s,
        )

        return call

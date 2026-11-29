from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GatewayGrantRequest")


@_attrs_define
class GatewayGrantRequest:
    """
    Attributes:
        principal (str):
        can (None | str | Unset):
    """

    principal: str
    can: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        principal = self.principal

        can: None | str | Unset
        if isinstance(self.can, Unset):
            can = UNSET
        else:
            can = self.can

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "principal": principal,
            }
        )
        if can is not UNSET:
            field_dict["can"] = can

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        principal = d.pop("principal")

        def _parse_can(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        can = _parse_can(d.pop("can", UNSET))

        gateway_grant_request = cls(
            principal=principal,
            can=can,
        )

        return gateway_grant_request

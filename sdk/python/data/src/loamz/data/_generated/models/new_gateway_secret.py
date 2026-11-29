from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="NewGatewaySecret")


@_attrs_define
class NewGatewaySecret:
    """
    Attributes:
        api_key (str):
        name (str):
        provider (str):
        api_base (None | str | Unset):
    """

    api_key: str
    name: str
    provider: str
    api_base: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        name = self.name

        provider = self.provider

        api_base: None | str | Unset
        if isinstance(self.api_base, Unset):
            api_base = UNSET
        else:
            api_base = self.api_base

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "api_key": api_key,
                "name": name,
                "provider": provider,
            }
        )
        if api_base is not UNSET:
            field_dict["api_base"] = api_base

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        api_key = d.pop("api_key")

        name = d.pop("name")

        provider = d.pop("provider")

        def _parse_api_base(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        api_base = _parse_api_base(d.pop("api_base", UNSET))

        new_gateway_secret = cls(
            api_key=api_key,
            name=name,
            provider=provider,
            api_base=api_base,
        )

        return new_gateway_secret

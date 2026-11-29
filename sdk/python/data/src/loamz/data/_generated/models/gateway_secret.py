from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GatewaySecret")


@_attrs_define
class GatewaySecret:
    """
    Attributes:
        api_base (None | str):
        created_ms (int | None):
        last_used_ms (int | None):
        name (None | str):
        provider (None | str):
    """

    api_base: None | str
    created_ms: int | None
    last_used_ms: int | None
    name: None | str
    provider: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_base: None | str
        api_base = self.api_base

        created_ms: int | None
        created_ms = self.created_ms

        last_used_ms: int | None
        last_used_ms = self.last_used_ms

        name: None | str
        name = self.name

        provider: None | str
        provider = self.provider

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "api_base": api_base,
                "created_ms": created_ms,
                "last_used_ms": last_used_ms,
                "name": name,
                "provider": provider,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_api_base(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        api_base = _parse_api_base(d.pop("api_base"))

        def _parse_created_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        created_ms = _parse_created_ms(d.pop("created_ms"))

        def _parse_last_used_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        last_used_ms = _parse_last_used_ms(d.pop("last_used_ms"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_provider(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider = _parse_provider(d.pop("provider"))

        gateway_secret = cls(
            api_base=api_base,
            created_ms=created_ms,
            last_used_ms=last_used_ms,
            name=name,
            provider=provider,
        )

        gateway_secret.additional_properties = d
        return gateway_secret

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

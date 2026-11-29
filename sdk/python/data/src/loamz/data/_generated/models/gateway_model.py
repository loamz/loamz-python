from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GatewayModel")


@_attrs_define
class GatewayModel:
    """
    Attributes:
        fallback_order (int | None):
        model (None | str):
        provider (None | str):
        secret (None | str):
        weight (float | None):
    """

    fallback_order: int | None
    model: None | str
    provider: None | str
    secret: None | str
    weight: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fallback_order: int | None
        fallback_order = self.fallback_order

        model: None | str
        model = self.model

        provider: None | str
        provider = self.provider

        secret: None | str
        secret = self.secret

        weight: float | None
        weight = self.weight

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fallback_order": fallback_order,
                "model": model,
                "provider": provider,
                "secret": secret,
                "weight": weight,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_fallback_order(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        fallback_order = _parse_fallback_order(d.pop("fallback_order"))

        def _parse_model(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        model = _parse_model(d.pop("model"))

        def _parse_provider(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider = _parse_provider(d.pop("provider"))

        def _parse_secret(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        secret = _parse_secret(d.pop("secret"))

        def _parse_weight(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        weight = _parse_weight(d.pop("weight"))

        gateway_model = cls(
            fallback_order=fallback_order,
            model=model,
            provider=provider,
            secret=secret,
            weight=weight,
        )

        gateway_model.additional_properties = d
        return gateway_model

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

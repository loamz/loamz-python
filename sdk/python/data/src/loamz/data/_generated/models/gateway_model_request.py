from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GatewayModelRequest")


@_attrs_define
class GatewayModelRequest:
    """
    Attributes:
        model (str):
        provider (str):
        secret (str):
        fallback_order (int | None | Unset):
        weight (float | None | Unset):
    """

    model: str
    provider: str
    secret: str
    fallback_order: int | None | Unset = UNSET
    weight: float | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        provider = self.provider

        secret = self.secret

        fallback_order: int | None | Unset
        if isinstance(self.fallback_order, Unset):
            fallback_order = UNSET
        else:
            fallback_order = self.fallback_order

        weight: float | None | Unset
        if isinstance(self.weight, Unset):
            weight = UNSET
        else:
            weight = self.weight

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "model": model,
                "provider": provider,
                "secret": secret,
            }
        )
        if fallback_order is not UNSET:
            field_dict["fallback_order"] = fallback_order
        if weight is not UNSET:
            field_dict["weight"] = weight

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        model = d.pop("model")

        provider = d.pop("provider")

        secret = d.pop("secret")

        def _parse_fallback_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fallback_order = _parse_fallback_order(d.pop("fallback_order", UNSET))

        def _parse_weight(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        weight = _parse_weight(d.pop("weight", UNSET))

        gateway_model_request = cls(
            model=model,
            provider=provider,
            secret=secret,
            fallback_order=fallback_order,
            weight=weight,
        )

        return gateway_model_request

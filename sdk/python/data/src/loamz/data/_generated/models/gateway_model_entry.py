from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GatewayModelEntry")


@_attrs_define
class GatewayModelEntry:
    """
    Attributes:
        budget_left_usd (float | None):
        id (None | str):
        kind (str):
        model (None | str):
        object_ (str):
        provider (None | str):
    """

    budget_left_usd: float | None
    id: None | str
    kind: str
    model: None | str
    object_: str
    provider: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        budget_left_usd: float | None
        budget_left_usd = self.budget_left_usd

        id: None | str
        id = self.id

        kind = self.kind

        model: None | str
        model = self.model

        object_ = self.object_

        provider: None | str
        provider = self.provider

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "budget_left_usd": budget_left_usd,
                "id": id,
                "kind": kind,
                "model": model,
                "object": object_,
                "provider": provider,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_budget_left_usd(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        budget_left_usd = _parse_budget_left_usd(d.pop("budget_left_usd"))

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        kind = d.pop("kind")

        def _parse_model(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        model = _parse_model(d.pop("model"))

        object_ = d.pop("object")

        def _parse_provider(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider = _parse_provider(d.pop("provider"))

        gateway_model_entry = cls(
            budget_left_usd=budget_left_usd,
            id=id,
            kind=kind,
            model=model,
            object_=object_,
            provider=provider,
        )

        gateway_model_entry.additional_properties = d
        return gateway_model_entry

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

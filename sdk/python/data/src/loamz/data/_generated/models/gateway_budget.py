from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GatewayBudget")


@_attrs_define
class GatewayBudget:
    """
    Attributes:
        action (str):
        amount_usd (float):
        id (str):
        period (str):
        resets_ms (int):
        scope (str):
        spent_usd (float):
        target (None | str):
    """

    action: str
    amount_usd: float
    id: str
    period: str
    resets_ms: int
    scope: str
    spent_usd: float
    target: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        amount_usd = self.amount_usd

        id = self.id

        period = self.period

        resets_ms = self.resets_ms

        scope = self.scope

        spent_usd = self.spent_usd

        target: None | str
        target = self.target

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action": action,
                "amount_usd": amount_usd,
                "id": id,
                "period": period,
                "resets_ms": resets_ms,
                "scope": scope,
                "spent_usd": spent_usd,
                "target": target,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        action = d.pop("action")

        amount_usd = d.pop("amount_usd")

        id = d.pop("id")

        period = d.pop("period")

        resets_ms = d.pop("resets_ms")

        scope = d.pop("scope")

        spent_usd = d.pop("spent_usd")

        def _parse_target(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target = _parse_target(d.pop("target"))

        gateway_budget = cls(
            action=action,
            amount_usd=amount_usd,
            id=id,
            period=period,
            resets_ms=resets_ms,
            scope=scope,
            spent_usd=spent_usd,
            target=target,
        )

        gateway_budget.additional_properties = d
        return gateway_budget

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

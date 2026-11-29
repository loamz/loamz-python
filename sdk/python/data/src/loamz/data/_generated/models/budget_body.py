from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BudgetBody")


@_attrs_define
class BudgetBody:
    """
    Attributes:
        action (str):
        amount_usd (float):
        period (str):
        scope (str):
        id (None | str | Unset):
        target (None | str | Unset):
    """

    action: str
    amount_usd: float
    period: str
    scope: str
    id: None | str | Unset = UNSET
    target: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        amount_usd = self.amount_usd

        period = self.period

        scope = self.scope

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        target: None | str | Unset
        if isinstance(self.target, Unset):
            target = UNSET
        else:
            target = self.target

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
                "amount_usd": amount_usd,
                "period": period,
                "scope": scope,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if target is not UNSET:
            field_dict["target"] = target

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        action = d.pop("action")

        amount_usd = d.pop("amount_usd")

        period = d.pop("period")

        scope = d.pop("scope")

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_target(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target = _parse_target(d.pop("target", UNSET))

        budget_body = cls(
            action=action,
            amount_usd=amount_usd,
            period=period,
            scope=scope,
            id=id,
            target=target,
        )

        return budget_body

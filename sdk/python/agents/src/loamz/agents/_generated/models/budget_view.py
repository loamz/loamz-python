from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BudgetView")


@_attrs_define
class BudgetView:
    """
    Attributes:
        used_tokens (int): Tokens used in the window, with what runs that are going hold back.
        window_days (int):
        limit_tokens (int | None | Unset): The most tokens the workspace may use in the window; absent when it is not
            limited.
    """

    used_tokens: int
    window_days: int
    limit_tokens: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        used_tokens = self.used_tokens

        window_days = self.window_days

        limit_tokens: int | None | Unset
        if isinstance(self.limit_tokens, Unset):
            limit_tokens = UNSET
        else:
            limit_tokens = self.limit_tokens

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "used_tokens": used_tokens,
                "window_days": window_days,
            }
        )
        if limit_tokens is not UNSET:
            field_dict["limit_tokens"] = limit_tokens

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        used_tokens = d.pop("used_tokens")

        window_days = d.pop("window_days")

        def _parse_limit_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit_tokens = _parse_limit_tokens(d.pop("limit_tokens", UNSET))

        budget_view = cls(
            used_tokens=used_tokens,
            window_days=window_days,
            limit_tokens=limit_tokens,
        )

        budget_view.additional_properties = d
        return budget_view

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WindowView")


@_attrs_define
class WindowView:
    """
    Attributes:
        hours (int): How long the window is.
        used_tokens (int): Tokens used in the window, with what runs that are going hold back.
        window (str): `5h`, `week` or `month`.
        limit_tokens (int | None | Unset): The most tokens the workspace may use in the window; absent when it is not
            limited.
    """

    hours: int
    used_tokens: int
    window: str
    limit_tokens: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hours = self.hours

        used_tokens = self.used_tokens

        window = self.window

        limit_tokens: int | None | Unset
        if isinstance(self.limit_tokens, Unset):
            limit_tokens = UNSET
        else:
            limit_tokens = self.limit_tokens

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hours": hours,
                "used_tokens": used_tokens,
                "window": window,
            }
        )
        if limit_tokens is not UNSET:
            field_dict["limit_tokens"] = limit_tokens

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        hours = d.pop("hours")

        used_tokens = d.pop("used_tokens")

        window = d.pop("window")

        def _parse_limit_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit_tokens = _parse_limit_tokens(d.pop("limit_tokens", UNSET))

        window_view = cls(
            hours=hours,
            used_tokens=used_tokens,
            window=window,
            limit_tokens=limit_tokens,
        )

        window_view.additional_properties = d
        return window_view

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.audience_view import AudienceView
from ..types import UNSET, Unset

T = TypeVar("T", bound="AlwaysOnView")


@_attrs_define
class AlwaysOnView:
    """How an always-on agent is set up.

    Attributes:
        audience (AudienceView): Who may write to an always-on agent, read what it says, and ask it something.
        owner (str):
        paused (bool): Switched off: nothing wakes it, and what would have woken it waits.
        tools_approved_by (None | str | Unset):
        tools_approved_version (int | None | Unset): The agent version an admin let use its tools, as the workspace's
            identity; left out when none, and then it has only the tools
            for its own session and for asking other agents.
    """

    audience: AudienceView
    owner: str
    paused: bool
    tools_approved_by: None | str | Unset = UNSET
    tools_approved_version: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audience = self.audience.value

        owner = self.owner

        paused = self.paused

        tools_approved_by: None | str | Unset
        if isinstance(self.tools_approved_by, Unset):
            tools_approved_by = UNSET
        else:
            tools_approved_by = self.tools_approved_by

        tools_approved_version: int | None | Unset
        if isinstance(self.tools_approved_version, Unset):
            tools_approved_version = UNSET
        else:
            tools_approved_version = self.tools_approved_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "audience": audience,
                "owner": owner,
                "paused": paused,
            }
        )
        if tools_approved_by is not UNSET:
            field_dict["tools_approved_by"] = tools_approved_by
        if tools_approved_version is not UNSET:
            field_dict["tools_approved_version"] = tools_approved_version

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        audience = AudienceView(d.pop("audience"))

        owner = d.pop("owner")

        paused = d.pop("paused")

        def _parse_tools_approved_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tools_approved_by = _parse_tools_approved_by(d.pop("tools_approved_by", UNSET))

        def _parse_tools_approved_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tools_approved_version = _parse_tools_approved_version(
            d.pop("tools_approved_version", UNSET)
        )

        always_on_view = cls(
            audience=audience,
            owner=owner,
            paused=paused,
            tools_approved_by=tools_approved_by,
            tools_approved_version=tools_approved_version,
        )

        always_on_view.additional_properties = d
        return always_on_view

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

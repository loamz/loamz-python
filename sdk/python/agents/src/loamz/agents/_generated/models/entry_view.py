from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EntryView")


@_attrs_define
class EntryView:
    """One change, as it was recorded.

    Attributes:
        action (str): What was done, such as `agent.create` or `workflow.approve`.
        actor (str): Who did it (the Keycloak subject).
        at_ms (int):
        detail (str):
        seq (int): Its place in the workspace's chain, from 1.
        target (str): What it was done to (an id).
    """

    action: str
    actor: str
    at_ms: int
    detail: str
    seq: int
    target: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        actor = self.actor

        at_ms = self.at_ms

        detail = self.detail

        seq = self.seq

        target = self.target

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action": action,
                "actor": actor,
                "at_ms": at_ms,
                "detail": detail,
                "seq": seq,
                "target": target,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        action = d.pop("action")

        actor = d.pop("actor")

        at_ms = d.pop("at_ms")

        detail = d.pop("detail")

        seq = d.pop("seq")

        target = d.pop("target")

        entry_view = cls(
            action=action,
            actor=actor,
            at_ms=at_ms,
            detail=detail,
            seq=seq,
            target=target,
        )

        entry_view.additional_properties = d
        return entry_view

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

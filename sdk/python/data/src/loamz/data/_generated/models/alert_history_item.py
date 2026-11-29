from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AlertHistoryItem")


@_attrs_define
class AlertHistoryItem:
    """
    Attributes:
        alert_id (str):
        checked_ms (int):
        error (str):
        id (str):
        notified (bool):
        value (str):
        verdict (str):
        workspace_id (str):
    """

    alert_id: str
    checked_ms: int
    error: str
    id: str
    notified: bool
    value: str
    verdict: str
    workspace_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alert_id = self.alert_id

        checked_ms = self.checked_ms

        error = self.error

        id = self.id

        notified = self.notified

        value = self.value

        verdict = self.verdict

        workspace_id = self.workspace_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alert_id": alert_id,
                "checked_ms": checked_ms,
                "error": error,
                "id": id,
                "notified": notified,
                "value": value,
                "verdict": verdict,
                "workspace_id": workspace_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        alert_id = d.pop("alert_id")

        checked_ms = d.pop("checked_ms")

        error = d.pop("error")

        id = d.pop("id")

        notified = d.pop("notified")

        value = d.pop("value")

        verdict = d.pop("verdict")

        workspace_id = d.pop("workspace_id")

        alert_history_item = cls(
            alert_id=alert_id,
            checked_ms=checked_ms,
            error=error,
            id=id,
            notified=notified,
            value=value,
            verdict=verdict,
            workspace_id=workspace_id,
        )

        alert_history_item.additional_properties = d
        return alert_history_item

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

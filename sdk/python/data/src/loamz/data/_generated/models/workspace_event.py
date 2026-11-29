from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.event_subject import EventSubject


T = TypeVar("T", bound="WorkspaceEvent")


@_attrs_define
class WorkspaceEvent:
    """
    Attributes:
        detail (str):
        id (str):
        kind (str):
        subject (EventSubject):
        ts_ms (int):
    """

    detail: str
    id: str
    kind: str
    subject: EventSubject
    ts_ms: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        id = self.id

        kind = self.kind

        subject = self.subject.to_dict()

        ts_ms = self.ts_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "detail": detail,
                "id": id,
                "kind": kind,
                "subject": subject,
                "ts_ms": ts_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.event_subject import EventSubject

        d = dict(src_dict)
        detail = d.pop("detail")

        id = d.pop("id")

        kind = d.pop("kind")

        subject = EventSubject.from_dict(d.pop("subject"))

        ts_ms = d.pop("ts_ms")

        workspace_event = cls(
            detail=detail,
            id=id,
            kind=kind,
            subject=subject,
            ts_ms=ts_ms,
        )

        workspace_event.additional_properties = d
        return workspace_event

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

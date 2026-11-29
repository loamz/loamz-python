from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.message_view import MessageView


T = TypeVar("T", bound="ThreadDetail")


@_attrs_define
class ThreadDetail:
    """A thread and everything said in it.

    Attributes:
        agent_id (str):
        created_ms (int):
        id (str):
        messages (list[MessageView]):
        title (str):
        updated_ms (int):
    """

    agent_id: str
    created_ms: int
    id: str
    messages: list[MessageView]
    title: str
    updated_ms: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        created_ms = self.created_ms

        id = self.id

        messages = []
        for messages_item_data in self.messages:
            messages_item = messages_item_data.to_dict()
            messages.append(messages_item)

        title = self.title

        updated_ms = self.updated_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_id": agent_id,
                "created_ms": created_ms,
                "id": id,
                "messages": messages,
                "title": title,
                "updated_ms": updated_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.message_view import MessageView

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        created_ms = d.pop("created_ms")

        id = d.pop("id")

        messages = []
        _messages = d.pop("messages")
        for messages_item_data in _messages:
            messages_item = MessageView.from_dict(messages_item_data)

            messages.append(messages_item)

        title = d.pop("title")

        updated_ms = d.pop("updated_ms")

        thread_detail = cls(
            agent_id=agent_id,
            created_ms=created_ms,
            id=id,
            messages=messages,
            title=title,
            updated_ms=updated_ms,
        )

        thread_detail.additional_properties = d
        return thread_detail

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

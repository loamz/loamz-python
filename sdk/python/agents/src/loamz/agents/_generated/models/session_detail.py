from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_state import SessionState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ask_view import AskView
    from ..models.message_view import MessageView


T = TypeVar("T", bound="SessionDetail")


@_attrs_define
class SessionDetail:
    """A conversation and everything said in it.

    Attributes:
        agent_id (str): The agent it talks to; empty for the plain assistant.
        created_ms (int):
        id (str):
        title (str): What was first said in it, until it is renamed.
        updated_ms (int):
        asks (list[AskView]):
        live (int): Pass this to the stream as `after`: it goes on where this leaves off, and begins with what is being
            written now.
        messages (list[MessageView]):
        state (SessionState): How a conversation stands.
        failure (None | str | Unset):
    """

    agent_id: str
    created_ms: int
    id: str
    title: str
    updated_ms: int
    asks: list[AskView]
    live: int
    messages: list[MessageView]
    state: SessionState
    failure: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        created_ms = self.created_ms

        id = self.id

        title = self.title

        updated_ms = self.updated_ms

        asks = []
        for asks_item_data in self.asks:
            asks_item = asks_item_data.to_dict()
            asks.append(asks_item)

        live = self.live

        messages = []
        for messages_item_data in self.messages:
            messages_item = messages_item_data.to_dict()
            messages.append(messages_item)

        state = self.state.value

        failure: None | str | Unset
        if isinstance(self.failure, Unset):
            failure = UNSET
        else:
            failure = self.failure

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_id": agent_id,
                "created_ms": created_ms,
                "id": id,
                "title": title,
                "updated_ms": updated_ms,
                "asks": asks,
                "live": live,
                "messages": messages,
                "state": state,
            }
        )
        if failure is not UNSET:
            field_dict["failure"] = failure

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ask_view import AskView
        from ..models.message_view import MessageView

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        created_ms = d.pop("created_ms")

        id = d.pop("id")

        title = d.pop("title")

        updated_ms = d.pop("updated_ms")

        asks = []
        _asks = d.pop("asks")
        for asks_item_data in _asks:
            asks_item = AskView.from_dict(asks_item_data)

            asks.append(asks_item)

        live = d.pop("live")

        messages = []
        _messages = d.pop("messages")
        for messages_item_data in _messages:
            messages_item = MessageView.from_dict(messages_item_data)

            messages.append(messages_item)

        state = SessionState(d.pop("state"))

        def _parse_failure(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        failure = _parse_failure(d.pop("failure", UNSET))

        session_detail = cls(
            agent_id=agent_id,
            created_ms=created_ms,
            id=id,
            title=title,
            updated_ms=updated_ms,
            asks=asks,
            live=live,
            messages=messages,
            state=state,
            failure=failure,
        )

        session_detail.additional_properties = d
        return session_detail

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

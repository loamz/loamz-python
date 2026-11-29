from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tool_call_view import ToolCallView


T = TypeVar("T", bound="MessageView")


@_attrs_define
class MessageView:
    """One thing said in a thread, or done in it.

    Attributes:
        calls (list[ToolCallView]): The tools the assistant asked for in this turn.
        created_ms (int):
        failed (bool): For a `tool` message: the call did not succeed.
        id (str):
        role (str): `user`, `assistant`, or `tool` (a tool's answer).
        text (str):
        call_id (None | str | Unset): For a `tool` message: the call it answers.
    """

    calls: list[ToolCallView]
    created_ms: int
    failed: bool
    id: str
    role: str
    text: str
    call_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        calls = []
        for calls_item_data in self.calls:
            calls_item = calls_item_data.to_dict()
            calls.append(calls_item)

        created_ms = self.created_ms

        failed = self.failed

        id = self.id

        role = self.role

        text = self.text

        call_id: None | str | Unset
        if isinstance(self.call_id, Unset):
            call_id = UNSET
        else:
            call_id = self.call_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "calls": calls,
                "created_ms": created_ms,
                "failed": failed,
                "id": id,
                "role": role,
                "text": text,
            }
        )
        if call_id is not UNSET:
            field_dict["call_id"] = call_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.tool_call_view import ToolCallView

        d = dict(src_dict)
        calls = []
        _calls = d.pop("calls")
        for calls_item_data in _calls:
            calls_item = ToolCallView.from_dict(calls_item_data)

            calls.append(calls_item)

        created_ms = d.pop("created_ms")

        failed = d.pop("failed")

        id = d.pop("id")

        role = d.pop("role")

        text = d.pop("text")

        def _parse_call_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        call_id = _parse_call_id(d.pop("call_id", UNSET))

        message_view = cls(
            calls=calls,
            created_ms=created_ms,
            failed=failed,
            id=id,
            role=role,
            text=text,
            call_id=call_id,
        )

        message_view.additional_properties = d
        return message_view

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

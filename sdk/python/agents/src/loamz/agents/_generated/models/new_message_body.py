from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NewMessageBody")


@_attrs_define
class NewMessageBody:
    """What the person says.

    Attributes:
        text (str): What is said; may be empty when files are sent.
        files (list[str] | Unset): Files to send with it, by their path in the conversation's folder (volume
            `chat-{session}`), uploaded before. At most 8,
            20 MiB together. The model sees pictures and small PDFs as they are, and reads the text of other documents.
        id (None | str | Unset): The client's own id for the message, such as a UUID: sent again with the same id, it
            counts once. Left out, every request is a new
            message.
    """

    text: str
    files: list[str] | Unset = UNSET
    id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        files: list[str] | Unset = UNSET
        if not isinstance(self.files, Unset):
            files = self.files

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "text": text,
            }
        )
        if files is not UNSET:
            field_dict["files"] = files
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        text = d.pop("text")

        files = cast(list[str], d.pop("files", UNSET))

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        new_message_body = cls(
            text=text,
            files=files,
            id=id,
        )

        new_message_body.additional_properties = d
        return new_message_body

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

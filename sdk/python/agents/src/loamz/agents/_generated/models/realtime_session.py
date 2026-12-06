from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RealtimeSession")


@_attrs_define
class RealtimeSession:
    """
    Attributes:
        client_secret (str): Used once by the browser to open its live voice session with the provider; it expires soon.
        expires_at (int): When the secret expires, in seconds since 1970.
        model (str):
    """

    client_secret: str
    expires_at: int
    model: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_secret = self.client_secret

        expires_at = self.expires_at

        model = self.model

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "client_secret": client_secret,
                "expires_at": expires_at,
                "model": model,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        client_secret = d.pop("client_secret")

        expires_at = d.pop("expires_at")

        model = d.pop("model")

        realtime_session = cls(
            client_secret=client_secret,
            expires_at=expires_at,
            model=model,
        )

        realtime_session.additional_properties = d
        return realtime_session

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

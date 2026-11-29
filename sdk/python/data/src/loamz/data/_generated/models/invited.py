from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Invited")


@_attrs_define
class Invited:
    """Someone just added to an organization.

    Attributes:
        email (str):
        subject (str):
        temporary_password (None | str | Unset): Set only when the person was made now: shown once, and changed at the
            first sign-in.
    """

    email: str
    subject: str
    temporary_password: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        subject = self.subject

        temporary_password: None | str | Unset
        if isinstance(self.temporary_password, Unset):
            temporary_password = UNSET
        else:
            temporary_password = self.temporary_password

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "subject": subject,
            }
        )
        if temporary_password is not UNSET:
            field_dict["temporary_password"] = temporary_password

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        email = d.pop("email")

        subject = d.pop("subject")

        def _parse_temporary_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        temporary_password = _parse_temporary_password(
            d.pop("temporary_password", UNSET)
        )

        invited = cls(
            email=email,
            subject=subject,
            temporary_password=temporary_password,
        )

        invited.additional_properties = d
        return invited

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

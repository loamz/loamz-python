from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="OrgMembership")


@_attrs_define
class OrgMembership:
    """An organization the caller belongs to.

    Attributes:
        account_admin (bool):
        alias (str):
        has_account (bool): Whether Data has an account for it yet.
        id (str):
        kind (str): `org` (a Keycloak organization) or `personal` (one person's own space).
    """

    account_admin: bool
    alias: str
    has_account: bool
    id: str
    kind: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_admin = self.account_admin

        alias = self.alias

        has_account = self.has_account

        id = self.id

        kind = self.kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_admin": account_admin,
                "alias": alias,
                "has_account": has_account,
                "id": id,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        account_admin = d.pop("account_admin")

        alias = d.pop("alias")

        has_account = d.pop("has_account")

        id = d.pop("id")

        kind = d.pop("kind")

        org_membership = cls(
            account_admin=account_admin,
            alias=alias,
            has_account=has_account,
            id=id,
            kind=kind,
        )

        org_membership.additional_properties = d
        return org_membership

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

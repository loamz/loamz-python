from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Workspace")


@_attrs_define
class Workspace:
    """
    Attributes:
        account_admin (bool):
        admin (bool):
        created_ms (int):
        id (str):
        name (str):
        org_id (str):
        role (str):
        person_admin (bool | None | Unset): Only in the answer for one workspace: whether the person is an admin of it,
            whoever calls on their behalf. For an agent acting for a
            person the standing above is what both may do together; this is the person's own, which the agent needs to know
            who may see an
            admin's pages (the audit trail, the budget).
    """

    account_admin: bool
    admin: bool
    created_ms: int
    id: str
    name: str
    org_id: str
    role: str
    person_admin: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_admin = self.account_admin

        admin = self.admin

        created_ms = self.created_ms

        id = self.id

        name = self.name

        org_id = self.org_id

        role = self.role

        person_admin: bool | None | Unset
        if isinstance(self.person_admin, Unset):
            person_admin = UNSET
        else:
            person_admin = self.person_admin

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_admin": account_admin,
                "admin": admin,
                "created_ms": created_ms,
                "id": id,
                "name": name,
                "org_id": org_id,
                "role": role,
            }
        )
        if person_admin is not UNSET:
            field_dict["person_admin"] = person_admin

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        account_admin = d.pop("account_admin")

        admin = d.pop("admin")

        created_ms = d.pop("created_ms")

        id = d.pop("id")

        name = d.pop("name")

        org_id = d.pop("org_id")

        role = d.pop("role")

        def _parse_person_admin(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        person_admin = _parse_person_admin(d.pop("person_admin", UNSET))

        workspace = cls(
            account_admin=account_admin,
            admin=admin,
            created_ms=created_ms,
            id=id,
            name=name,
            org_id=org_id,
            role=role,
            person_admin=person_admin,
        )

        workspace.additional_properties = d
        return workspace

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

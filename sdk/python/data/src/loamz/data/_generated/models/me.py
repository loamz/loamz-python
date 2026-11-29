from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.org_membership import OrgMembership
    from ..models.workspace_membership import WorkspaceMembership


T = TypeVar("T", bound="Me")


@_attrs_define
class Me:
    """Who the token says the caller is.

    Attributes:
        email (str):
        groups (list[str]): Group paths from Keycloak, such as `/finance/analysts`.
        kind (str): `person` or `service`.
        name (str):
        orgs (list[OrgMembership]):
        platform_admin (bool):
        subject (str):
        workspaces (list[WorkspaceMembership]):
        agent (None | str | Unset): The agent acting for the person, if one is.
    """

    email: str
    groups: list[str]
    kind: str
    name: str
    orgs: list[OrgMembership]
    platform_admin: bool
    subject: str
    workspaces: list[WorkspaceMembership]
    agent: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        groups = self.groups

        kind = self.kind

        name = self.name

        orgs = []
        for orgs_item_data in self.orgs:
            orgs_item = orgs_item_data.to_dict()
            orgs.append(orgs_item)

        platform_admin = self.platform_admin

        subject = self.subject

        workspaces = []
        for workspaces_item_data in self.workspaces:
            workspaces_item = workspaces_item_data.to_dict()
            workspaces.append(workspaces_item)

        agent: None | str | Unset
        if isinstance(self.agent, Unset):
            agent = UNSET
        else:
            agent = self.agent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "groups": groups,
                "kind": kind,
                "name": name,
                "orgs": orgs,
                "platform_admin": platform_admin,
                "subject": subject,
                "workspaces": workspaces,
            }
        )
        if agent is not UNSET:
            field_dict["agent"] = agent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.org_membership import OrgMembership
        from ..models.workspace_membership import WorkspaceMembership

        d = dict(src_dict)
        email = d.pop("email")

        groups = cast(list[str], d.pop("groups"))

        kind = d.pop("kind")

        name = d.pop("name")

        orgs = []
        _orgs = d.pop("orgs")
        for orgs_item_data in _orgs:
            orgs_item = OrgMembership.from_dict(orgs_item_data)

            orgs.append(orgs_item)

        platform_admin = d.pop("platform_admin")

        subject = d.pop("subject")

        workspaces = []
        _workspaces = d.pop("workspaces")
        for workspaces_item_data in _workspaces:
            workspaces_item = WorkspaceMembership.from_dict(workspaces_item_data)

            workspaces.append(workspaces_item)

        def _parse_agent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent = _parse_agent(d.pop("agent", UNSET))

        me = cls(
            email=email,
            groups=groups,
            kind=kind,
            name=name,
            orgs=orgs,
            platform_admin=platform_admin,
            subject=subject,
            workspaces=workspaces,
            agent=agent,
        )

        me.additional_properties = d
        return me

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ConnectionKind")


@_attrs_define
class ConnectionKind:
    """A kind of system that a workspace can be connected to, with the words to ask for a connection.

    Attributes:
        address_hint (str):
        address_label (str):
        has_files (bool): Whether knowledge can be imported from its volumes.
        has_parts (bool): Whether an agent is given parts of it, such as catalogs.
        kind (str):
        one_per_workspace (bool): Whether a workspace has at most one of it. Such a connection has no name of its own.
        only_admins_add (bool): Whether only the workspace's admins add one.
        secret_hint (str):
        secret_label (str):
        title (str):
    """

    address_hint: str
    address_label: str
    has_files: bool
    has_parts: bool
    kind: str
    one_per_workspace: bool
    only_admins_add: bool
    secret_hint: str
    secret_label: str
    title: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address_hint = self.address_hint

        address_label = self.address_label

        has_files = self.has_files

        has_parts = self.has_parts

        kind = self.kind

        one_per_workspace = self.one_per_workspace

        only_admins_add = self.only_admins_add

        secret_hint = self.secret_hint

        secret_label = self.secret_label

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address_hint": address_hint,
                "address_label": address_label,
                "has_files": has_files,
                "has_parts": has_parts,
                "kind": kind,
                "one_per_workspace": one_per_workspace,
                "only_admins_add": only_admins_add,
                "secret_hint": secret_hint,
                "secret_label": secret_label,
                "title": title,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        address_hint = d.pop("address_hint")

        address_label = d.pop("address_label")

        has_files = d.pop("has_files")

        has_parts = d.pop("has_parts")

        kind = d.pop("kind")

        one_per_workspace = d.pop("one_per_workspace")

        only_admins_add = d.pop("only_admins_add")

        secret_hint = d.pop("secret_hint")

        secret_label = d.pop("secret_label")

        title = d.pop("title")

        connection_kind = cls(
            address_hint=address_hint,
            address_label=address_label,
            has_files=has_files,
            has_parts=has_parts,
            kind=kind,
            one_per_workspace=one_per_workspace,
            only_admins_add=only_admins_add,
            secret_hint=secret_hint,
            secret_label=secret_label,
            title=title,
        )

        connection_kind.additional_properties = d
        return connection_kind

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

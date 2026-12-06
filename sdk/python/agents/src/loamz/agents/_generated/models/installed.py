from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.installed_permissions import InstalledPermissions


T = TypeVar("T", bound="Installed")


@_attrs_define
class Installed:
    """
    Attributes:
        added_ms (int):
        enabled (bool):
        id (str): The id of the listing.
        permissions (InstalledPermissions):
    """

    added_ms: int
    enabled: bool
    id: str
    permissions: InstalledPermissions
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        added_ms = self.added_ms

        enabled = self.enabled

        id = self.id

        permissions = self.permissions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "added_ms": added_ms,
                "enabled": enabled,
                "id": id,
                "permissions": permissions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.installed_permissions import InstalledPermissions

        d = dict(src_dict)
        added_ms = d.pop("added_ms")

        enabled = d.pop("enabled")

        id = d.pop("id")

        permissions = InstalledPermissions.from_dict(d.pop("permissions"))

        installed = cls(
            added_ms=added_ms,
            enabled=enabled,
            id=id,
            permissions=permissions,
        )

        installed.additional_properties = d
        return installed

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.workspace_volume import WorkspaceVolume


T = TypeVar("T", bound="WorkspaceFiles")


@_attrs_define
class WorkspaceFiles:
    """
    Attributes:
        catalog (str):
        home (WorkspaceVolume):
        schema (str):
        shared (WorkspaceVolume):
    """

    catalog: str
    home: WorkspaceVolume
    schema: str
    shared: WorkspaceVolume
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        catalog = self.catalog

        home = self.home.to_dict()

        schema = self.schema

        shared = self.shared.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "catalog": catalog,
                "home": home,
                "schema": schema,
                "shared": shared,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.workspace_volume import WorkspaceVolume

        d = dict(src_dict)
        catalog = d.pop("catalog")

        home = WorkspaceVolume.from_dict(d.pop("home"))

        schema = d.pop("schema")

        shared = WorkspaceVolume.from_dict(d.pop("shared"))

        workspace_files = cls(
            catalog=catalog,
            home=home,
            schema=schema,
            shared=shared,
        )

        workspace_files.additional_properties = d
        return workspace_files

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

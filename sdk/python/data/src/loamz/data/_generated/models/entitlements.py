from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Entitlements")


@_attrs_define
class Entitlements:
    """The limits of an organization; one that is missing means the server's default.

    Attributes:
        max_active_runs (int | None | Unset):
        max_service_principals (int | None | Unset):
        max_storage_locations (int | None | Unset):
        max_workspaces (int | None | Unset):
    """

    max_active_runs: int | None | Unset = UNSET
    max_service_principals: int | None | Unset = UNSET
    max_storage_locations: int | None | Unset = UNSET
    max_workspaces: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_active_runs: int | None | Unset
        if isinstance(self.max_active_runs, Unset):
            max_active_runs = UNSET
        else:
            max_active_runs = self.max_active_runs

        max_service_principals: int | None | Unset
        if isinstance(self.max_service_principals, Unset):
            max_service_principals = UNSET
        else:
            max_service_principals = self.max_service_principals

        max_storage_locations: int | None | Unset
        if isinstance(self.max_storage_locations, Unset):
            max_storage_locations = UNSET
        else:
            max_storage_locations = self.max_storage_locations

        max_workspaces: int | None | Unset
        if isinstance(self.max_workspaces, Unset):
            max_workspaces = UNSET
        else:
            max_workspaces = self.max_workspaces

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_active_runs is not UNSET:
            field_dict["max_active_runs"] = max_active_runs
        if max_service_principals is not UNSET:
            field_dict["max_service_principals"] = max_service_principals
        if max_storage_locations is not UNSET:
            field_dict["max_storage_locations"] = max_storage_locations
        if max_workspaces is not UNSET:
            field_dict["max_workspaces"] = max_workspaces

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_max_active_runs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_active_runs = _parse_max_active_runs(d.pop("max_active_runs", UNSET))

        def _parse_max_service_principals(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_service_principals = _parse_max_service_principals(
            d.pop("max_service_principals", UNSET)
        )

        def _parse_max_storage_locations(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_storage_locations = _parse_max_storage_locations(
            d.pop("max_storage_locations", UNSET)
        )

        def _parse_max_workspaces(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_workspaces = _parse_max_workspaces(d.pop("max_workspaces", UNSET))

        entitlements = cls(
            max_active_runs=max_active_runs,
            max_service_principals=max_service_principals,
            max_storage_locations=max_storage_locations,
            max_workspaces=max_workspaces,
        )

        entitlements.additional_properties = d
        return entitlements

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

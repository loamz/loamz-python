from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ComputeProvider")


@_attrs_define
class ComputeProvider:
    """A kind of compute this server can create for a workspace.

    Attributes:
        available (bool):
        description (str):
        id (str):
        idle_stop_s (int):
        max_cpu_millis (int):
        max_memory_mb (int):
        name (str):
    """

    available: bool
    description: str
    id: str
    idle_stop_s: int
    max_cpu_millis: int
    max_memory_mb: int
    name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        description = self.description

        id = self.id

        idle_stop_s = self.idle_stop_s

        max_cpu_millis = self.max_cpu_millis

        max_memory_mb = self.max_memory_mb

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "available": available,
                "description": description,
                "id": id,
                "idle_stop_s": idle_stop_s,
                "max_cpu_millis": max_cpu_millis,
                "max_memory_mb": max_memory_mb,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        available = d.pop("available")

        description = d.pop("description")

        id = d.pop("id")

        idle_stop_s = d.pop("idle_stop_s")

        max_cpu_millis = d.pop("max_cpu_millis")

        max_memory_mb = d.pop("max_memory_mb")

        name = d.pop("name")

        compute_provider = cls(
            available=available,
            description=description,
            id=id,
            idle_stop_s=idle_stop_s,
            max_cpu_millis=max_cpu_millis,
            max_memory_mb=max_memory_mb,
            name=name,
        )

        compute_provider.additional_properties = d
        return compute_provider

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

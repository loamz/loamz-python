from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Target")


@_attrs_define
class Target:
    """
    Attributes:
        name (str):
        endpoint (None | str | Unset): For serverless: the https address of the provider's endpoint.
        kind (None | str | Unset): `agent` (default) or `serverless`.
        max_cpu_millis (int | None | Unset):
        max_memory_mb (int | None | Unset):
    """

    name: str
    endpoint: None | str | Unset = UNSET
    kind: None | str | Unset = UNSET
    max_cpu_millis: int | None | Unset = UNSET
    max_memory_mb: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        endpoint: None | str | Unset
        if isinstance(self.endpoint, Unset):
            endpoint = UNSET
        else:
            endpoint = self.endpoint

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        max_cpu_millis: int | None | Unset
        if isinstance(self.max_cpu_millis, Unset):
            max_cpu_millis = UNSET
        else:
            max_cpu_millis = self.max_cpu_millis

        max_memory_mb: int | None | Unset
        if isinstance(self.max_memory_mb, Unset):
            max_memory_mb = UNSET
        else:
            max_memory_mb = self.max_memory_mb

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if kind is not UNSET:
            field_dict["kind"] = kind
        if max_cpu_millis is not UNSET:
            field_dict["max_cpu_millis"] = max_cpu_millis
        if max_memory_mb is not UNSET:
            field_dict["max_memory_mb"] = max_memory_mb

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_endpoint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        endpoint = _parse_endpoint(d.pop("endpoint", UNSET))

        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))

        def _parse_max_cpu_millis(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_cpu_millis = _parse_max_cpu_millis(d.pop("max_cpu_millis", UNSET))

        def _parse_max_memory_mb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_memory_mb = _parse_max_memory_mb(d.pop("max_memory_mb", UNSET))

        target = cls(
            name=name,
            endpoint=endpoint,
            kind=kind,
            max_cpu_millis=max_cpu_millis,
            max_memory_mb=max_memory_mb,
        )

        target.additional_properties = d
        return target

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

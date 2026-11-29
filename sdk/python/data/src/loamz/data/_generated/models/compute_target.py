from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ComputeTarget")


@_attrs_define
class ComputeTarget:
    """
    Attributes:
        created_ms (int):
        id (str):
        kind (str):
        last_seen_ms (int):
        last_used_ms (int):
        max_cpu_millis (int):
        max_memory_mb (int):
        name (str):
        online (bool):
        starting (bool):
        stopped_ms (int):
        secret (None | str | Unset): Returned only when a new machine secret is issued.
    """

    created_ms: int
    id: str
    kind: str
    last_seen_ms: int
    last_used_ms: int
    max_cpu_millis: int
    max_memory_mb: int
    name: str
    online: bool
    starting: bool
    stopped_ms: int
    secret: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_ms = self.created_ms

        id = self.id

        kind = self.kind

        last_seen_ms = self.last_seen_ms

        last_used_ms = self.last_used_ms

        max_cpu_millis = self.max_cpu_millis

        max_memory_mb = self.max_memory_mb

        name = self.name

        online = self.online

        starting = self.starting

        stopped_ms = self.stopped_ms

        secret: None | str | Unset
        if isinstance(self.secret, Unset):
            secret = UNSET
        else:
            secret = self.secret

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_ms": created_ms,
                "id": id,
                "kind": kind,
                "last_seen_ms": last_seen_ms,
                "last_used_ms": last_used_ms,
                "max_cpu_millis": max_cpu_millis,
                "max_memory_mb": max_memory_mb,
                "name": name,
                "online": online,
                "starting": starting,
                "stopped_ms": stopped_ms,
            }
        )
        if secret is not UNSET:
            field_dict["secret"] = secret

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_ms = d.pop("created_ms")

        id = d.pop("id")

        kind = d.pop("kind")

        last_seen_ms = d.pop("last_seen_ms")

        last_used_ms = d.pop("last_used_ms")

        max_cpu_millis = d.pop("max_cpu_millis")

        max_memory_mb = d.pop("max_memory_mb")

        name = d.pop("name")

        online = d.pop("online")

        starting = d.pop("starting")

        stopped_ms = d.pop("stopped_ms")

        def _parse_secret(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        secret = _parse_secret(d.pop("secret", UNSET))

        compute_target = cls(
            created_ms=created_ms,
            id=id,
            kind=kind,
            last_seen_ms=last_seen_ms,
            last_used_ms=last_used_ms,
            max_cpu_millis=max_cpu_millis,
            max_memory_mb=max_memory_mb,
            name=name,
            online=online,
            starting=starting,
            stopped_ms=stopped_ms,
            secret=secret,
        )

        compute_target.additional_properties = d
        return compute_target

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

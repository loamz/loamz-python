from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ingest_source import IngestSource


T = TypeVar("T", bound="IngestRequest")


@_attrs_define
class IngestRequest:
    """Request to ingest data from a connection into an Iceberg table.

    Attributes:
        connection (str):
        source (IngestSource): Ingest source specification.
        target (str):
        key (None | str | Unset):
        mode (str | Unset):
        target_compute (None | str | Unset):
    """

    connection: str
    source: IngestSource
    target: str
    key: None | str | Unset = UNSET
    mode: str | Unset = UNSET
    target_compute: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connection = self.connection

        source = self.source.to_dict()

        target = self.target

        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        mode = self.mode

        target_compute: None | str | Unset
        if isinstance(self.target_compute, Unset):
            target_compute = UNSET
        else:
            target_compute = self.target_compute

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "connection": connection,
                "source": source,
                "target": target,
            }
        )
        if key is not UNSET:
            field_dict["key"] = key
        if mode is not UNSET:
            field_dict["mode"] = mode
        if target_compute is not UNSET:
            field_dict["target_compute"] = target_compute

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ingest_source import IngestSource

        d = dict(src_dict)
        connection = d.pop("connection")

        source = IngestSource.from_dict(d.pop("source"))

        target = d.pop("target")

        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))

        mode = d.pop("mode", UNSET)

        def _parse_target_compute(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_compute = _parse_target_compute(d.pop("target_compute", UNSET))

        ingest_request = cls(
            connection=connection,
            source=source,
            target=target,
            key=key,
            mode=mode,
            target_compute=target_compute,
        )

        ingest_request.additional_properties = d
        return ingest_request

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

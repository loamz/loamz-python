from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ImportRequest")


@_attrs_define
class ImportRequest:
    """What a person asks for to bring a file in as a table. The file is a volume's file (`volume` and `path`), or an
    address that the
    machine downloads (`url`): exactly one of the two.

        Attributes:
            target (str): The table to make or add to, as `catalog.schema.table`.
            format_ (str | Unset): `csv` or `parquet`; left out, it is read from the file's extension.
            mode (str | Unset): `create` (the default: a new table), `append` (add rows to a table that exists) or `replace`
                (swap a table's rows for the
                file's: the table keeps its columns).
            path (str | Unset):
            target_compute (None | str | Unset):
            url (str | Unset): An `https://` address to download instead. A signed address (for a file in a bucket) works:
                it is never shown back.
            volume (str | Unset): The volume that holds the file, and the file's path inside it.
    """

    target: str
    format_: str | Unset = UNSET
    mode: str | Unset = UNSET
    path: str | Unset = UNSET
    target_compute: None | str | Unset = UNSET
    url: str | Unset = UNSET
    volume: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target = self.target

        format_ = self.format_

        mode = self.mode

        path = self.path

        target_compute: None | str | Unset
        if isinstance(self.target_compute, Unset):
            target_compute = UNSET
        else:
            target_compute = self.target_compute

        url = self.url

        volume = self.volume

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "target": target,
            }
        )
        if format_ is not UNSET:
            field_dict["format"] = format_
        if mode is not UNSET:
            field_dict["mode"] = mode
        if path is not UNSET:
            field_dict["path"] = path
        if target_compute is not UNSET:
            field_dict["target_compute"] = target_compute
        if url is not UNSET:
            field_dict["url"] = url
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        target = d.pop("target")

        format_ = d.pop("format", UNSET)

        mode = d.pop("mode", UNSET)

        path = d.pop("path", UNSET)

        def _parse_target_compute(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_compute = _parse_target_compute(d.pop("target_compute", UNSET))

        url = d.pop("url", UNSET)

        volume = d.pop("volume", UNSET)

        import_request = cls(
            target=target,
            format_=format_,
            mode=mode,
            path=path,
            target_compute=target_compute,
            url=url,
            volume=volume,
        )

        import_request.additional_properties = d
        return import_request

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

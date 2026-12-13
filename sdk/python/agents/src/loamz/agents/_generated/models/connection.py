from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Connection")


@_attrs_define
class Connection:
    """
    Attributes:
        created_ms (int):
        has_secret (bool):
        id (str):
        kind (str):
        may_change (bool): Whether the caller may give it another secret or remove it.
        name (str): What its tools are named after: `loamz-data.query`, `mcp.<name>.<tool>`.
        owner (str):
        address (None | str | Unset): Only for whoever may change the connection.
    """

    created_ms: int
    has_secret: bool
    id: str
    kind: str
    may_change: bool
    name: str
    owner: str
    address: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_ms = self.created_ms

        has_secret = self.has_secret

        id = self.id

        kind = self.kind

        may_change = self.may_change

        name = self.name

        owner = self.owner

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_ms": created_ms,
                "has_secret": has_secret,
                "id": id,
                "kind": kind,
                "may_change": may_change,
                "name": name,
                "owner": owner,
            }
        )
        if address is not UNSET:
            field_dict["address"] = address

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_ms = d.pop("created_ms")

        has_secret = d.pop("has_secret")

        id = d.pop("id")

        kind = d.pop("kind")

        may_change = d.pop("may_change")

        name = d.pop("name")

        owner = d.pop("owner")

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        connection = cls(
            created_ms=created_ms,
            has_secret=has_secret,
            id=id,
            kind=kind,
            may_change=may_change,
            name=name,
            owner=owner,
            address=address,
        )

        connection.additional_properties = d
        return connection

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PrincipalCreated")


@_attrs_define
class PrincipalCreated:
    """
    Attributes:
        created_by (str):
        created_ms (int):
        id (str):
        name (str):
        principal (str):
        token (str):
    """

    created_by: str
    created_ms: int
    id: str
    name: str
    principal: str
    token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_by = self.created_by

        created_ms = self.created_ms

        id = self.id

        name = self.name

        principal = self.principal

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_by": created_by,
                "created_ms": created_ms,
                "id": id,
                "name": name,
                "principal": principal,
                "token": token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_by = d.pop("created_by")

        created_ms = d.pop("created_ms")

        id = d.pop("id")

        name = d.pop("name")

        principal = d.pop("principal")

        token = d.pop("token")

        principal_created = cls(
            created_by=created_by,
            created_ms=created_ms,
            id=id,
            name=name,
            principal=principal,
            token=token,
        )

        principal_created.additional_properties = d
        return principal_created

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.identifier import Identifier


T = TypeVar("T", bound="Change")


@_attrs_define
class Change:
    """
    Attributes:
        identifier (Identifier):
        requirements (list[Any] | Unset):
        updates (list[Any] | Unset):
    """

    identifier: Identifier
    requirements: list[Any] | Unset = UNSET
    updates: list[Any] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identifier = self.identifier.to_dict()

        requirements: list[Any] | Unset = UNSET
        if not isinstance(self.requirements, Unset):
            requirements = self.requirements

        updates: list[Any] | Unset = UNSET
        if not isinstance(self.updates, Unset):
            updates = self.updates

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identifier": identifier,
            }
        )
        if requirements is not UNSET:
            field_dict["requirements"] = requirements
        if updates is not UNSET:
            field_dict["updates"] = updates

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.identifier import Identifier

        d = dict(src_dict)
        identifier = Identifier.from_dict(d.pop("identifier"))

        requirements = cast(list[Any], d.pop("requirements", UNSET))

        updates = cast(list[Any], d.pop("updates", UNSET))

        change = cls(
            identifier=identifier,
            requirements=requirements,
            updates=updates,
        )

        change.additional_properties = d
        return change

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

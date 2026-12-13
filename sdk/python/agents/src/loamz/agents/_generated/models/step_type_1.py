from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.step_type_1_kind import StepType1Kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="StepType1")


@_attrs_define
class StepType1:
    """A person decides before anything after it runs. The message may use what a prompt may.

    Attributes:
        id (str): Letters, digits, `_` and `-`; unique in the workflow.
        kind (StepType1Kind):
        message (str):
        needs (list[str] | Unset): The ids of the steps that must have succeeded first.
    """

    id: str
    kind: StepType1Kind
    message: str
    needs: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind.value

        message = self.message

        needs: list[str] | Unset = UNSET
        if not isinstance(self.needs, Unset):
            needs = self.needs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "message": message,
            }
        )
        if needs is not UNSET:
            field_dict["needs"] = needs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        kind = StepType1Kind(d.pop("kind"))

        message = d.pop("message")

        needs = cast(list[str], d.pop("needs", UNSET))

        step_type_1 = cls(
            id=id,
            kind=kind,
            message=message,
            needs=needs,
        )

        step_type_1.additional_properties = d
        return step_type_1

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

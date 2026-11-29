from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.function_parameter_type import FunctionParameterType

T = TypeVar("T", bound="FunctionParameter")


@_attrs_define
class FunctionParameter:
    """
    Attributes:
        description (str):
        name (str):
        required (bool):
        type_ (FunctionParameterType):
    """

    description: str
    name: str
    required: bool
    type_: FunctionParameterType

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        name = self.name

        required = self.required

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "name": name,
                "required": required,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        description = d.pop("description")

        name = d.pop("name")

        required = d.pop("required")

        type_ = FunctionParameterType(d.pop("type"))

        function_parameter = cls(
            description=description,
            name=name,
            required=required,
            type_=type_,
        )

        return function_parameter

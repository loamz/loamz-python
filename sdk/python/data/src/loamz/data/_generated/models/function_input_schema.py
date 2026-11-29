from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.function_input_schema_properties import FunctionInputSchemaProperties


T = TypeVar("T", bound="FunctionInputSchema")


@_attrs_define
class FunctionInputSchema:
    """
    Attributes:
        additional_properties (bool):
        properties (FunctionInputSchemaProperties):
        required (list[str]):
        type_ (str):
    """

    additional_properties: bool
    properties: FunctionInputSchemaProperties
    required: list[str]
    type_: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        additional_properties = self.additional_properties

        properties = self.properties.to_dict()

        required = self.required

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "additionalProperties": additional_properties,
                "properties": properties,
                "required": required,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.function_input_schema_properties import (
            FunctionInputSchemaProperties,
        )

        d = dict(src_dict)
        additional_properties = d.pop("additionalProperties")

        properties = FunctionInputSchemaProperties.from_dict(d.pop("properties"))

        required = cast(list[str], d.pop("required"))

        type_ = d.pop("type")

        function_input_schema = cls(
            additional_properties=additional_properties,
            properties=properties,
            required=required,
            type_=type_,
        )

        function_input_schema.additional_properties = d
        return function_input_schema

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

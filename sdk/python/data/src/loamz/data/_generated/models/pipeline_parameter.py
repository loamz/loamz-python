from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.pipeline_parameter_type import PipelineParameterType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PipelineParameter")


@_attrs_define
class PipelineParameter:
    """
    Attributes:
        name (str):
        type_ (PipelineParameterType):
        default (Any | Unset): Used when a run is not given the value; without one the value is required.
        description (str | Unset):
    """

    name: str
    type_: PipelineParameterType
    default: Any | Unset = UNSET
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_.value

        default = self.default

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "type": type_,
            }
        )
        if default is not UNSET:
            field_dict["default"] = default
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = PipelineParameterType(d.pop("type"))

        default = d.pop("default", UNSET)

        description = d.pop("description", UNSET)

        pipeline_parameter = cls(
            name=name,
            type_=type_,
            default=default,
            description=description,
        )

        return pipeline_parameter

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.function_language import FunctionLanguage

if TYPE_CHECKING:
    from ..models.function_parameter import FunctionParameter


T = TypeVar("T", bound="FunctionDefinition")


@_attrs_define
class FunctionDefinition:
    """
    Attributes:
        body (str):
        description (str):
        language (FunctionLanguage):
        parameters (list[FunctionParameter]):
        reads (list[str]):
    """

    body: str
    description: str
    language: FunctionLanguage
    parameters: list[FunctionParameter]
    reads: list[str]

    def to_dict(self) -> dict[str, Any]:
        body = self.body

        description = self.description

        language = self.language.value

        parameters = []
        for parameters_item_data in self.parameters:
            parameters_item = parameters_item_data.to_dict()
            parameters.append(parameters_item)

        reads = self.reads

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "body": body,
                "description": description,
                "language": language,
                "parameters": parameters,
                "reads": reads,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.function_parameter import FunctionParameter

        d = dict(src_dict)
        body = d.pop("body")

        description = d.pop("description")

        language = FunctionLanguage(d.pop("language"))

        parameters = []
        _parameters = d.pop("parameters")
        for parameters_item_data in _parameters:
            parameters_item = FunctionParameter.from_dict(parameters_item_data)

            parameters.append(parameters_item)

        reads = cast(list[str], d.pop("reads"))

        function_definition = cls(
            body=body,
            description=description,
            language=language,
            parameters=parameters,
            reads=reads,
        )

        return function_definition

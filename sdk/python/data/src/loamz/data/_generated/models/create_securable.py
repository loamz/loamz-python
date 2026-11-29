from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feature_definition import FeatureDefinition
    from ..models.function_definition import FunctionDefinition
    from ..models.knowledge_definition import KnowledgeDefinition
    from ..models.pipeline_definition import PipelineDefinition
    from ..models.serving_definition import ServingDefinition


T = TypeVar("T", bound="CreateSecurable")


@_attrs_define
class CreateSecurable:
    """
    Attributes:
        kind (str):
        name (str):
        classification (str | Unset):
        consistency (str | Unset):
        definition (FeatureDefinition | FunctionDefinition | KnowledgeDefinition | None | PipelineDefinition |
            ServingDefinition | Unset):
        location (None | str | Unset): A catalog only: the name of a storage location to keep its data in.
        parent_id (str | Unset):
        placement (str | Unset):
    """

    kind: str
    name: str
    classification: str | Unset = UNSET
    consistency: str | Unset = UNSET
    definition: (
        FeatureDefinition
        | FunctionDefinition
        | KnowledgeDefinition
        | None
        | PipelineDefinition
        | ServingDefinition
        | Unset
    ) = UNSET
    location: None | str | Unset = UNSET
    parent_id: str | Unset = UNSET
    placement: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.feature_definition import FeatureDefinition
        from ..models.function_definition import FunctionDefinition
        from ..models.knowledge_definition import KnowledgeDefinition
        from ..models.pipeline_definition import PipelineDefinition
        from ..models.serving_definition import ServingDefinition

        kind = self.kind

        name = self.name

        classification = self.classification

        consistency = self.consistency

        definition: dict[str, Any] | None | Unset
        if isinstance(self.definition, Unset):
            definition = UNSET
        elif (
            isinstance(self.definition, FunctionDefinition)
            or isinstance(self.definition, ServingDefinition)
            or isinstance(self.definition, FeatureDefinition)
            or isinstance(self.definition, KnowledgeDefinition)
            or isinstance(self.definition, PipelineDefinition)
        ):
            definition = self.definition.to_dict()
        else:
            definition = self.definition

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        parent_id = self.parent_id

        placement = self.placement

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "name": name,
            }
        )
        if classification is not UNSET:
            field_dict["classification"] = classification
        if consistency is not UNSET:
            field_dict["consistency"] = consistency
        if definition is not UNSET:
            field_dict["definition"] = definition
        if location is not UNSET:
            field_dict["location"] = location
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if placement is not UNSET:
            field_dict["placement"] = placement

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.feature_definition import FeatureDefinition
        from ..models.function_definition import FunctionDefinition
        from ..models.knowledge_definition import KnowledgeDefinition
        from ..models.pipeline_definition import PipelineDefinition
        from ..models.serving_definition import ServingDefinition

        d = dict(src_dict)
        kind = d.pop("kind")

        name = d.pop("name")

        classification = d.pop("classification", UNSET)

        consistency = d.pop("consistency", UNSET)

        def _parse_definition(
            data: object,
        ) -> (
            FeatureDefinition
            | FunctionDefinition
            | KnowledgeDefinition
            | None
            | PipelineDefinition
            | ServingDefinition
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_securable_definition_type_0 = (
                    FunctionDefinition.from_dict(data)
                )

                return componentsschemas_securable_definition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_securable_definition_type_1 = (
                    ServingDefinition.from_dict(data)
                )

                return componentsschemas_securable_definition_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_securable_definition_type_2 = (
                    FeatureDefinition.from_dict(data)
                )

                return componentsschemas_securable_definition_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_securable_definition_type_3 = (
                    KnowledgeDefinition.from_dict(data)
                )

                return componentsschemas_securable_definition_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_securable_definition_type_4 = (
                    PipelineDefinition.from_dict(data)
                )

                return componentsschemas_securable_definition_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                FeatureDefinition
                | FunctionDefinition
                | KnowledgeDefinition
                | None
                | PipelineDefinition
                | ServingDefinition
                | Unset,
                data,
            )

        definition = _parse_definition(d.pop("definition", UNSET))

        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("location", UNSET))

        parent_id = d.pop("parent_id", UNSET)

        placement = d.pop("placement", UNSET)

        create_securable = cls(
            kind=kind,
            name=name,
            classification=classification,
            consistency=consistency,
            definition=definition,
            location=location,
            parent_id=parent_id,
            placement=placement,
        )

        create_securable.additional_properties = d
        return create_securable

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

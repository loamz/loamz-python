from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workflow_definition import WorkflowDefinition


T = TypeVar("T", bound="WorkflowDetail")


@_attrs_define
class WorkflowDetail:
    """
    Attributes:
        created_ms (int):
        id (str):
        latest_version (int):
        mine (bool):
        name (str):
        published_version (int): The version people run; 0 when none is published.
        updated_ms (int):
        definition (None | Unset | WorkflowDefinition):
    """

    created_ms: int
    id: str
    latest_version: int
    mine: bool
    name: str
    published_version: int
    updated_ms: int
    definition: None | Unset | WorkflowDefinition = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_definition import WorkflowDefinition

        created_ms = self.created_ms

        id = self.id

        latest_version = self.latest_version

        mine = self.mine

        name = self.name

        published_version = self.published_version

        updated_ms = self.updated_ms

        definition: dict[str, Any] | None | Unset
        if isinstance(self.definition, Unset):
            definition = UNSET
        elif isinstance(self.definition, WorkflowDefinition):
            definition = self.definition.to_dict()
        else:
            definition = self.definition

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_ms": created_ms,
                "id": id,
                "latest_version": latest_version,
                "mine": mine,
                "name": name,
                "published_version": published_version,
                "updated_ms": updated_ms,
            }
        )
        if definition is not UNSET:
            field_dict["definition"] = definition

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.workflow_definition import WorkflowDefinition

        d = dict(src_dict)
        created_ms = d.pop("created_ms")

        id = d.pop("id")

        latest_version = d.pop("latest_version")

        mine = d.pop("mine")

        name = d.pop("name")

        published_version = d.pop("published_version")

        updated_ms = d.pop("updated_ms")

        def _parse_definition(data: object) -> None | Unset | WorkflowDefinition:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                definition_type_0 = WorkflowDefinition.from_dict(data)

                return definition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WorkflowDefinition, data)

        definition = _parse_definition(d.pop("definition", UNSET))

        workflow_detail = cls(
            created_ms=created_ms,
            id=id,
            latest_version=latest_version,
            mine=mine,
            name=name,
            published_version=published_version,
            updated_ms=updated_ms,
            definition=definition,
        )

        workflow_detail.additional_properties = d
        return workflow_detail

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

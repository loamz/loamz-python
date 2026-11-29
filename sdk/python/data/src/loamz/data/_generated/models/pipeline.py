from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pipeline_definition import PipelineDefinition


T = TypeVar("T", bound="Pipeline")


@_attrs_define
class Pipeline:
    """
    Attributes:
        definition (PipelineDefinition):
        id (str):
        name (str):
        owner (str):
        paused (bool):
        schedule (None | str):
        state (str):
    """

    definition: PipelineDefinition
    id: str
    name: str
    owner: str
    paused: bool
    schedule: None | str
    state: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        definition = self.definition.to_dict()

        id = self.id

        name = self.name

        owner = self.owner

        paused = self.paused

        schedule: None | str
        schedule = self.schedule

        state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "definition": definition,
                "id": id,
                "name": name,
                "owner": owner,
                "paused": paused,
                "schedule": schedule,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pipeline_definition import PipelineDefinition

        d = dict(src_dict)
        definition = PipelineDefinition.from_dict(d.pop("definition"))

        id = d.pop("id")

        name = d.pop("name")

        owner = d.pop("owner")

        paused = d.pop("paused")

        def _parse_schedule(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        schedule = _parse_schedule(d.pop("schedule"))

        state = d.pop("state")

        pipeline = cls(
            definition=definition,
            id=id,
            name=name,
            owner=owner,
            paused=paused,
            schedule=schedule,
            state=state,
        )

        pipeline.additional_properties = d
        return pipeline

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

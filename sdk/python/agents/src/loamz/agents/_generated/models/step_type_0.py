from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.step_type_0_kind import StepType0Kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="StepType0")


@_attrs_define
class StepType0:
    """An agent answers the prompt. The prompt may use `{{ input.x }}` and `{{ steps.<id>.output }}`.

    Attributes:
        agent_id (str):
        id (str): Letters, digits, `_` and `-`; unique in the workflow.
        kind (StepType0Kind):
        prompt (str):
        needs (list[str] | Unset): The ids of the steps that must have succeeded first.
    """

    agent_id: str
    id: str
    kind: StepType0Kind
    prompt: str
    needs: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        id = self.id

        kind = self.kind.value

        prompt = self.prompt

        needs: list[str] | Unset = UNSET
        if not isinstance(self.needs, Unset):
            needs = self.needs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_id": agent_id,
                "id": id,
                "kind": kind,
                "prompt": prompt,
            }
        )
        if needs is not UNSET:
            field_dict["needs"] = needs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        id = d.pop("id")

        kind = StepType0Kind(d.pop("kind"))

        prompt = d.pop("prompt")

        needs = cast(list[str], d.pop("needs", UNSET))

        step_type_0 = cls(
            agent_id=agent_id,
            id=id,
            kind=kind,
            prompt=prompt,
            needs=needs,
        )

        step_type_0.additional_properties = d
        return step_type_0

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

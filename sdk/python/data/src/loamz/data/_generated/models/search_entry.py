from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SearchEntry")


@_attrs_define
class SearchEntry:
    """
    Attributes:
        classification (str):
        consistency (str):
        created_ms (int):
        description (None | str):
        id (str):
        kind (str):
        name (str):
        owner (str):
        parent_id (str):
        placement (str):
        tags (list[str]):
        path (str):
    """

    classification: str
    consistency: str
    created_ms: int
    description: None | str
    id: str
    kind: str
    name: str
    owner: str
    parent_id: str
    placement: str
    tags: list[str]
    path: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        classification = self.classification

        consistency = self.consistency

        created_ms = self.created_ms

        description: None | str
        description = self.description

        id = self.id

        kind = self.kind

        name = self.name

        owner = self.owner

        parent_id = self.parent_id

        placement = self.placement

        tags = self.tags

        path = self.path

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "classification": classification,
                "consistency": consistency,
                "created_ms": created_ms,
                "description": description,
                "id": id,
                "kind": kind,
                "name": name,
                "owner": owner,
                "parent_id": parent_id,
                "placement": placement,
                "tags": tags,
                "path": path,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        classification = d.pop("classification")

        consistency = d.pop("consistency")

        created_ms = d.pop("created_ms")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        id = d.pop("id")

        kind = d.pop("kind")

        name = d.pop("name")

        owner = d.pop("owner")

        parent_id = d.pop("parent_id")

        placement = d.pop("placement")

        tags = cast(list[str], d.pop("tags"))

        path = d.pop("path")

        search_entry = cls(
            classification=classification,
            consistency=consistency,
            created_ms=created_ms,
            description=description,
            id=id,
            kind=kind,
            name=name,
            owner=owner,
            parent_id=parent_id,
            placement=placement,
            tags=tags,
            path=path,
        )

        search_entry.additional_properties = d
        return search_entry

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

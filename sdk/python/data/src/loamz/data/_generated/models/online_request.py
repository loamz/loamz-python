from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.online_request_entities_item import OnlineRequestEntitiesItem


T = TypeVar("T", bound="OnlineRequest")


@_attrs_define
class OnlineRequest:
    """
    Attributes:
        entities (list[OnlineRequestEntitiesItem]):
        views (list[str]):
    """

    entities: list[OnlineRequestEntitiesItem]
    views: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entities = []
        for entities_item_data in self.entities:
            entities_item = entities_item_data.to_dict()
            entities.append(entities_item)

        views = self.views

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entities": entities,
                "views": views,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.online_request_entities_item import OnlineRequestEntitiesItem

        d = dict(src_dict)
        entities = []
        _entities = d.pop("entities")
        for entities_item_data in _entities:
            entities_item = OnlineRequestEntitiesItem.from_dict(entities_item_data)

            entities.append(entities_item)

        views = cast(list[str], d.pop("views"))

        online_request = cls(
            entities=entities,
            views=views,
        )

        online_request.additional_properties = d
        return online_request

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

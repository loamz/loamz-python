from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.gateway_model import GatewayModel


T = TypeVar("T", bound="GatewayEndpoint")


@_attrs_define
class GatewayEndpoint:
    """
    Attributes:
        created_ms (int | None):
        description (str):
        id (str):
        kind (str):
        models (list[GatewayModel]):
        name (None | str):
        used_by (int):
    """

    created_ms: int | None
    description: str
    id: str
    kind: str
    models: list[GatewayModel]
    name: None | str
    used_by: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_ms: int | None
        created_ms = self.created_ms

        description = self.description

        id = self.id

        kind = self.kind

        models = []
        for models_item_data in self.models:
            models_item = models_item_data.to_dict()
            models.append(models_item)

        name: None | str
        name = self.name

        used_by = self.used_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_ms": created_ms,
                "description": description,
                "id": id,
                "kind": kind,
                "models": models,
                "name": name,
                "used_by": used_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.gateway_model import GatewayModel

        d = dict(src_dict)

        def _parse_created_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        created_ms = _parse_created_ms(d.pop("created_ms"))

        description = d.pop("description")

        id = d.pop("id")

        kind = d.pop("kind")

        models = []
        _models = d.pop("models")
        for models_item_data in _models:
            models_item = GatewayModel.from_dict(models_item_data)

            models.append(models_item)

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        used_by = d.pop("used_by")

        gateway_endpoint = cls(
            created_ms=created_ms,
            description=description,
            id=id,
            kind=kind,
            models=models,
            name=name,
            used_by=used_by,
        )

        gateway_endpoint.additional_properties = d
        return gateway_endpoint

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

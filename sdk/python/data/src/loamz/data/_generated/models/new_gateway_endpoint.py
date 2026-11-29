from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_model_request import GatewayModelRequest


T = TypeVar("T", bound="NewGatewayEndpoint")


@_attrs_define
class NewGatewayEndpoint:
    """
    Attributes:
        models (list[GatewayModelRequest]):
        name (str):
        description (str | Unset):
        kind (None | str | Unset):
    """

    models: list[GatewayModelRequest]
    name: str
    description: str | Unset = UNSET
    kind: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        models = []
        for models_item_data in self.models:
            models_item = models_item_data.to_dict()
            models.append(models_item)

        name = self.name

        description = self.description

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "models": models,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if kind is not UNSET:
            field_dict["kind"] = kind

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.gateway_model_request import GatewayModelRequest

        d = dict(src_dict)
        models = []
        _models = d.pop("models")
        for models_item_data in _models:
            models_item = GatewayModelRequest.from_dict(models_item_data)

            models.append(models_item)

        name = d.pop("name")

        description = d.pop("description", UNSET)

        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))

        new_gateway_endpoint = cls(
            models=models,
            name=name,
            description=description,
            kind=kind,
        )

        return new_gateway_endpoint

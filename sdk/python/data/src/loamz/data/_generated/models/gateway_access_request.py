from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.gateway_grant_request import GatewayGrantRequest


T = TypeVar("T", bound="GatewayAccessRequest")


@_attrs_define
class GatewayAccessRequest:
    """
    Attributes:
        principals (list[GatewayGrantRequest]):
    """

    principals: list[GatewayGrantRequest]

    def to_dict(self) -> dict[str, Any]:
        principals = []
        for principals_item_data in self.principals:
            principals_item = principals_item_data.to_dict()
            principals.append(principals_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "principals": principals,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.gateway_grant_request import GatewayGrantRequest

        d = dict(src_dict)
        principals = []
        _principals = d.pop("principals")
        for principals_item_data in _principals:
            principals_item = GatewayGrantRequest.from_dict(principals_item_data)

            principals.append(principals_item)

        gateway_access_request = cls(
            principals=principals,
        )

        return gateway_access_request

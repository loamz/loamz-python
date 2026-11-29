from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.iceberg_namespace_properties import IcebergNamespaceProperties


T = TypeVar("T", bound="IcebergNamespace")


@_attrs_define
class IcebergNamespace:
    """
    Attributes:
        namespace (list[str]):
        properties (IcebergNamespaceProperties):
    """

    namespace: list[str]
    properties: IcebergNamespaceProperties
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        namespace = self.namespace

        properties = self.properties.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "namespace": namespace,
                "properties": properties,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.iceberg_namespace_properties import IcebergNamespaceProperties

        d = dict(src_dict)
        namespace = cast(list[str], d.pop("namespace"))

        properties = IcebergNamespaceProperties.from_dict(d.pop("properties"))

        iceberg_namespace = cls(
            namespace=namespace,
            properties=properties,
        )

        iceberg_namespace.additional_properties = d
        return iceberg_namespace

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

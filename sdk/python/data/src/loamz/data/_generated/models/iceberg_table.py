from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.iceberg_table_config import IcebergTableConfig
    from ..models.iceberg_table_metadata import IcebergTableMetadata


T = TypeVar("T", bound="IcebergTable")


@_attrs_define
class IcebergTable:
    """
    Attributes:
        config (IcebergTableConfig):
        metadata (IcebergTableMetadata): The Iceberg v2 metadata object.
        metadata_location (str):
    """

    config: IcebergTableConfig
    metadata: IcebergTableMetadata
    metadata_location: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        metadata = self.metadata.to_dict()

        metadata_location = self.metadata_location

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "config": config,
                "metadata": metadata,
                "metadata-location": metadata_location,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.iceberg_table_config import IcebergTableConfig
        from ..models.iceberg_table_metadata import IcebergTableMetadata

        d = dict(src_dict)
        config = IcebergTableConfig.from_dict(d.pop("config"))

        metadata = IcebergTableMetadata.from_dict(d.pop("metadata"))

        metadata_location = d.pop("metadata-location")

        iceberg_table = cls(
            config=config,
            metadata=metadata,
            metadata_location=metadata_location,
        )

        iceberg_table.additional_properties = d
        return iceberg_table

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

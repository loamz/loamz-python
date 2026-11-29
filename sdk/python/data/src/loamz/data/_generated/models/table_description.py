from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.table_column import TableColumn
    from ..models.table_description_properties_type_0 import (
        TableDescriptionPropertiesType0,
    )
    from ..models.table_snapshot import TableSnapshot
    from ..models.table_statistics import TableStatistics


T = TypeVar("T", bound="TableDescription")


@_attrs_define
class TableDescription:
    """
    Attributes:
        columns (list[TableColumn]):
        current_snapshot (str):
        format_ (str):
        location (str):
        properties (None | TableDescriptionPropertiesType0):
        snapshots (list[TableSnapshot]):
        stats (TableStatistics):
    """

    columns: list[TableColumn]
    current_snapshot: str
    format_: str
    location: str
    properties: None | TableDescriptionPropertiesType0
    snapshots: list[TableSnapshot]
    stats: TableStatistics
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.table_description_properties_type_0 import (
            TableDescriptionPropertiesType0,
        )

        columns = []
        for columns_item_data in self.columns:
            columns_item = columns_item_data.to_dict()
            columns.append(columns_item)

        current_snapshot = self.current_snapshot

        format_ = self.format_

        location = self.location

        properties: dict[str, Any] | None
        if isinstance(self.properties, TableDescriptionPropertiesType0):
            properties = self.properties.to_dict()
        else:
            properties = self.properties

        snapshots = []
        for snapshots_item_data in self.snapshots:
            snapshots_item = snapshots_item_data.to_dict()
            snapshots.append(snapshots_item)

        stats = self.stats.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "columns": columns,
                "current_snapshot": current_snapshot,
                "format": format_,
                "location": location,
                "properties": properties,
                "snapshots": snapshots,
                "stats": stats,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.table_column import TableColumn
        from ..models.table_description_properties_type_0 import (
            TableDescriptionPropertiesType0,
        )
        from ..models.table_snapshot import TableSnapshot
        from ..models.table_statistics import TableStatistics

        d = dict(src_dict)
        columns = []
        _columns = d.pop("columns")
        for columns_item_data in _columns:
            columns_item = TableColumn.from_dict(columns_item_data)

            columns.append(columns_item)

        current_snapshot = d.pop("current_snapshot")

        format_ = d.pop("format")

        location = d.pop("location")

        def _parse_properties(data: object) -> None | TableDescriptionPropertiesType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                properties_type_0 = TableDescriptionPropertiesType0.from_dict(data)

                return properties_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TableDescriptionPropertiesType0, data)

        properties = _parse_properties(d.pop("properties"))

        snapshots = []
        _snapshots = d.pop("snapshots")
        for snapshots_item_data in _snapshots:
            snapshots_item = TableSnapshot.from_dict(snapshots_item_data)

            snapshots.append(snapshots_item)

        stats = TableStatistics.from_dict(d.pop("stats"))

        table_description = cls(
            columns=columns,
            current_snapshot=current_snapshot,
            format_=format_,
            location=location,
            properties=properties,
            snapshots=snapshots,
            stats=stats,
        )

        table_description.additional_properties = d
        return table_description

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

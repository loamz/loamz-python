from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.new_table_column import NewTableColumn


T = TypeVar("T", bound="MakeTable")


@_attrs_define
class MakeTable:
    """
    Attributes:
        columns (list[NewTableColumn]):
        name (str):
        parent_id (str):
        classification (str | Unset):
    """

    columns: list[NewTableColumn]
    name: str
    parent_id: str
    classification: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        columns = []
        for columns_item_data in self.columns:
            columns_item = columns_item_data.to_dict()
            columns.append(columns_item)

        name = self.name

        parent_id = self.parent_id

        classification = self.classification

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "columns": columns,
                "name": name,
                "parent_id": parent_id,
            }
        )
        if classification is not UNSET:
            field_dict["classification"] = classification

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.new_table_column import NewTableColumn

        d = dict(src_dict)
        columns = []
        _columns = d.pop("columns")
        for columns_item_data in _columns:
            columns_item = NewTableColumn.from_dict(columns_item_data)

            columns.append(columns_item)

        name = d.pop("name")

        parent_id = d.pop("parent_id")

        classification = d.pop("classification", UNSET)

        make_table = cls(
            columns=columns,
            name=name,
            parent_id=parent_id,
            classification=classification,
        )

        make_table.additional_properties = d
        return make_table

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

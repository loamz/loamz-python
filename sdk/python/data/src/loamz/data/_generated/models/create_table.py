from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateTable")


@_attrs_define
class CreateTable:
    """
    Attributes:
        name (str):
        schema (Any):
        partition_spec (Any | Unset):
        properties (Any | Unset):
        stage_create (bool | Unset):
        write_order (Any | Unset):
    """

    name: str
    schema: Any
    partition_spec: Any | Unset = UNSET
    properties: Any | Unset = UNSET
    stage_create: bool | Unset = UNSET
    write_order: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        schema = self.schema

        partition_spec = self.partition_spec

        properties = self.properties

        stage_create = self.stage_create

        write_order = self.write_order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "schema": schema,
            }
        )
        if partition_spec is not UNSET:
            field_dict["partition-spec"] = partition_spec
        if properties is not UNSET:
            field_dict["properties"] = properties
        if stage_create is not UNSET:
            field_dict["stage-create"] = stage_create
        if write_order is not UNSET:
            field_dict["write-order"] = write_order

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        schema = d.pop("schema")

        partition_spec = d.pop("partition-spec", UNSET)

        properties = d.pop("properties", UNSET)

        stage_create = d.pop("stage-create", UNSET)

        write_order = d.pop("write-order", UNSET)

        create_table = cls(
            name=name,
            schema=schema,
            partition_spec=partition_spec,
            properties=properties,
            stage_create=stage_create,
            write_order=write_order,
        )

        create_table.additional_properties = d
        return create_table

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

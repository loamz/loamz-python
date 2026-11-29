from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.iceberg_config_defaults import IcebergConfigDefaults
    from ..models.iceberg_config_overrides import IcebergConfigOverrides


T = TypeVar("T", bound="IcebergConfig")


@_attrs_define
class IcebergConfig:
    """
    Attributes:
        defaults (IcebergConfigDefaults):
        overrides (IcebergConfigOverrides):
    """

    defaults: IcebergConfigDefaults
    overrides: IcebergConfigOverrides
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        defaults = self.defaults.to_dict()

        overrides = self.overrides.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "defaults": defaults,
                "overrides": overrides,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.iceberg_config_defaults import IcebergConfigDefaults
        from ..models.iceberg_config_overrides import IcebergConfigOverrides

        d = dict(src_dict)
        defaults = IcebergConfigDefaults.from_dict(d.pop("defaults"))

        overrides = IcebergConfigOverrides.from_dict(d.pop("overrides"))

        iceberg_config = cls(
            defaults=defaults,
            overrides=overrides,
        )

        iceberg_config.additional_properties = d
        return iceberg_config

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

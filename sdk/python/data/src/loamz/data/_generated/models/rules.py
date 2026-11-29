from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rules_masks import RulesMasks


T = TypeVar("T", bound="Rules")


@_attrs_define
class Rules:
    """
    Attributes:
        masks (RulesMasks | Unset):
        row_filter (str | Unset):
    """

    masks: RulesMasks | Unset = UNSET
    row_filter: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        masks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.masks, Unset):
            masks = self.masks.to_dict()

        row_filter = self.row_filter

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if masks is not UNSET:
            field_dict["masks"] = masks
        if row_filter is not UNSET:
            field_dict["row_filter"] = row_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rules_masks import RulesMasks

        d = dict(src_dict)
        _masks = d.pop("masks", UNSET)
        masks: RulesMasks | Unset
        if isinstance(_masks, Unset):
            masks = UNSET
        else:
            masks = RulesMasks.from_dict(_masks)

        row_filter = d.pop("row_filter", UNSET)

        rules = cls(
            masks=masks,
            row_filter=row_filter,
        )

        rules.additional_properties = d
        return rules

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

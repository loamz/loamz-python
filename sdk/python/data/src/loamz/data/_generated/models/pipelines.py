from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.list_summary import ListSummary
    from ..models.pipeline_summary_item import PipelineSummaryItem


T = TypeVar("T", bound="Pipelines")


@_attrs_define
class Pipelines:
    """
    Attributes:
        items (list[PipelineSummaryItem]):
        summary (ListSummary): The counts above the list, over every pipeline the caller can see.
    """

    items: list[PipelineSummaryItem]
    summary: ListSummary
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        summary = self.summary.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "summary": summary,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.list_summary import ListSummary
        from ..models.pipeline_summary_item import PipelineSummaryItem

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = PipelineSummaryItem.from_dict(items_item_data)

            items.append(items_item)

        summary = ListSummary.from_dict(d.pop("summary"))

        pipelines = cls(
            items=items,
            summary=summary,
        )

        pipelines.additional_properties = d
        return pipelines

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

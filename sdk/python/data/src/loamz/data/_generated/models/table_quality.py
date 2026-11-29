from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.quality_check import QualityCheck
    from ..models.quality_history import QualityHistory


T = TypeVar("T", bound="TableQuality")


@_attrs_define
class TableQuality:
    """
    Attributes:
        checks (list[QualityCheck]):
        history (list[QualityHistory]):
        table_id (str):
    """

    checks: list[QualityCheck]
    history: list[QualityHistory]
    table_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checks = []
        for checks_item_data in self.checks:
            checks_item = checks_item_data.to_dict()
            checks.append(checks_item)

        history = []
        for history_item_data in self.history:
            history_item = history_item_data.to_dict()
            history.append(history_item)

        table_id = self.table_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checks": checks,
                "history": history,
                "table_id": table_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quality_check import QualityCheck
        from ..models.quality_history import QualityHistory

        d = dict(src_dict)
        checks = []
        _checks = d.pop("checks")
        for checks_item_data in _checks:
            checks_item = QualityCheck.from_dict(checks_item_data)

            checks.append(checks_item)

        history = []
        _history = d.pop("history")
        for history_item_data in _history:
            history_item = QualityHistory.from_dict(history_item_data)

            history.append(history_item)

        table_id = d.pop("table_id")

        table_quality = cls(
            checks=checks,
            history=history,
            table_id=table_id,
        )

        table_quality.additional_properties = d
        return table_quality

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

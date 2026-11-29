from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="QualityResult")


@_attrs_define
class QualityResult:
    """
    Attributes:
        at_ms (int):
        passed (bool):
        run_key (str):
        value (str):
    """

    at_ms: int
    passed: bool
    run_key: str
    value: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at_ms = self.at_ms

        passed = self.passed

        run_key = self.run_key

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "at_ms": at_ms,
                "passed": passed,
                "run_key": run_key,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        at_ms = d.pop("at_ms")

        passed = d.pop("passed")

        run_key = d.pop("run_key")

        value = d.pop("value")

        quality_result = cls(
            at_ms=at_ms,
            passed=passed,
            run_key=run_key,
            value=value,
        )

        quality_result.additional_properties = d
        return quality_result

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

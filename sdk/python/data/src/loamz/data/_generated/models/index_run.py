from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.unindexed_view import UnindexedView


T = TypeVar("T", bound="IndexRun")


@_attrs_define
class IndexRun:
    """
    Attributes:
        at_ms (int):
        automatic (bool):
        error (str):
        left_out (list[UnindexedView]):
        left_out_count (int):
        run_id (str):
        state (str):
    """

    at_ms: int
    automatic: bool
    error: str
    left_out: list[UnindexedView]
    left_out_count: int
    run_id: str
    state: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at_ms = self.at_ms

        automatic = self.automatic

        error = self.error

        left_out = []
        for left_out_item_data in self.left_out:
            left_out_item = left_out_item_data.to_dict()
            left_out.append(left_out_item)

        left_out_count = self.left_out_count

        run_id = self.run_id

        state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "at_ms": at_ms,
                "automatic": automatic,
                "error": error,
                "left_out": left_out,
                "left_out_count": left_out_count,
                "run_id": run_id,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.unindexed_view import UnindexedView

        d = dict(src_dict)
        at_ms = d.pop("at_ms")

        automatic = d.pop("automatic")

        error = d.pop("error")

        left_out = []
        _left_out = d.pop("left_out")
        for left_out_item_data in _left_out:
            left_out_item = UnindexedView.from_dict(left_out_item_data)

            left_out.append(left_out_item)

        left_out_count = d.pop("left_out_count")

        run_id = d.pop("run_id")

        state = d.pop("state")

        index_run = cls(
            at_ms=at_ms,
            automatic=automatic,
            error=error,
            left_out=left_out,
            left_out_count=left_out_count,
            run_id=run_id,
            state=state,
        )

        index_run.additional_properties = d
        return index_run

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.pipeline_comparison import PipelineComparison
from ..types import UNSET, Unset

T = TypeVar("T", bound="PipelineExpectation")


@_attrs_define
class PipelineExpectation:
    """
    Attributes:
        op (PipelineComparison):
        column (str | Unset):
        value (Any | Unset):
    """

    op: PipelineComparison
    column: str | Unset = UNSET
    value: Any | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        op = self.op.value

        column = self.column

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "op": op,
            }
        )
        if column is not UNSET:
            field_dict["column"] = column
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        op = PipelineComparison(d.pop("op"))

        column = d.pop("column", UNSET)

        value = d.pop("value", UNSET)

        pipeline_expectation = cls(
            op=op,
            column=column,
            value=value,
        )

        return pipeline_expectation

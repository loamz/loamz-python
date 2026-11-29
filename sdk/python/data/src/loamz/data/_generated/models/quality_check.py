from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.pipeline_on_fail import PipelineOnFail

if TYPE_CHECKING:
    from ..models.pipeline_expectation import PipelineExpectation
    from ..models.quality_result import QualityResult


T = TypeVar("T", bound="QualityCheck")


@_attrs_define
class QualityCheck:
    """
    Attributes:
        expect (None | PipelineExpectation):
        latest (None | QualityResult):
        on_fail (PipelineOnFail):
        pipeline_id (str):
        pipeline_name (str):
        sql (str):
        step_id (str):
    """

    expect: None | PipelineExpectation
    latest: None | QualityResult
    on_fail: PipelineOnFail
    pipeline_id: str
    pipeline_name: str
    sql: str
    step_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.pipeline_expectation import PipelineExpectation
        from ..models.quality_result import QualityResult

        expect: dict[str, Any] | None
        if isinstance(self.expect, PipelineExpectation):
            expect = self.expect.to_dict()
        else:
            expect = self.expect

        latest: dict[str, Any] | None
        if isinstance(self.latest, QualityResult):
            latest = self.latest.to_dict()
        else:
            latest = self.latest

        on_fail = self.on_fail.value

        pipeline_id = self.pipeline_id

        pipeline_name = self.pipeline_name

        sql = self.sql

        step_id = self.step_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "expect": expect,
                "latest": latest,
                "on_fail": on_fail,
                "pipeline_id": pipeline_id,
                "pipeline_name": pipeline_name,
                "sql": sql,
                "step_id": step_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pipeline_expectation import PipelineExpectation
        from ..models.quality_result import QualityResult

        d = dict(src_dict)

        def _parse_expect(data: object) -> None | PipelineExpectation:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                expect_type_0 = PipelineExpectation.from_dict(data)

                return expect_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PipelineExpectation, data)

        expect = _parse_expect(d.pop("expect"))

        def _parse_latest(data: object) -> None | QualityResult:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                latest_type_0 = QualityResult.from_dict(data)

                return latest_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | QualityResult, data)

        latest = _parse_latest(d.pop("latest"))

        on_fail = PipelineOnFail(d.pop("on_fail"))

        pipeline_id = d.pop("pipeline_id")

        pipeline_name = d.pop("pipeline_name")

        sql = d.pop("sql")

        step_id = d.pop("step_id")

        quality_check = cls(
            expect=expect,
            latest=latest,
            on_fail=on_fail,
            pipeline_id=pipeline_id,
            pipeline_name=pipeline_name,
            sql=sql,
            step_id=step_id,
        )

        quality_check.additional_properties = d
        return quality_check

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

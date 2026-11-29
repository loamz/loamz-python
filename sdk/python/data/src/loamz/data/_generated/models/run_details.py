from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.run_details_kind import RunDetailsKind
from ..models.run_details_result_access import RunDetailsResultAccess
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.run_details_result_type_0 import RunDetailsResultType0
    from ..models.run_details_spec import RunDetailsSpec


T = TypeVar("T", bound="RunDetails")


@_attrs_define
class RunDetails:
    """
    Attributes:
        id (str):
        kind (RunDetailsKind):
        state (str):
        result_access (RunDetailsResultAccess):
        spec (RunDetailsSpec | Unset):
        stdout (str | Unset):
        stderr (str | Unset):
        result (None | RunDetailsResultType0 | Unset):
    """

    id: str
    kind: RunDetailsKind
    state: str
    result_access: RunDetailsResultAccess
    spec: RunDetailsSpec | Unset = UNSET
    stdout: str | Unset = UNSET
    stderr: str | Unset = UNSET
    result: None | RunDetailsResultType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.run_details_result_type_0 import RunDetailsResultType0

        id = self.id

        kind = self.kind.value

        state = self.state

        result_access = self.result_access.value

        spec: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spec, Unset):
            spec = self.spec.to_dict()

        stdout = self.stdout

        stderr = self.stderr

        result: dict[str, Any] | None | Unset
        if isinstance(self.result, Unset):
            result = UNSET
        elif isinstance(self.result, RunDetailsResultType0):
            result = self.result.to_dict()
        else:
            result = self.result

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "state": state,
                "result_access": result_access,
            }
        )
        if spec is not UNSET:
            field_dict["spec"] = spec
        if stdout is not UNSET:
            field_dict["stdout"] = stdout
        if stderr is not UNSET:
            field_dict["stderr"] = stderr
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.run_details_result_type_0 import RunDetailsResultType0
        from ..models.run_details_spec import RunDetailsSpec

        d = dict(src_dict)
        id = d.pop("id")

        kind = RunDetailsKind(d.pop("kind"))

        state = d.pop("state")

        result_access = RunDetailsResultAccess(d.pop("result_access"))

        _spec = d.pop("spec", UNSET)
        spec: RunDetailsSpec | Unset
        if isinstance(_spec, Unset):
            spec = UNSET
        else:
            spec = RunDetailsSpec.from_dict(_spec)

        stdout = d.pop("stdout", UNSET)

        stderr = d.pop("stderr", UNSET)

        def _parse_result(data: object) -> None | RunDetailsResultType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = RunDetailsResultType0.from_dict(data)

                return result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RunDetailsResultType0 | Unset, data)

        result = _parse_result(d.pop("result", UNSET))

        run_details = cls(
            id=id,
            kind=kind,
            state=state,
            result_access=result_access,
            spec=spec,
            stdout=stdout,
            stderr=stderr,
            result=result,
        )

        run_details.additional_properties = d
        return run_details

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

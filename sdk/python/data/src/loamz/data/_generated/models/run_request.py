from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.run_request_params import RunRequestParams


T = TypeVar("T", bound="RunRequest")


@_attrs_define
class RunRequest:
    """
    Attributes:
        params (RunRequestParams | Unset):
    """

    params: RunRequestParams | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if params is not UNSET:
            field_dict["params"] = params

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.run_request_params import RunRequestParams

        d = dict(src_dict)
        _params = d.pop("params", UNSET)
        params: RunRequestParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = RunRequestParams.from_dict(_params)

        run_request = cls(
            params=params,
        )

        return run_request

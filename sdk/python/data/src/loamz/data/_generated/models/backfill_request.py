from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backfill_request_params import BackfillRequestParams


T = TypeVar("T", bound="BackfillRequest")


@_attrs_define
class BackfillRequest:
    """
    Attributes:
        from_ (str):
        to (str):
        dry_run (bool | Unset): Only count the runs the range would make: nothing starts and nothing is audited.
        params (BackfillRequestParams | Unset):
        reprocess (None | str | Unset):
    """

    from_: str
    to: str
    dry_run: bool | Unset = UNSET
    params: BackfillRequestParams | Unset = UNSET
    reprocess: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to

        dry_run = self.dry_run

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        reprocess: None | str | Unset
        if isinstance(self.reprocess, Unset):
            reprocess = UNSET
        else:
            reprocess = self.reprocess

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "from": from_,
                "to": to,
            }
        )
        if dry_run is not UNSET:
            field_dict["dry_run"] = dry_run
        if params is not UNSET:
            field_dict["params"] = params
        if reprocess is not UNSET:
            field_dict["reprocess"] = reprocess

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backfill_request_params import BackfillRequestParams

        d = dict(src_dict)
        from_ = d.pop("from")

        to = d.pop("to")

        dry_run = d.pop("dry_run", UNSET)

        _params = d.pop("params", UNSET)
        params: BackfillRequestParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = BackfillRequestParams.from_dict(_params)

        def _parse_reprocess(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reprocess = _parse_reprocess(d.pop("reprocess", UNSET))

        backfill_request = cls(
            from_=from_,
            to=to,
            dry_run=dry_run,
            params=params,
            reprocess=reprocess,
        )

        return backfill_request

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.incomplete import Incomplete
    from ..models.left_out import LeftOut


T = TypeVar("T", bound="ImportView")


@_attrs_define
class ImportView:
    """An import of a volume's files, as far as it has got.

    Attributes:
        created_ms (int):
        done (int):
        error (str): Why a failed import stopped; what it had indexed stays.
        finished_ms (int):
        id (str):
        incomplete (list[Incomplete]):
        incomplete_total (int):
        indexed (int):
        left_out (list[LeftOut]): The first files that were not indexed, and how many there are.
        left_out_total (int):
        path (str):
        state (str): `running`, `done` or `failed`.
        total (int): Files selected, and how many of them have been dealt with.
        unchanged (int): Files whose text had not changed since they were last indexed.
        volume (str):
        connection_id (None | str | Unset): The connection the volume is in; none for a volume that this server keeps
            itself.
    """

    created_ms: int
    done: int
    error: str
    finished_ms: int
    id: str
    incomplete: list[Incomplete]
    incomplete_total: int
    indexed: int
    left_out: list[LeftOut]
    left_out_total: int
    path: str
    state: str
    total: int
    unchanged: int
    volume: str
    connection_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_ms = self.created_ms

        done = self.done

        error = self.error

        finished_ms = self.finished_ms

        id = self.id

        incomplete = []
        for incomplete_item_data in self.incomplete:
            incomplete_item = incomplete_item_data.to_dict()
            incomplete.append(incomplete_item)

        incomplete_total = self.incomplete_total

        indexed = self.indexed

        left_out = []
        for left_out_item_data in self.left_out:
            left_out_item = left_out_item_data.to_dict()
            left_out.append(left_out_item)

        left_out_total = self.left_out_total

        path = self.path

        state = self.state

        total = self.total

        unchanged = self.unchanged

        volume = self.volume

        connection_id: None | str | Unset
        if isinstance(self.connection_id, Unset):
            connection_id = UNSET
        else:
            connection_id = self.connection_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_ms": created_ms,
                "done": done,
                "error": error,
                "finished_ms": finished_ms,
                "id": id,
                "incomplete": incomplete,
                "incomplete_total": incomplete_total,
                "indexed": indexed,
                "left_out": left_out,
                "left_out_total": left_out_total,
                "path": path,
                "state": state,
                "total": total,
                "unchanged": unchanged,
                "volume": volume,
            }
        )
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.incomplete import Incomplete
        from ..models.left_out import LeftOut

        d = dict(src_dict)
        created_ms = d.pop("created_ms")

        done = d.pop("done")

        error = d.pop("error")

        finished_ms = d.pop("finished_ms")

        id = d.pop("id")

        incomplete = []
        _incomplete = d.pop("incomplete")
        for incomplete_item_data in _incomplete:
            incomplete_item = Incomplete.from_dict(incomplete_item_data)

            incomplete.append(incomplete_item)

        incomplete_total = d.pop("incomplete_total")

        indexed = d.pop("indexed")

        left_out = []
        _left_out = d.pop("left_out")
        for left_out_item_data in _left_out:
            left_out_item = LeftOut.from_dict(left_out_item_data)

            left_out.append(left_out_item)

        left_out_total = d.pop("left_out_total")

        path = d.pop("path")

        state = d.pop("state")

        total = d.pop("total")

        unchanged = d.pop("unchanged")

        volume = d.pop("volume")

        def _parse_connection_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connection_id = _parse_connection_id(d.pop("connection_id", UNSET))

        import_view = cls(
            created_ms=created_ms,
            done=done,
            error=error,
            finished_ms=finished_ms,
            id=id,
            incomplete=incomplete,
            incomplete_total=incomplete_total,
            indexed=indexed,
            left_out=left_out,
            left_out_total=left_out_total,
            path=path,
            state=state,
            total=total,
            unchanged=unchanged,
            volume=volume,
            connection_id=connection_id,
        )

        import_view.additional_properties = d
        return import_view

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

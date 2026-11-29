from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.save_to import SaveTo


T = TypeVar("T", bound="Statement")


@_attrs_define
class Statement:
    """
    Attributes:
        sql (str):
        export (bool | Unset): Keep the whole result as an Arrow file, read from `/runs/{id}/result`.
        idempotency_key (None | str | Unset):
        limit (int | None | Unset):
        save (None | SaveTo | Unset):
        target (None | str | Unset):
        wait_s (int | None | Unset): How long to wait for the answer, in seconds, before getting the run back to ask
            about later.
    """

    sql: str
    export: bool | Unset = UNSET
    idempotency_key: None | str | Unset = UNSET
    limit: int | None | Unset = UNSET
    save: None | SaveTo | Unset = UNSET
    target: None | str | Unset = UNSET
    wait_s: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.save_to import SaveTo

        sql = self.sql

        export = self.export

        idempotency_key: None | str | Unset
        if isinstance(self.idempotency_key, Unset):
            idempotency_key = UNSET
        else:
            idempotency_key = self.idempotency_key

        limit: int | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        save: dict[str, Any] | None | Unset
        if isinstance(self.save, Unset):
            save = UNSET
        elif isinstance(self.save, SaveTo):
            save = self.save.to_dict()
        else:
            save = self.save

        target: None | str | Unset
        if isinstance(self.target, Unset):
            target = UNSET
        else:
            target = self.target

        wait_s: int | None | Unset
        if isinstance(self.wait_s, Unset):
            wait_s = UNSET
        else:
            wait_s = self.wait_s

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sql": sql,
            }
        )
        if export is not UNSET:
            field_dict["export"] = export
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if limit is not UNSET:
            field_dict["limit"] = limit
        if save is not UNSET:
            field_dict["save"] = save
        if target is not UNSET:
            field_dict["target"] = target
        if wait_s is not UNSET:
            field_dict["wait_s"] = wait_s

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.save_to import SaveTo

        d = dict(src_dict)
        sql = d.pop("sql")

        export = d.pop("export", UNSET)

        def _parse_idempotency_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        idempotency_key = _parse_idempotency_key(d.pop("idempotency_key", UNSET))

        def _parse_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        def _parse_save(data: object) -> None | SaveTo | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                save_type_0 = SaveTo.from_dict(data)

                return save_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SaveTo | Unset, data)

        save = _parse_save(d.pop("save", UNSET))

        def _parse_target(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target = _parse_target(d.pop("target", UNSET))

        def _parse_wait_s(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        wait_s = _parse_wait_s(d.pop("wait_s", UNSET))

        statement = cls(
            sql=sql,
            export=export,
            idempotency_key=idempotency_key,
            limit=limit,
            save=save,
            target=target,
            wait_s=wait_s,
        )

        statement.additional_properties = d
        return statement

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

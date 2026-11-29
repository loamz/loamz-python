from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.alert_condition import AlertCondition
    from ..models.notify_config_type_0 import NotifyConfigType0
    from ..models.notify_config_type_1 import NotifyConfigType1


T = TypeVar("T", bound="AlertView")


@_attrs_define
class AlertView:
    """
    Attributes:
        cadence (str):
        cadence_kind (str):
        created_ms (int):
        id (str):
        last_checked_ms (int):
        name (str):
        next_run_ms (int):
        org_id (str):
        owner (str):
        redacted (bool):
        shared (bool):
        state (str):
        updated_ms (int):
        workspace_id (str):
        condition (AlertCondition | None | Unset):
        last_error (None | str | Unset):
        last_state (None | str | Unset):
        last_value (None | str | Unset):
        notify (None | NotifyConfigType0 | NotifyConfigType1 | Unset):
        sql (None | str | Unset):
    """

    cadence: str
    cadence_kind: str
    created_ms: int
    id: str
    last_checked_ms: int
    name: str
    next_run_ms: int
    org_id: str
    owner: str
    redacted: bool
    shared: bool
    state: str
    updated_ms: int
    workspace_id: str
    condition: AlertCondition | None | Unset = UNSET
    last_error: None | str | Unset = UNSET
    last_state: None | str | Unset = UNSET
    last_value: None | str | Unset = UNSET
    notify: None | NotifyConfigType0 | NotifyConfigType1 | Unset = UNSET
    sql: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.alert_condition import AlertCondition
        from ..models.notify_config_type_0 import NotifyConfigType0
        from ..models.notify_config_type_1 import NotifyConfigType1

        cadence = self.cadence

        cadence_kind = self.cadence_kind

        created_ms = self.created_ms

        id = self.id

        last_checked_ms = self.last_checked_ms

        name = self.name

        next_run_ms = self.next_run_ms

        org_id = self.org_id

        owner = self.owner

        redacted = self.redacted

        shared = self.shared

        state = self.state

        updated_ms = self.updated_ms

        workspace_id = self.workspace_id

        condition: dict[str, Any] | None | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        elif isinstance(self.condition, AlertCondition):
            condition = self.condition.to_dict()
        else:
            condition = self.condition

        last_error: None | str | Unset
        if isinstance(self.last_error, Unset):
            last_error = UNSET
        else:
            last_error = self.last_error

        last_state: None | str | Unset
        if isinstance(self.last_state, Unset):
            last_state = UNSET
        else:
            last_state = self.last_state

        last_value: None | str | Unset
        if isinstance(self.last_value, Unset):
            last_value = UNSET
        else:
            last_value = self.last_value

        notify: dict[str, Any] | None | Unset
        if isinstance(self.notify, Unset):
            notify = UNSET
        elif isinstance(self.notify, NotifyConfigType0) or isinstance(
            self.notify, NotifyConfigType1
        ):
            notify = self.notify.to_dict()
        else:
            notify = self.notify

        sql: None | str | Unset
        if isinstance(self.sql, Unset):
            sql = UNSET
        else:
            sql = self.sql

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cadence": cadence,
                "cadence_kind": cadence_kind,
                "created_ms": created_ms,
                "id": id,
                "last_checked_ms": last_checked_ms,
                "name": name,
                "next_run_ms": next_run_ms,
                "org_id": org_id,
                "owner": owner,
                "redacted": redacted,
                "shared": shared,
                "state": state,
                "updated_ms": updated_ms,
                "workspace_id": workspace_id,
            }
        )
        if condition is not UNSET:
            field_dict["condition"] = condition
        if last_error is not UNSET:
            field_dict["last_error"] = last_error
        if last_state is not UNSET:
            field_dict["last_state"] = last_state
        if last_value is not UNSET:
            field_dict["last_value"] = last_value
        if notify is not UNSET:
            field_dict["notify"] = notify
        if sql is not UNSET:
            field_dict["sql"] = sql

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.alert_condition import AlertCondition
        from ..models.notify_config_type_0 import NotifyConfigType0
        from ..models.notify_config_type_1 import NotifyConfigType1

        d = dict(src_dict)
        cadence = d.pop("cadence")

        cadence_kind = d.pop("cadence_kind")

        created_ms = d.pop("created_ms")

        id = d.pop("id")

        last_checked_ms = d.pop("last_checked_ms")

        name = d.pop("name")

        next_run_ms = d.pop("next_run_ms")

        org_id = d.pop("org_id")

        owner = d.pop("owner")

        redacted = d.pop("redacted")

        shared = d.pop("shared")

        state = d.pop("state")

        updated_ms = d.pop("updated_ms")

        workspace_id = d.pop("workspace_id")

        def _parse_condition(data: object) -> AlertCondition | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                condition_type_0 = AlertCondition.from_dict(data)

                return condition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AlertCondition | None | Unset, data)

        condition = _parse_condition(d.pop("condition", UNSET))

        def _parse_last_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_error = _parse_last_error(d.pop("last_error", UNSET))

        def _parse_last_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_state = _parse_last_state(d.pop("last_state", UNSET))

        def _parse_last_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_value = _parse_last_value(d.pop("last_value", UNSET))

        def _parse_notify(
            data: object,
        ) -> None | NotifyConfigType0 | NotifyConfigType1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_notify_config_type_0 = NotifyConfigType0.from_dict(
                    data
                )

                return componentsschemas_notify_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_notify_config_type_1 = NotifyConfigType1.from_dict(
                    data
                )

                return componentsschemas_notify_config_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NotifyConfigType0 | NotifyConfigType1 | Unset, data)

        notify = _parse_notify(d.pop("notify", UNSET))

        def _parse_sql(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sql = _parse_sql(d.pop("sql", UNSET))

        alert_view = cls(
            cadence=cadence,
            cadence_kind=cadence_kind,
            created_ms=created_ms,
            id=id,
            last_checked_ms=last_checked_ms,
            name=name,
            next_run_ms=next_run_ms,
            org_id=org_id,
            owner=owner,
            redacted=redacted,
            shared=shared,
            state=state,
            updated_ms=updated_ms,
            workspace_id=workspace_id,
            condition=condition,
            last_error=last_error,
            last_state=last_state,
            last_value=last_value,
            notify=notify,
            sql=sql,
        )

        alert_view.additional_properties = d
        return alert_view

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

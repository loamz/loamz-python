from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.alert_condition import AlertCondition
    from ..models.notify_config_type_0 import NotifyConfigType0
    from ..models.notify_config_type_1 import NotifyConfigType1


T = TypeVar("T", bound="Alert")


@_attrs_define
class Alert:
    """
    Attributes:
        cadence (str):
        cadence_kind (str):
        condition (AlertCondition):
        created_ms (int):
        id (str):
        last_checked_ms (int):
        last_error (str):
        last_state (str):
        last_value (str):
        name (str):
        next_run_ms (int):
        notify (NotifyConfigType0 | NotifyConfigType1):
        org_id (str):
        owner (str):
        shared (bool):
        sql (str):
        state (str):
        updated_ms (int):
        workspace_id (str):
    """

    cadence: str
    cadence_kind: str
    condition: AlertCondition
    created_ms: int
    id: str
    last_checked_ms: int
    last_error: str
    last_state: str
    last_value: str
    name: str
    next_run_ms: int
    notify: NotifyConfigType0 | NotifyConfigType1
    org_id: str
    owner: str
    shared: bool
    sql: str
    state: str
    updated_ms: int
    workspace_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notify_config_type_0 import NotifyConfigType0

        cadence = self.cadence

        cadence_kind = self.cadence_kind

        condition = self.condition.to_dict()

        created_ms = self.created_ms

        id = self.id

        last_checked_ms = self.last_checked_ms

        last_error = self.last_error

        last_state = self.last_state

        last_value = self.last_value

        name = self.name

        next_run_ms = self.next_run_ms

        notify: dict[str, Any]
        if isinstance(self.notify, NotifyConfigType0):
            notify = self.notify.to_dict()
        else:
            notify = self.notify.to_dict()

        org_id = self.org_id

        owner = self.owner

        shared = self.shared

        sql = self.sql

        state = self.state

        updated_ms = self.updated_ms

        workspace_id = self.workspace_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cadence": cadence,
                "cadence_kind": cadence_kind,
                "condition": condition,
                "created_ms": created_ms,
                "id": id,
                "last_checked_ms": last_checked_ms,
                "last_error": last_error,
                "last_state": last_state,
                "last_value": last_value,
                "name": name,
                "next_run_ms": next_run_ms,
                "notify": notify,
                "org_id": org_id,
                "owner": owner,
                "shared": shared,
                "sql": sql,
                "state": state,
                "updated_ms": updated_ms,
                "workspace_id": workspace_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.alert_condition import AlertCondition
        from ..models.notify_config_type_0 import NotifyConfigType0
        from ..models.notify_config_type_1 import NotifyConfigType1

        d = dict(src_dict)
        cadence = d.pop("cadence")

        cadence_kind = d.pop("cadence_kind")

        condition = AlertCondition.from_dict(d.pop("condition"))

        created_ms = d.pop("created_ms")

        id = d.pop("id")

        last_checked_ms = d.pop("last_checked_ms")

        last_error = d.pop("last_error")

        last_state = d.pop("last_state")

        last_value = d.pop("last_value")

        name = d.pop("name")

        next_run_ms = d.pop("next_run_ms")

        def _parse_notify(data: object) -> NotifyConfigType0 | NotifyConfigType1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_notify_config_type_0 = NotifyConfigType0.from_dict(
                    data
                )

                return componentsschemas_notify_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_notify_config_type_1 = NotifyConfigType1.from_dict(data)

            return componentsschemas_notify_config_type_1

        notify = _parse_notify(d.pop("notify"))

        org_id = d.pop("org_id")

        owner = d.pop("owner")

        shared = d.pop("shared")

        sql = d.pop("sql")

        state = d.pop("state")

        updated_ms = d.pop("updated_ms")

        workspace_id = d.pop("workspace_id")

        alert = cls(
            cadence=cadence,
            cadence_kind=cadence_kind,
            condition=condition,
            created_ms=created_ms,
            id=id,
            last_checked_ms=last_checked_ms,
            last_error=last_error,
            last_state=last_state,
            last_value=last_value,
            name=name,
            next_run_ms=next_run_ms,
            notify=notify,
            org_id=org_id,
            owner=owner,
            shared=shared,
            sql=sql,
            state=state,
            updated_ms=updated_ms,
            workspace_id=workspace_id,
        )

        alert.additional_properties = d
        return alert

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

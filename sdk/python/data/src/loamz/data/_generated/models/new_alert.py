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


T = TypeVar("T", bound="NewAlert")


@_attrs_define
class NewAlert:
    """
    Attributes:
        condition (AlertCondition):
        name (str):
        notify (NotifyConfigType0 | NotifyConfigType1):
        sql (str):
        cron (None | str | Unset):
        interval_seconds (int | None | Unset):
        shared (bool | Unset):
    """

    condition: AlertCondition
    name: str
    notify: NotifyConfigType0 | NotifyConfigType1
    sql: str
    cron: None | str | Unset = UNSET
    interval_seconds: int | None | Unset = UNSET
    shared: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notify_config_type_0 import NotifyConfigType0

        condition = self.condition.to_dict()

        name = self.name

        notify: dict[str, Any]
        if isinstance(self.notify, NotifyConfigType0):
            notify = self.notify.to_dict()
        else:
            notify = self.notify.to_dict()

        sql = self.sql

        cron: None | str | Unset
        if isinstance(self.cron, Unset):
            cron = UNSET
        else:
            cron = self.cron

        interval_seconds: int | None | Unset
        if isinstance(self.interval_seconds, Unset):
            interval_seconds = UNSET
        else:
            interval_seconds = self.interval_seconds

        shared = self.shared

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "condition": condition,
                "name": name,
                "notify": notify,
                "sql": sql,
            }
        )
        if cron is not UNSET:
            field_dict["cron"] = cron
        if interval_seconds is not UNSET:
            field_dict["interval_seconds"] = interval_seconds
        if shared is not UNSET:
            field_dict["shared"] = shared

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.alert_condition import AlertCondition
        from ..models.notify_config_type_0 import NotifyConfigType0
        from ..models.notify_config_type_1 import NotifyConfigType1

        d = dict(src_dict)
        condition = AlertCondition.from_dict(d.pop("condition"))

        name = d.pop("name")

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

        sql = d.pop("sql")

        def _parse_cron(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cron = _parse_cron(d.pop("cron", UNSET))

        def _parse_interval_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        interval_seconds = _parse_interval_seconds(d.pop("interval_seconds", UNSET))

        shared = d.pop("shared", UNSET)

        new_alert = cls(
            condition=condition,
            name=name,
            notify=notify,
            sql=sql,
            cron=cron,
            interval_seconds=interval_seconds,
            shared=shared,
        )

        new_alert.additional_properties = d
        return new_alert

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

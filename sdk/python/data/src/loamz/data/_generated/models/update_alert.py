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


T = TypeVar("T", bound="UpdateAlert")


@_attrs_define
class UpdateAlert:
    """
    Attributes:
        condition (AlertCondition | None | Unset):
        cron (None | str | Unset):
        interval_seconds (int | None | Unset):
        name (None | str | Unset):
        notify (None | NotifyConfigType0 | NotifyConfigType1 | Unset):
        shared (bool | None | Unset):
        sql (None | str | Unset):
    """

    condition: AlertCondition | None | Unset = UNSET
    cron: None | str | Unset = UNSET
    interval_seconds: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    notify: None | NotifyConfigType0 | NotifyConfigType1 | Unset = UNSET
    shared: bool | None | Unset = UNSET
    sql: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.alert_condition import AlertCondition
        from ..models.notify_config_type_0 import NotifyConfigType0
        from ..models.notify_config_type_1 import NotifyConfigType1

        condition: dict[str, Any] | None | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        elif isinstance(self.condition, AlertCondition):
            condition = self.condition.to_dict()
        else:
            condition = self.condition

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

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        notify: dict[str, Any] | None | Unset
        if isinstance(self.notify, Unset):
            notify = UNSET
        elif isinstance(self.notify, NotifyConfigType0) or isinstance(
            self.notify, NotifyConfigType1
        ):
            notify = self.notify.to_dict()
        else:
            notify = self.notify

        shared: bool | None | Unset
        if isinstance(self.shared, Unset):
            shared = UNSET
        else:
            shared = self.shared

        sql: None | str | Unset
        if isinstance(self.sql, Unset):
            sql = UNSET
        else:
            sql = self.sql

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if condition is not UNSET:
            field_dict["condition"] = condition
        if cron is not UNSET:
            field_dict["cron"] = cron
        if interval_seconds is not UNSET:
            field_dict["interval_seconds"] = interval_seconds
        if name is not UNSET:
            field_dict["name"] = name
        if notify is not UNSET:
            field_dict["notify"] = notify
        if shared is not UNSET:
            field_dict["shared"] = shared
        if sql is not UNSET:
            field_dict["sql"] = sql

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.alert_condition import AlertCondition
        from ..models.notify_config_type_0 import NotifyConfigType0
        from ..models.notify_config_type_1 import NotifyConfigType1

        d = dict(src_dict)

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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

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

        def _parse_shared(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        shared = _parse_shared(d.pop("shared", UNSET))

        def _parse_sql(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sql = _parse_sql(d.pop("sql", UNSET))

        update_alert = cls(
            condition=condition,
            cron=cron,
            interval_seconds=interval_seconds,
            name=name,
            notify=notify,
            shared=shared,
            sql=sql,
        )

        update_alert.additional_properties = d
        return update_alert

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

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Connection")


@_attrs_define
class Connection:
    """Full connection record returned to workspace admins (never contains the password).

    Attributes:
        created_ms (int):
        host (str):
        id (str):
        kind (str):
        name (str):
        secret (str): Vault reference (`connections/<ws>/<name>#password`), NEVER the password value.
        status (str):
        tls_mode (str):
        updated_ms (int):
        allowed_hosts (list[str] | Unset):
        database (str | Unset):
        has_ca (bool | Unset):
        last_tested_ms (int | None | Unset):
        port (int | None | Unset):
        username (str | Unset):
    """

    created_ms: int
    host: str
    id: str
    kind: str
    name: str
    secret: str
    status: str
    tls_mode: str
    updated_ms: int
    allowed_hosts: list[str] | Unset = UNSET
    database: str | Unset = UNSET
    has_ca: bool | Unset = UNSET
    last_tested_ms: int | None | Unset = UNSET
    port: int | None | Unset = UNSET
    username: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_ms = self.created_ms

        host = self.host

        id = self.id

        kind = self.kind

        name = self.name

        secret = self.secret

        status = self.status

        tls_mode = self.tls_mode

        updated_ms = self.updated_ms

        allowed_hosts: list[str] | Unset = UNSET
        if not isinstance(self.allowed_hosts, Unset):
            allowed_hosts = self.allowed_hosts

        database = self.database

        has_ca = self.has_ca

        last_tested_ms: int | None | Unset
        if isinstance(self.last_tested_ms, Unset):
            last_tested_ms = UNSET
        else:
            last_tested_ms = self.last_tested_ms

        port: int | None | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        username = self.username

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_ms": created_ms,
                "host": host,
                "id": id,
                "kind": kind,
                "name": name,
                "secret": secret,
                "status": status,
                "tls_mode": tls_mode,
                "updated_ms": updated_ms,
            }
        )
        if allowed_hosts is not UNSET:
            field_dict["allowed_hosts"] = allowed_hosts
        if database is not UNSET:
            field_dict["database"] = database
        if has_ca is not UNSET:
            field_dict["has_ca"] = has_ca
        if last_tested_ms is not UNSET:
            field_dict["last_tested_ms"] = last_tested_ms
        if port is not UNSET:
            field_dict["port"] = port
        if username is not UNSET:
            field_dict["username"] = username

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_ms = d.pop("created_ms")

        host = d.pop("host")

        id = d.pop("id")

        kind = d.pop("kind")

        name = d.pop("name")

        secret = d.pop("secret")

        status = d.pop("status")

        tls_mode = d.pop("tls_mode")

        updated_ms = d.pop("updated_ms")

        allowed_hosts = cast(list[str], d.pop("allowed_hosts", UNSET))

        database = d.pop("database", UNSET)

        has_ca = d.pop("has_ca", UNSET)

        def _parse_last_tested_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_tested_ms = _parse_last_tested_ms(d.pop("last_tested_ms", UNSET))

        def _parse_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        port = _parse_port(d.pop("port", UNSET))

        username = d.pop("username", UNSET)

        connection = cls(
            created_ms=created_ms,
            host=host,
            id=id,
            kind=kind,
            name=name,
            secret=secret,
            status=status,
            tls_mode=tls_mode,
            updated_ms=updated_ms,
            allowed_hosts=allowed_hosts,
            database=database,
            has_ca=has_ca,
            last_tested_ms=last_tested_ms,
            port=port,
            username=username,
        )

        connection.additional_properties = d
        return connection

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

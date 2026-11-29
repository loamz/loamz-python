from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SaveConnectionRequest")


@_attrs_define
class SaveConnectionRequest:
    """Request to create or update a connection.

    Attributes:
        host (str):
        kind (str):
        allowed_hosts (list[str] | Unset):
        ca_pem (None | str | Unset): Optional PEM-encoded CA certificate to verify upstream TLS.
        database (None | str | Unset):
        name (str | Unset):
        password (None | str | Unset): Password written to `OpenBao` (`connections/<ws>/<name>#password`); required on
            create, optional on update.
        port (int | None | Unset):
        tls_mode (None | str | Unset): `"require"` (default, verify TLS upstream) or `"disable"` (only allowed for
            private/loopback addresses).
        username (None | str | Unset):
    """

    host: str
    kind: str
    allowed_hosts: list[str] | Unset = UNSET
    ca_pem: None | str | Unset = UNSET
    database: None | str | Unset = UNSET
    name: str | Unset = UNSET
    password: None | str | Unset = UNSET
    port: int | None | Unset = UNSET
    tls_mode: None | str | Unset = UNSET
    username: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        host = self.host

        kind = self.kind

        allowed_hosts: list[str] | Unset = UNSET
        if not isinstance(self.allowed_hosts, Unset):
            allowed_hosts = self.allowed_hosts

        ca_pem: None | str | Unset
        if isinstance(self.ca_pem, Unset):
            ca_pem = UNSET
        else:
            ca_pem = self.ca_pem

        database: None | str | Unset
        if isinstance(self.database, Unset):
            database = UNSET
        else:
            database = self.database

        name = self.name

        password: None | str | Unset
        if isinstance(self.password, Unset):
            password = UNSET
        else:
            password = self.password

        port: int | None | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        tls_mode: None | str | Unset
        if isinstance(self.tls_mode, Unset):
            tls_mode = UNSET
        else:
            tls_mode = self.tls_mode

        username: None | str | Unset
        if isinstance(self.username, Unset):
            username = UNSET
        else:
            username = self.username

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "host": host,
                "kind": kind,
            }
        )
        if allowed_hosts is not UNSET:
            field_dict["allowed_hosts"] = allowed_hosts
        if ca_pem is not UNSET:
            field_dict["ca_pem"] = ca_pem
        if database is not UNSET:
            field_dict["database"] = database
        if name is not UNSET:
            field_dict["name"] = name
        if password is not UNSET:
            field_dict["password"] = password
        if port is not UNSET:
            field_dict["port"] = port
        if tls_mode is not UNSET:
            field_dict["tls_mode"] = tls_mode
        if username is not UNSET:
            field_dict["username"] = username

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        host = d.pop("host")

        kind = d.pop("kind")

        allowed_hosts = cast(list[str], d.pop("allowed_hosts", UNSET))

        def _parse_ca_pem(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ca_pem = _parse_ca_pem(d.pop("ca_pem", UNSET))

        def _parse_database(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        database = _parse_database(d.pop("database", UNSET))

        name = d.pop("name", UNSET)

        def _parse_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password = _parse_password(d.pop("password", UNSET))

        def _parse_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        port = _parse_port(d.pop("port", UNSET))

        def _parse_tls_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tls_mode = _parse_tls_mode(d.pop("tls_mode", UNSET))

        def _parse_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        username = _parse_username(d.pop("username", UNSET))

        save_connection_request = cls(
            host=host,
            kind=kind,
            allowed_hosts=allowed_hosts,
            ca_pem=ca_pem,
            database=database,
            name=name,
            password=password,
            port=port,
            tls_mode=tls_mode,
            username=username,
        )

        save_connection_request.additional_properties = d
        return save_connection_request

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

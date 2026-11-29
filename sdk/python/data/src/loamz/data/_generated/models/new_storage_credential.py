from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.storage_secret import StorageSecret


T = TypeVar("T", bound="NewStorageCredential")


@_attrs_define
class NewStorageCredential:
    """
    Attributes:
        endpoint (str):
        name (str):
        provider (str):
        secret (StorageSecret): The write-only key material accepted by a `RustFS` credential.
        region (str | Unset):
    """

    endpoint: str
    name: str
    provider: str
    secret: StorageSecret
    region: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        endpoint = self.endpoint

        name = self.name

        provider = self.provider

        secret = self.secret.to_dict()

        region = self.region

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "endpoint": endpoint,
                "name": name,
                "provider": provider,
                "secret": secret,
            }
        )
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.storage_secret import StorageSecret

        d = dict(src_dict)
        endpoint = d.pop("endpoint")

        name = d.pop("name")

        provider = d.pop("provider")

        secret = StorageSecret.from_dict(d.pop("secret"))

        region = d.pop("region", UNSET)

        new_storage_credential = cls(
            endpoint=endpoint,
            name=name,
            provider=provider,
            secret=secret,
            region=region,
        )

        return new_storage_credential

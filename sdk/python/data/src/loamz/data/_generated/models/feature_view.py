from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feature_definition import FeatureDefinition
    from ..models.online_store_type_0 import OnlineStoreType0
    from ..models.online_store_type_1 import OnlineStoreType1
    from ..models.online_store_type_2 import OnlineStoreType2


T = TypeVar("T", bound="FeatureView")


@_attrs_define
class FeatureView:
    """
    Attributes:
        can_modify (bool):
        definition (FeatureDefinition): What a person writes: data only. It is never a program and never a Feast file;
            the server writes the job that builds Feast's objects
            from it, and the job runs in a sandbox.
        id (str):
        last_materialized_ms (int | None):
        name (str):
        online (bool):
        owner (str):
        parent_id (str):
        store (None | OnlineStoreType0 | OnlineStoreType1 | OnlineStoreType2 | Unset):
    """

    can_modify: bool
    definition: FeatureDefinition
    id: str
    last_materialized_ms: int | None
    name: str
    online: bool
    owner: str
    parent_id: str
    store: None | OnlineStoreType0 | OnlineStoreType1 | OnlineStoreType2 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.online_store_type_0 import OnlineStoreType0
        from ..models.online_store_type_1 import OnlineStoreType1
        from ..models.online_store_type_2 import OnlineStoreType2

        can_modify = self.can_modify

        definition = self.definition.to_dict()

        id = self.id

        last_materialized_ms: int | None
        last_materialized_ms = self.last_materialized_ms

        name = self.name

        online = self.online

        owner = self.owner

        parent_id = self.parent_id

        store: dict[str, Any] | None | Unset
        if isinstance(self.store, Unset):
            store = UNSET
        elif (
            isinstance(self.store, OnlineStoreType0)
            or isinstance(self.store, OnlineStoreType1)
            or isinstance(self.store, OnlineStoreType2)
        ):
            store = self.store.to_dict()
        else:
            store = self.store

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "can_modify": can_modify,
                "definition": definition,
                "id": id,
                "last_materialized_ms": last_materialized_ms,
                "name": name,
                "online": online,
                "owner": owner,
                "parent_id": parent_id,
            }
        )
        if store is not UNSET:
            field_dict["store"] = store

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.feature_definition import FeatureDefinition
        from ..models.online_store_type_0 import OnlineStoreType0
        from ..models.online_store_type_1 import OnlineStoreType1
        from ..models.online_store_type_2 import OnlineStoreType2

        d = dict(src_dict)
        can_modify = d.pop("can_modify")

        definition = FeatureDefinition.from_dict(d.pop("definition"))

        id = d.pop("id")

        def _parse_last_materialized_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        last_materialized_ms = _parse_last_materialized_ms(
            d.pop("last_materialized_ms")
        )

        name = d.pop("name")

        online = d.pop("online")

        owner = d.pop("owner")

        parent_id = d.pop("parent_id")

        def _parse_store(
            data: object,
        ) -> None | OnlineStoreType0 | OnlineStoreType1 | OnlineStoreType2 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_online_store_type_0 = OnlineStoreType0.from_dict(data)

                return componentsschemas_online_store_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_online_store_type_1 = OnlineStoreType1.from_dict(data)

                return componentsschemas_online_store_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_online_store_type_2 = OnlineStoreType2.from_dict(data)

                return componentsschemas_online_store_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | OnlineStoreType0 | OnlineStoreType1 | OnlineStoreType2 | Unset,
                data,
            )

        store = _parse_store(d.pop("store", UNSET))

        feature_view = cls(
            can_modify=can_modify,
            definition=definition,
            id=id,
            last_materialized_ms=last_materialized_ms,
            name=name,
            online=online,
            owner=owner,
            parent_id=parent_id,
            store=store,
        )

        feature_view.additional_properties = d
        return feature_view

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

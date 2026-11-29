from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feature_column import FeatureColumn
    from ..models.feature_entity import FeatureEntity


T = TypeVar("T", bound="FeatureDefinition")


@_attrs_define
class FeatureDefinition:
    """What a person writes: data only. It is never a program and never a Feast file; the server writes the job that builds
    Feast's objects
    from it, and the job runs in a sandbox.

        Attributes:
            entities (list[FeatureEntity]):
            features (list[FeatureColumn]):
            source (str): `catalog.schema.table`.
            timestamp (str): The column that says when each row's values were true.
            connection (None | str | Unset): The workspace connection (a `PostgreSQL` database the customer owns) that holds
                the online values. Needed when `online`.
            online (bool | Unset):
            ttl_hours (int | None | Unset):
    """

    entities: list[FeatureEntity]
    features: list[FeatureColumn]
    source: str
    timestamp: str
    connection: None | str | Unset = UNSET
    online: bool | Unset = UNSET
    ttl_hours: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        entities = []
        for entities_item_data in self.entities:
            entities_item = entities_item_data.to_dict()
            entities.append(entities_item)

        features = []
        for features_item_data in self.features:
            features_item = features_item_data.to_dict()
            features.append(features_item)

        source = self.source

        timestamp = self.timestamp

        connection: None | str | Unset
        if isinstance(self.connection, Unset):
            connection = UNSET
        else:
            connection = self.connection

        online = self.online

        ttl_hours: int | None | Unset
        if isinstance(self.ttl_hours, Unset):
            ttl_hours = UNSET
        else:
            ttl_hours = self.ttl_hours

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "entities": entities,
                "features": features,
                "source": source,
                "timestamp": timestamp,
            }
        )
        if connection is not UNSET:
            field_dict["connection"] = connection
        if online is not UNSET:
            field_dict["online"] = online
        if ttl_hours is not UNSET:
            field_dict["ttl_hours"] = ttl_hours

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.feature_column import FeatureColumn
        from ..models.feature_entity import FeatureEntity

        d = dict(src_dict)
        entities = []
        _entities = d.pop("entities")
        for entities_item_data in _entities:
            entities_item = FeatureEntity.from_dict(entities_item_data)

            entities.append(entities_item)

        features = []
        _features = d.pop("features")
        for features_item_data in _features:
            features_item = FeatureColumn.from_dict(features_item_data)

            features.append(features_item)

        source = d.pop("source")

        timestamp = d.pop("timestamp")

        def _parse_connection(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connection = _parse_connection(d.pop("connection", UNSET))

        online = d.pop("online", UNSET)

        def _parse_ttl_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ttl_hours = _parse_ttl_hours(d.pop("ttl_hours", UNSET))

        feature_definition = cls(
            entities=entities,
            features=features,
            source=source,
            timestamp=timestamp,
            connection=connection,
            online=online,
            ttl_hours=ttl_hours,
        )

        return feature_definition

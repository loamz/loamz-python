from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.serving_state import ServingState

if TYPE_CHECKING:
    from ..models.serving_definition import ServingDefinition


T = TypeVar("T", bound="ServingEndpoint")


@_attrs_define
class ServingEndpoint:
    """
    Attributes:
        compute (None | str):
        definition (ServingDefinition):
        error (None | str):
        errors_24h (int):
        id (str):
        last_request_ms (int | None):
        model (str):
        name (str):
        p50_ms (int | None):
        p95_ms (int | None):
        parent_id (str):
        replicas (int):
        requests_24h (int):
        served_version (None | str):
        state (ServingState):
        version (None | str):
    """

    compute: None | str
    definition: ServingDefinition
    error: None | str
    errors_24h: int
    id: str
    last_request_ms: int | None
    model: str
    name: str
    p50_ms: int | None
    p95_ms: int | None
    parent_id: str
    replicas: int
    requests_24h: int
    served_version: None | str
    state: ServingState
    version: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        compute: None | str
        compute = self.compute

        definition = self.definition.to_dict()

        error: None | str
        error = self.error

        errors_24h = self.errors_24h

        id = self.id

        last_request_ms: int | None
        last_request_ms = self.last_request_ms

        model = self.model

        name = self.name

        p50_ms: int | None
        p50_ms = self.p50_ms

        p95_ms: int | None
        p95_ms = self.p95_ms

        parent_id = self.parent_id

        replicas = self.replicas

        requests_24h = self.requests_24h

        served_version: None | str
        served_version = self.served_version

        state = self.state.value

        version: None | str
        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "compute": compute,
                "definition": definition,
                "error": error,
                "errors_24h": errors_24h,
                "id": id,
                "last_request_ms": last_request_ms,
                "model": model,
                "name": name,
                "p50_ms": p50_ms,
                "p95_ms": p95_ms,
                "parent_id": parent_id,
                "replicas": replicas,
                "requests_24h": requests_24h,
                "served_version": served_version,
                "state": state,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.serving_definition import ServingDefinition

        d = dict(src_dict)

        def _parse_compute(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        compute = _parse_compute(d.pop("compute"))

        definition = ServingDefinition.from_dict(d.pop("definition"))

        def _parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error = _parse_error(d.pop("error"))

        errors_24h = d.pop("errors_24h")

        id = d.pop("id")

        def _parse_last_request_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        last_request_ms = _parse_last_request_ms(d.pop("last_request_ms"))

        model = d.pop("model")

        name = d.pop("name")

        def _parse_p50_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        p50_ms = _parse_p50_ms(d.pop("p50_ms"))

        def _parse_p95_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        p95_ms = _parse_p95_ms(d.pop("p95_ms"))

        parent_id = d.pop("parent_id")

        replicas = d.pop("replicas")

        requests_24h = d.pop("requests_24h")

        def _parse_served_version(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        served_version = _parse_served_version(d.pop("served_version"))

        state = ServingState(d.pop("state"))

        def _parse_version(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        version = _parse_version(d.pop("version"))

        serving_endpoint = cls(
            compute=compute,
            definition=definition,
            error=error,
            errors_24h=errors_24h,
            id=id,
            last_request_ms=last_request_ms,
            model=model,
            name=name,
            p50_ms=p50_ms,
            p95_ms=p95_ms,
            parent_id=parent_id,
            replicas=replicas,
            requests_24h=requests_24h,
            served_version=served_version,
            state=state,
            version=version,
        )

        serving_endpoint.additional_properties = d
        return serving_endpoint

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

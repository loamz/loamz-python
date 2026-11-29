from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GatewayTrace")


@_attrs_define
class GatewayTrace:
    """
    Attributes:
        at_ms (int):
        cost_usd (float):
        endpoint (str):
        id (str):
        input_tokens (int):
        latency_ms (int):
        mlflow_trace_id (str):
        output_tokens (int):
        person (str):
        status (str):
    """

    at_ms: int
    cost_usd: float
    endpoint: str
    id: str
    input_tokens: int
    latency_ms: int
    mlflow_trace_id: str
    output_tokens: int
    person: str
    status: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at_ms = self.at_ms

        cost_usd = self.cost_usd

        endpoint = self.endpoint

        id = self.id

        input_tokens = self.input_tokens

        latency_ms = self.latency_ms

        mlflow_trace_id = self.mlflow_trace_id

        output_tokens = self.output_tokens

        person = self.person

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "at_ms": at_ms,
                "cost_usd": cost_usd,
                "endpoint": endpoint,
                "id": id,
                "input_tokens": input_tokens,
                "latency_ms": latency_ms,
                "mlflow_trace_id": mlflow_trace_id,
                "output_tokens": output_tokens,
                "person": person,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        at_ms = d.pop("at_ms")

        cost_usd = d.pop("cost_usd")

        endpoint = d.pop("endpoint")

        id = d.pop("id")

        input_tokens = d.pop("input_tokens")

        latency_ms = d.pop("latency_ms")

        mlflow_trace_id = d.pop("mlflow_trace_id")

        output_tokens = d.pop("output_tokens")

        person = d.pop("person")

        status = d.pop("status")

        gateway_trace = cls(
            at_ms=at_ms,
            cost_usd=cost_usd,
            endpoint=endpoint,
            id=id,
            input_tokens=input_tokens,
            latency_ms=latency_ms,
            mlflow_trace_id=mlflow_trace_id,
            output_tokens=output_tokens,
            person=person,
            status=status,
        )

        gateway_trace.additional_properties = d
        return gateway_trace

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

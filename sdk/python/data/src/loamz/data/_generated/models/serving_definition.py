from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.serving_definition_env import ServingDefinitionEnv


T = TypeVar("T", bound="ServingDefinition")


@_attrs_define
class ServingDefinition:
    """
    Attributes:
        model (str):
        alias (None | str | Unset):
        compute (None | str | Unset):
        cpu_millis (int | Unset):
        env (ServingDefinitionEnv | Unset):
        feature_views (list[str] | Unset): The feature views (`catalog.schema.name`) the model reads: nothing is joined
            for it; they are recorded in lineage when it is served.
        idle_minutes (int | Unset):
        memory_mb (int | Unset):
        min_instances (int | Unset):
        version (None | str | Unset):
    """

    model: str
    alias: None | str | Unset = UNSET
    compute: None | str | Unset = UNSET
    cpu_millis: int | Unset = UNSET
    env: ServingDefinitionEnv | Unset = UNSET
    feature_views: list[str] | Unset = UNSET
    idle_minutes: int | Unset = UNSET
    memory_mb: int | Unset = UNSET
    min_instances: int | Unset = UNSET
    version: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        alias: None | str | Unset
        if isinstance(self.alias, Unset):
            alias = UNSET
        else:
            alias = self.alias

        compute: None | str | Unset
        if isinstance(self.compute, Unset):
            compute = UNSET
        else:
            compute = self.compute

        cpu_millis = self.cpu_millis

        env: dict[str, Any] | Unset = UNSET
        if not isinstance(self.env, Unset):
            env = self.env.to_dict()

        feature_views: list[str] | Unset = UNSET
        if not isinstance(self.feature_views, Unset):
            feature_views = self.feature_views

        idle_minutes = self.idle_minutes

        memory_mb = self.memory_mb

        min_instances = self.min_instances

        version: None | str | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "model": model,
            }
        )
        if alias is not UNSET:
            field_dict["alias"] = alias
        if compute is not UNSET:
            field_dict["compute"] = compute
        if cpu_millis is not UNSET:
            field_dict["cpu_millis"] = cpu_millis
        if env is not UNSET:
            field_dict["env"] = env
        if feature_views is not UNSET:
            field_dict["feature_views"] = feature_views
        if idle_minutes is not UNSET:
            field_dict["idle_minutes"] = idle_minutes
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb
        if min_instances is not UNSET:
            field_dict["min_instances"] = min_instances
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.serving_definition_env import ServingDefinitionEnv

        d = dict(src_dict)
        model = d.pop("model")

        def _parse_alias(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alias = _parse_alias(d.pop("alias", UNSET))

        def _parse_compute(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        compute = _parse_compute(d.pop("compute", UNSET))

        cpu_millis = d.pop("cpu_millis", UNSET)

        _env = d.pop("env", UNSET)
        env: ServingDefinitionEnv | Unset
        if isinstance(_env, Unset):
            env = UNSET
        else:
            env = ServingDefinitionEnv.from_dict(_env)

        feature_views = cast(list[str], d.pop("feature_views", UNSET))

        idle_minutes = d.pop("idle_minutes", UNSET)

        memory_mb = d.pop("memory_mb", UNSET)

        min_instances = d.pop("min_instances", UNSET)

        def _parse_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version = _parse_version(d.pop("version", UNSET))

        serving_definition = cls(
            model=model,
            alias=alias,
            compute=compute,
            cpu_millis=cpu_millis,
            env=env,
            feature_views=feature_views,
            idle_minutes=idle_minutes,
            memory_mb=memory_mb,
            min_instances=min_instances,
            version=version,
        )

        return serving_definition

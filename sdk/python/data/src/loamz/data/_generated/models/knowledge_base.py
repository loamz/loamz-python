from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.index_run import IndexRun
    from ..models.knowledge_definition import KnowledgeDefinition
    from ..models.refresh_status import RefreshStatus


T = TypeVar("T", bound="KnowledgeBase")


@_attrs_define
class KnowledgeBase:
    """
    Attributes:
        chunks (int):
        description (str):
        documents (int):
        id (str):
        indexed_ms (int | None):
        last_run (IndexRun | None):
        name (str):
        refresh (RefreshStatus):
        state (str):
        strategies (list[str]):
        definition (KnowledgeDefinition | None | Unset):
    """

    chunks: int
    description: str
    documents: int
    id: str
    indexed_ms: int | None
    last_run: IndexRun | None
    name: str
    refresh: RefreshStatus
    state: str
    strategies: list[str]
    definition: KnowledgeDefinition | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.index_run import IndexRun
        from ..models.knowledge_definition import KnowledgeDefinition

        chunks = self.chunks

        description = self.description

        documents = self.documents

        id = self.id

        indexed_ms: int | None
        indexed_ms = self.indexed_ms

        last_run: dict[str, Any] | None
        if isinstance(self.last_run, IndexRun):
            last_run = self.last_run.to_dict()
        else:
            last_run = self.last_run

        name = self.name

        refresh = self.refresh.to_dict()

        state = self.state

        strategies = self.strategies

        definition: dict[str, Any] | None | Unset
        if isinstance(self.definition, Unset):
            definition = UNSET
        elif isinstance(self.definition, KnowledgeDefinition):
            definition = self.definition.to_dict()
        else:
            definition = self.definition

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "chunks": chunks,
                "description": description,
                "documents": documents,
                "id": id,
                "indexed_ms": indexed_ms,
                "last_run": last_run,
                "name": name,
                "refresh": refresh,
                "state": state,
                "strategies": strategies,
            }
        )
        if definition is not UNSET:
            field_dict["definition"] = definition

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.index_run import IndexRun
        from ..models.knowledge_definition import KnowledgeDefinition
        from ..models.refresh_status import RefreshStatus

        d = dict(src_dict)
        chunks = d.pop("chunks")

        description = d.pop("description")

        documents = d.pop("documents")

        id = d.pop("id")

        def _parse_indexed_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        indexed_ms = _parse_indexed_ms(d.pop("indexed_ms"))

        def _parse_last_run(data: object) -> IndexRun | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_run_type_0 = IndexRun.from_dict(data)

                return last_run_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IndexRun | None, data)

        last_run = _parse_last_run(d.pop("last_run"))

        name = d.pop("name")

        refresh = RefreshStatus.from_dict(d.pop("refresh"))

        state = d.pop("state")

        strategies = cast(list[str], d.pop("strategies"))

        def _parse_definition(data: object) -> KnowledgeDefinition | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                definition_type_0 = KnowledgeDefinition.from_dict(data)

                return definition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KnowledgeDefinition | None | Unset, data)

        definition = _parse_definition(d.pop("definition", UNSET))

        knowledge_base = cls(
            chunks=chunks,
            description=description,
            documents=documents,
            id=id,
            indexed_ms=indexed_ms,
            last_run=last_run,
            name=name,
            refresh=refresh,
            state=state,
            strategies=strategies,
            definition=definition,
        )

        knowledge_base.additional_properties = d
        return knowledge_base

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

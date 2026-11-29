from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.knowledge_refresh import KnowledgeRefresh
    from ..models.knowledge_source_type_0 import KnowledgeSourceType0
    from ..models.knowledge_source_type_1 import KnowledgeSourceType1
    from ..models.knowledge_strategy_type_0 import KnowledgeStrategyType0
    from ..models.knowledge_strategy_type_1 import KnowledgeStrategyType1
    from ..models.knowledge_strategy_type_2 import KnowledgeStrategyType2


T = TypeVar("T", bound="KnowledgeDefinition")


@_attrs_define
class KnowledgeDefinition:
    """
    Attributes:
        sources (list[KnowledgeSourceType0 | KnowledgeSourceType1]):
        strategies (list[KnowledgeStrategyType0 | KnowledgeStrategyType1 | KnowledgeStrategyType2]):
        description (str | Unset):
        embedding (None | str | Unset): The gateway endpoint (kind `embedding`) that makes the vectors of a hybrid
            strategy; none when there is no hybrid strategy.
        refresh (KnowledgeRefresh | Unset):
    """

    sources: list[KnowledgeSourceType0 | KnowledgeSourceType1]
    strategies: list[
        KnowledgeStrategyType0 | KnowledgeStrategyType1 | KnowledgeStrategyType2
    ]
    description: str | Unset = UNSET
    embedding: None | str | Unset = UNSET
    refresh: KnowledgeRefresh | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.knowledge_source_type_0 import KnowledgeSourceType0
        from ..models.knowledge_strategy_type_0 import KnowledgeStrategyType0
        from ..models.knowledge_strategy_type_1 import KnowledgeStrategyType1

        sources = []
        for sources_item_data in self.sources:
            sources_item: dict[str, Any]
            if isinstance(sources_item_data, KnowledgeSourceType0):
                sources_item = sources_item_data.to_dict()
            else:
                sources_item = sources_item_data.to_dict()

            sources.append(sources_item)

        strategies = []
        for strategies_item_data in self.strategies:
            strategies_item: dict[str, Any]
            if isinstance(strategies_item_data, KnowledgeStrategyType0) or isinstance(
                strategies_item_data, KnowledgeStrategyType1
            ):
                strategies_item = strategies_item_data.to_dict()
            else:
                strategies_item = strategies_item_data.to_dict()

            strategies.append(strategies_item)

        description = self.description

        embedding: None | str | Unset
        if isinstance(self.embedding, Unset):
            embedding = UNSET
        else:
            embedding = self.embedding

        refresh: dict[str, Any] | Unset = UNSET
        if not isinstance(self.refresh, Unset):
            refresh = self.refresh.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sources": sources,
                "strategies": strategies,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if embedding is not UNSET:
            field_dict["embedding"] = embedding
        if refresh is not UNSET:
            field_dict["refresh"] = refresh

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.knowledge_refresh import KnowledgeRefresh
        from ..models.knowledge_source_type_0 import KnowledgeSourceType0
        from ..models.knowledge_source_type_1 import KnowledgeSourceType1
        from ..models.knowledge_strategy_type_0 import KnowledgeStrategyType0
        from ..models.knowledge_strategy_type_1 import KnowledgeStrategyType1
        from ..models.knowledge_strategy_type_2 import KnowledgeStrategyType2

        d = dict(src_dict)
        sources = []
        _sources = d.pop("sources")
        for sources_item_data in _sources:

            def _parse_sources_item(
                data: object,
            ) -> KnowledgeSourceType0 | KnowledgeSourceType1:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_knowledge_source_type_0 = (
                        KnowledgeSourceType0.from_dict(data)
                    )

                    return componentsschemas_knowledge_source_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_knowledge_source_type_1 = (
                    KnowledgeSourceType1.from_dict(data)
                )

                return componentsschemas_knowledge_source_type_1

            sources_item = _parse_sources_item(sources_item_data)

            sources.append(sources_item)

        strategies = []
        _strategies = d.pop("strategies")
        for strategies_item_data in _strategies:

            def _parse_strategies_item(
                data: object,
            ) -> (
                KnowledgeStrategyType0 | KnowledgeStrategyType1 | KnowledgeStrategyType2
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_knowledge_strategy_type_0 = (
                        KnowledgeStrategyType0.from_dict(data)
                    )

                    return componentsschemas_knowledge_strategy_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_knowledge_strategy_type_1 = (
                        KnowledgeStrategyType1.from_dict(data)
                    )

                    return componentsschemas_knowledge_strategy_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_knowledge_strategy_type_2 = (
                    KnowledgeStrategyType2.from_dict(data)
                )

                return componentsschemas_knowledge_strategy_type_2

            strategies_item = _parse_strategies_item(strategies_item_data)

            strategies.append(strategies_item)

        description = d.pop("description", UNSET)

        def _parse_embedding(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        embedding = _parse_embedding(d.pop("embedding", UNSET))

        _refresh = d.pop("refresh", UNSET)
        refresh: KnowledgeRefresh | Unset
        if isinstance(_refresh, Unset):
            refresh = UNSET
        else:
            refresh = KnowledgeRefresh.from_dict(_refresh)

        knowledge_definition = cls(
            sources=sources,
            strategies=strategies,
            description=description,
            embedding=embedding,
            refresh=refresh,
        )

        return knowledge_definition

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.audience_view import AudienceView
from ..models.session_kind_view import SessionKindView
from ..types import UNSET, Unset

T = TypeVar("T", bound="NewSessionBody")


@_attrs_define
class NewSessionBody:
    """What to start a session with. For a conversation everything is optional; an always-on agent needs an agent and a
    title.

        Attributes:
            agent_id (None | str | Unset): An agent of the workspace to talk to; left out, the plain assistant.
            audience (AudienceView | None | Unset):
            kind (None | SessionKindView | Unset):
            title (None | str | Unset): A conversation left without one is titled by what is first said in it. An always-on
                agent is called by it.
    """

    agent_id: None | str | Unset = UNSET
    audience: AudienceView | None | Unset = UNSET
    kind: None | SessionKindView | Unset = UNSET
    title: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        agent_id: None | str | Unset
        if isinstance(self.agent_id, Unset):
            agent_id = UNSET
        else:
            agent_id = self.agent_id

        audience: None | str | Unset
        if isinstance(self.audience, Unset):
            audience = UNSET
        elif isinstance(self.audience, AudienceView):
            audience = self.audience.value
        else:
            audience = self.audience

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        elif isinstance(self.kind, SessionKindView):
            kind = self.kind.value
        else:
            kind = self.kind

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if audience is not UNSET:
            field_dict["audience"] = audience
        if kind is not UNSET:
            field_dict["kind"] = kind
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_agent_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent_id = _parse_agent_id(d.pop("agent_id", UNSET))

        def _parse_audience(data: object) -> AudienceView | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                audience_type_0 = AudienceView(data)

                return audience_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AudienceView | None | Unset, data)

        audience = _parse_audience(d.pop("audience", UNSET))

        def _parse_kind(data: object) -> None | SessionKindView | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                kind_type_0 = SessionKindView(data)

                return kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SessionKindView | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        new_session_body = cls(
            agent_id=agent_id,
            audience=audience,
            kind=kind,
            title=title,
        )

        return new_session_body

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.audience_view import AudienceView
from ..types import UNSET, Unset

T = TypeVar("T", bound="SessionChange")


@_attrs_define
class SessionChange:
    """What to change; what is left out stays. A conversation has only a title.

    Attributes:
        audience (AudienceView | None | Unset):
        paused (bool | None | Unset): Always-on agents only: switched off, nothing wakes it and the answer under way
            stops.
        title (None | str | Unset): Not empty, at most 200 characters.
    """

    audience: AudienceView | None | Unset = UNSET
    paused: bool | None | Unset = UNSET
    title: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        audience: None | str | Unset
        if isinstance(self.audience, Unset):
            audience = UNSET
        elif isinstance(self.audience, AudienceView):
            audience = self.audience.value
        else:
            audience = self.audience

        paused: bool | None | Unset
        if isinstance(self.paused, Unset):
            paused = UNSET
        else:
            paused = self.paused

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if audience is not UNSET:
            field_dict["audience"] = audience
        if paused is not UNSET:
            field_dict["paused"] = paused
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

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

        def _parse_paused(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        paused = _parse_paused(d.pop("paused", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        session_change = cls(
            audience=audience,
            paused=paused,
            title=title,
        )

        return session_change

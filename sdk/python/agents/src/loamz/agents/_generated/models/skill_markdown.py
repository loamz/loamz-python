from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="SkillMarkdown")


@_attrs_define
class SkillMarkdown:
    """
    Attributes:
        markdown (str): The original SKILL.md, including name and description in YAML front matter.
    """

    markdown: str

    def to_dict(self) -> dict[str, Any]:
        markdown = self.markdown

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "markdown": markdown,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        markdown = d.pop("markdown")

        skill_markdown = cls(
            markdown=markdown,
        )

        return skill_markdown

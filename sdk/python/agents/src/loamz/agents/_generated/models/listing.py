from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.kind import Kind
from ..models.trust import Trust
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.listing_tools import ListingTools
    from ..models.permission import Permission


T = TypeVar("T", bound="Listing")


@_attrs_define
class Listing:
    """
    Attributes:
        added_at (str):
        agent_name (str): For an agent template: the name its form is filled with.
        category (str):
        data_seen_by (list[str]): Who sees the data the item handles.
        description (str):
        icon (str):
        id (str):
        includes (list[str]): For a plugin: the ids it bundles. Adding it adds them together.
        instructions (str): For an agent template its standing instructions; for a skill its full instructions (left out
            of the list, in the single listing).
        kind (Kind):
        name (str):
        permissions (list[Permission]):
        provides (list[str]): What it lets an agent do in plain words (`email`, `calendar`, ...), so a template can ask
            for a capability.
        publisher (str):
        role (str): For an agent template: its one-line job.
        tagline (str):
        tools (ListingTools): Which group each of the server's tools belongs to; a tool not listed counts as `write`.
        trust (Trust):
        version (str):
        wants (list[str]): For an agent template: the capabilities it works best with.
        checked_on (None | str | Unset): When the vendor's own documentation was last read for this entry.
        icon_url (None | str | Unset):
        mcp_url (None | str | Unset): For a connector: the vendor-hosted MCP server it connects to.
        needs (None | str | Unset): What must be connected first, like `oauth:google`.
        publisher_url (None | str | Unset):
    """

    added_at: str
    agent_name: str
    category: str
    data_seen_by: list[str]
    description: str
    icon: str
    id: str
    includes: list[str]
    instructions: str
    kind: Kind
    name: str
    permissions: list[Permission]
    provides: list[str]
    publisher: str
    role: str
    tagline: str
    tools: ListingTools
    trust: Trust
    version: str
    wants: list[str]
    checked_on: None | str | Unset = UNSET
    icon_url: None | str | Unset = UNSET
    mcp_url: None | str | Unset = UNSET
    needs: None | str | Unset = UNSET
    publisher_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        added_at = self.added_at

        agent_name = self.agent_name

        category = self.category

        data_seen_by = self.data_seen_by

        description = self.description

        icon = self.icon

        id = self.id

        includes = self.includes

        instructions = self.instructions

        kind = self.kind.value

        name = self.name

        permissions = []
        for permissions_item_data in self.permissions:
            permissions_item = permissions_item_data.to_dict()
            permissions.append(permissions_item)

        provides = self.provides

        publisher = self.publisher

        role = self.role

        tagline = self.tagline

        tools = self.tools.to_dict()

        trust = self.trust.value

        version = self.version

        wants = self.wants

        checked_on: None | str | Unset
        if isinstance(self.checked_on, Unset):
            checked_on = UNSET
        else:
            checked_on = self.checked_on

        icon_url: None | str | Unset
        if isinstance(self.icon_url, Unset):
            icon_url = UNSET
        else:
            icon_url = self.icon_url

        mcp_url: None | str | Unset
        if isinstance(self.mcp_url, Unset):
            mcp_url = UNSET
        else:
            mcp_url = self.mcp_url

        needs: None | str | Unset
        if isinstance(self.needs, Unset):
            needs = UNSET
        else:
            needs = self.needs

        publisher_url: None | str | Unset
        if isinstance(self.publisher_url, Unset):
            publisher_url = UNSET
        else:
            publisher_url = self.publisher_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "added_at": added_at,
                "agent_name": agent_name,
                "category": category,
                "data_seen_by": data_seen_by,
                "description": description,
                "icon": icon,
                "id": id,
                "includes": includes,
                "instructions": instructions,
                "kind": kind,
                "name": name,
                "permissions": permissions,
                "provides": provides,
                "publisher": publisher,
                "role": role,
                "tagline": tagline,
                "tools": tools,
                "trust": trust,
                "version": version,
                "wants": wants,
            }
        )
        if checked_on is not UNSET:
            field_dict["checked_on"] = checked_on
        if icon_url is not UNSET:
            field_dict["icon_url"] = icon_url
        if mcp_url is not UNSET:
            field_dict["mcp_url"] = mcp_url
        if needs is not UNSET:
            field_dict["needs"] = needs
        if publisher_url is not UNSET:
            field_dict["publisher_url"] = publisher_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.listing_tools import ListingTools
        from ..models.permission import Permission

        d = dict(src_dict)
        added_at = d.pop("added_at")

        agent_name = d.pop("agent_name")

        category = d.pop("category")

        data_seen_by = cast(list[str], d.pop("data_seen_by"))

        description = d.pop("description")

        icon = d.pop("icon")

        id = d.pop("id")

        includes = cast(list[str], d.pop("includes"))

        instructions = d.pop("instructions")

        kind = Kind(d.pop("kind"))

        name = d.pop("name")

        permissions = []
        _permissions = d.pop("permissions")
        for permissions_item_data in _permissions:
            permissions_item = Permission.from_dict(permissions_item_data)

            permissions.append(permissions_item)

        provides = cast(list[str], d.pop("provides"))

        publisher = d.pop("publisher")

        role = d.pop("role")

        tagline = d.pop("tagline")

        tools = ListingTools.from_dict(d.pop("tools"))

        trust = Trust(d.pop("trust"))

        version = d.pop("version")

        wants = cast(list[str], d.pop("wants"))

        def _parse_checked_on(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        checked_on = _parse_checked_on(d.pop("checked_on", UNSET))

        def _parse_icon_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        icon_url = _parse_icon_url(d.pop("icon_url", UNSET))

        def _parse_mcp_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mcp_url = _parse_mcp_url(d.pop("mcp_url", UNSET))

        def _parse_needs(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        needs = _parse_needs(d.pop("needs", UNSET))

        def _parse_publisher_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        publisher_url = _parse_publisher_url(d.pop("publisher_url", UNSET))

        listing = cls(
            added_at=added_at,
            agent_name=agent_name,
            category=category,
            data_seen_by=data_seen_by,
            description=description,
            icon=icon,
            id=id,
            includes=includes,
            instructions=instructions,
            kind=kind,
            name=name,
            permissions=permissions,
            provides=provides,
            publisher=publisher,
            role=role,
            tagline=tagline,
            tools=tools,
            trust=trust,
            version=version,
            wants=wants,
            checked_on=checked_on,
            icon_url=icon_url,
            mcp_url=mcp_url,
            needs=needs,
            publisher_url=publisher_url,
        )

        listing.additional_properties = d
        return listing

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
